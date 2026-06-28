# 增量编译

**Last Updated:** 2026-03-19  
**Version:** 1.0.0

## 概述

增量编译（Incremental Compilation）在源码或依赖发生变更时，仅重新编译受影响的部分，复用上一次编译的缓存结果，以缩短编译时间。仓颉编译器的增量编译基于 **AST 缓存**、**差异分析**、**污染分析** 和 **增量作用域分析** 等组件，确定需要重新编译的声明（decl）集合，并维护编译缓存与序列化格式。

## 核心数据结构

### CompilationCache 与 ASTCache

- **CompilationCache**（`include/cangjie/IncrementalCompilation/CompilationCache.h`）：编译缓存的逻辑容器，包含解析阶段与语义阶段所需的结构。
- **ASTCache**：`RawMangledName -> TopLevelDeclCache` 的映射，记录顶层声明的缓存信息。
- **TopLevelDeclCache**：包含：
  - `sigHash`：声明 API 的哈希（如命名参数名）
  - `srcUse`：ABI 与源码使用（如 foreign、@Annotation、public）
  - `bodyHash`：对 API 无影响的主体哈希（如 @Overflow、行号）；类型声明中还可记录可访问性与约束
  - `astKind`、`isGV`、`gvid`（全局变量索引）、`members`、`extends`、`instVarHash`、`virtHash`、`cgMangle` 等
- **DeclCacheBase / MemberDeclCache**：成员级缓存（含 `rawMangle` 等）。
- **GlobalVarIndex**：文件 + 声明在文件中的序号，用于判断顶层/成员声明顺序是否变化。
- **NameUsage**：记录类/包声明的名称使用（父声明、包限定等），用于语义阶段缓存与污染传播。
- **OptEffectStrMap / OptEffectNodeMap**：记录 CHIR 优化对增量编译的“污染”影响（某 decl 的优化影响了哪些其他 decl）。

### IncreResult 与 IncreKind

- **IncreResult**（`include/cangjie/IncrementalCompilation/IncrementalScopeAnalysis.h`）：增量作用域分析的结果。
  - `kind`：`IncreKind` 枚举（`NO_CHANGE`、`INCR`、`ROLLBACK`、`EMPTY_PKG`、`INVALID`）。
  - `declsToRecompile`：需要重新编译的声明集合。
  - `deleted` / `deletedMangleNames`：已删除的 raw mangle 名（用于代码生成侧清理）。
  - `cacheInfo`：本次可用的编译缓存。
  - `mangle2decl`：RawMangledName 到 Decl 的映射。
  - `reBoxedTypes`：需要重新装箱的类型等。
- **IncreKind**：表示本次是增量（INCR）、无变更（NO_CHANGE）、回退全量（ROLLBACK）、空包（EMPTY_PKG）或无效（INVALID）。

## 主要组件

### 1. ASTCacheCalculator

- **位置**：`src/IncrementalCompilation/ASTCacheCalculator.cpp`，头文件 `include/cangjie/IncrementalCompilation/ASTCacheCalculator.h`。
- **职责**：遍历 AST，计算为后续增量编译需要保留的信息，以及用于分析“相对上次编译哪些声明发生变化”的数据。
- **输出**：`mangled2Decl`（RawMangledName -> Decl）、`ASTCache ret`、`duplicatedMangleNames`、`directExtends`、`order`（全局声明写入缓存的顺序）、`FileMap fileMap`。
- **说明**：同时收集同一被扩展类型的 extend 声明，便于在缓存中统一处理 direct extends。

### 2. ASTDiff

- **位置**：`src/IncrementalCompilation/ASTDiff.cpp`，头文件 `src/IncrementalCompilation/ASTDiff.h`（实现内部头文件）。
- **职责**：对比当前 AST 与上次缓存的 AST，得到“变更”描述。
- **关键结构**：
  - **CommonChange**：函数/变量/属性等声明级变更，包含 `sig`、`srcUse`、`body` 等布尔字段。
  - **TypeChange**：类型声明级变更，包含 `instVar`、`virtFun`、`sig`、`srcUse`、`body`、`order` 以及 `changed`、`added`、`del` 列表。
- **用途**：为污染分析提供“谁变了”的输入。

### 3. PollutionAnalyzer（污染分析）

- **位置**：`src/IncrementalCompilation/PollutionAnalyzer.cpp`，头文件 `src/IncrementalCompilation/PollutionAnalyzer.h`（实现内部）。
- **职责**：根据 AST 差异与类型/继承/扩展关系，分析“受影响的”声明集合（被污染者），得到需要一起重新编译的 decl 集合。
- **依赖**：`ASTDiff` 的变更结果、`CompilationCache`、`TypeMap`（接口扩展关系、父子类型关系、extend 映射等）、CHIR 优化的 `OptEffectStrMap` 等。
- **TypeMap**：维护接口与实现关系、extend 声明与被扩展类型关系，用于在类型变更时传播污染。
- **输出**：与增量作用域分析配合，最终得到 `declsToRecompile` 等。

### 4. IncrementalScopeAnalysis（增量作用域分析）

- **位置**：`src/IncrementalCompilation/IncrementalScopeAnalysis.cpp`，头文件 `include/cangjie/IncrementalCompilation/IncrementalScopeAnalysis.h`。
- **职责**：增量编译的“入口分析”，综合 AST 缓存、当前 AST、缓存信息、导入关系等，决定本次是增量还是全量、以及需要重新编译的声明集合。
- **入口**：`IncreResult IncrementalScopeAnalysis(IncrementalScopeAnalysisArgs&& args)`。
- **参数**：`IncrementalScopeAnalysisArgs` 包含：当前包的 raw mangle 到 decl 映射、本次 AST 的 cache、源包 AST、全局选项、ImportManager、上次 CompilationCache、FileMap、directExtends 等。
- **输出**：`IncreResult`（kind、declsToRecompile、deleted、cacheInfo、mangle2decl、reBoxedTypes 等）。

### 5. 缓存序列化与依赖序列化

- **CachedDataSerialization**：缓存数据的序列化/反序列化（`CachedDataSerialization.cpp`）。
- **CompilationCacheSerialization**：编译缓存结构的序列化（`CompilationCacheSerialization.h`、相关实现）。
- **DependencySerialization**：依赖信息的序列化（`DependencySerialization.cpp`）。
- **Schema**：`schema/IncrementalCompilationFormat.fbs` 定义增量编译持久化格式。

## 增量编译流程（概念）

1. **加载上次缓存**：读取 CompilationCache、FileMap、依赖信息等。
2. **解析当前源码**：得到当前 AST，可选地仅解析变更过的文件或受影响模块。
3. **计算当前 AST 缓存**：`ASTCacheCalculator::Walk()` 得到当前 AST 的 cache、mangled2Decl、order、directExtends、FileMap。
4. **AST 差异**：`ASTDiff` 对比当前 AST 与上次缓存，得到 CommonChange / TypeChange。
5. **污染分析**：`PollutionAnalyzer` 根据差异与类型/扩展/优化 effect 关系，计算被污染的 decl 集合。
6. **增量作用域分析**：`IncrementalScopeAnalysis()` 综合以上结果，得到 `IncreResult`（NO_CHANGE / INCR / ROLLBACK 等）和 `declsToRecompile`。
7. **选择性重新编译**：仅对 `declsToRecompile` 中的声明重新进行语义分析、CHIR 生成与优化、代码生成；其余复用缓存或已有目标代码。
8. **写回缓存**：将新的 CompilationCache、依赖、AST 缓存等写回持久化存储。

（实际调用顺序与是否全量回退由驱动层与 Frontend 决定，此处为逻辑流程。）

## 关键文件一览

| 组件               | 头文件 | 实现 |
|--------------------|--------|------|
| CompilationCache   | `include/cangjie/IncrementalCompilation/CompilationCache.h` | — |
| ASTCacheCalculator | `include/cangjie/IncrementalCompilation/ASTCacheCalculator.h` | `src/IncrementalCompilation/ASTCacheCalculator.cpp` |
| IncrementalScopeAnalysis | `include/cangjie/IncrementalCompilation/IncrementalScopeAnalysis.h` | `src/IncrementalCompilation/IncrementalScopeAnalysis.cpp` |
| ASTDiff            | `src/IncrementalCompilation/ASTDiff.h` | `src/IncrementalCompilation/ASTDiff.cpp` |
| PollutionAnalyzer  | `src/IncrementalCompilation/PollutionAnalyzer.h` | `src/IncrementalCompilation/PollutionAnalyzer.cpp` |
| 序列化             | `CompilationCacheSerialization.h` 等 | `CachedDataSerialization.cpp`、`DependencySerialization.cpp` |
| Schema             | — | `schema/IncrementalCompilationFormat.fbs` |
| Utils              | `include/cangjie/IncrementalCompilation/Utils.h` | `src/IncrementalCompilation/Utils.cpp` |

## 与代码生成的衔接

- **IncrementalGen**（`src/CodeGen/IncrementalGen/`）：增量代码生成，根据 `declsToRecompile` 与 `deletedMangleNames` 等，只生成/更新受影响单元的 LLVM IR 或目标，并合并到已有模块。
- **OptEffectStrMap / OptEffectNodeMap**：CHIR 优化 pass 会产出“某 decl 的优化影响了哪些其他 decl”的映射，供污染分析判断优化导致的依赖，从而正确扩大重编译范围。

## 相关文档

- [CHIR 优化](./chir-optimization.md)（优化 effect 与增量）
- [模块系统](./module-system.md)（ImportManager、模块依赖）
- [代码导航 - 目录结构](../code-navigation/directory-structure.md)
- [架构 - 数据流](../architecture/data-flow.md)
