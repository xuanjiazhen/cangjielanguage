# CHIR 优化

**Last Updated:** 2026-03-19  
**Version:** 1.0.0

## 概述

CHIR 优化在仓颉高层中间表示（CHIR）上执行一系列优化 pass，在保持语义等价的前提下提升运行效率、减少冗余代码、便于后续代码生成。优化 pass 通常依赖 CHIR 分析模块（如类型分析、常量分析、值范围分析）的结果。

## 优化 Pass 列表与说明

以下 pass 位于 `src/CHIR/Optimization/`，头文件位于 `include/cangjie/CHIR/Optimization/`。

### 1. Devirtualization（去虚化）

- **作用**：将可确定目标类型的虚调用（`Invoke`）改写为直接调用（`Apply`），减少虚表查找与间接调用开销。
- **依赖分析**：`TypeAnalysis`（类型分析）、`DevirtualizationInfo`（去虚化信息）。通过 `TypeAnalysisWrapper` 获取调用点的类型域，若可确定唯一具体类型则改写为直接调用。
- **关键接口**：`Devirtualization::RunOnFuncs()` 为入口；`CollectContainInvokeExprFuncs()` 收集含 `Invoke` 的函数；支持两轮去虚化（首轮后冻结部分函数，再对冻结函数做二次类型分析与去虚化）。
- **关键文件**：`Devirtualization.h/cpp`、`Analysis/TypeAnalysis.*`、`Analysis/DevirtualizationInfo.*`。

### 2. FunctionInline（函数内联）

- **作用**：在 CHIR 上对满足条件的调用点进行函数内联，减少调用开销、扩大后续优化范围。
- **策略**：与优化级别（`GlobalOptions::OptimizationLevel`）相关；实现中常见按指令数等阈值控制内联（如文档提到的约 20 条指令阈值）。
- **关键接口**：`FunctionInline::Run(Func& func)`；`GetEffectMap()` 返回本 pass 对增量编译影响的 effect map。
- **关键文件**：`FunctionInline.h/cpp`、`CHIRBuilder`、`Option/Option.h`。

### 3. ConstPropagation（常量传播）

- **作用**：利用常量分析结果，将已知为常量的值传播到使用点，替换为常量并触发后续死代码等优化。
- **依赖分析**：常量值分析（ConstAnalysis / ConstAnalysisWrapper）。
- **关键接口**：`ConstPropagation` 构造函数接收分析 wrapper；`Run()` 为包/函数级入口；`GetEffectMap()`、`GetFuncsNeedRemoveUnreachableBlocks()` 用于增量与不可达块清理。
- **关键文件**：`ConstPropagation.h/cpp`、`Analysis/ConstAnalysis.*`。

### 4. DeadCodeElimination（死代码消除）

- **作用**：消除无用函数、无用表达式、Nothing 类型相关代码、不可达基本块等，并可选报告不可达块/未使用块告警。
- **子步骤**：无用函数消除、无用表达式消除、Nothing 类型删除、不可达块消除与告警、移除标记为不可达的块。
- **关键接口**：多个 `Run*` / `Process*` 方法分别对应上述子步骤。
- **关键文件**：`DeadCodeElimination.h/cpp`。

### 5. RangePropagation（范围传播）

- **作用**：利用值范围分析结果进行优化（如基于范围的剪枝、条件简化等）。
- **依赖分析**：范围分析（ValueRangeAnalysis 等）的 wrapper。
- **关键接口**：构造函数接收范围分析 wrapper；`Run()` 为包/函数级入口；`GetEffectMap()`、`GetFuncsNeedRemoveUnreachableBlocks()` 用于增量与不可达块。
- **关键文件**：`RangePropagation.h/cpp`、`Analysis/ValueRangeAnalysis.*`、`Analysis/ConstantRange.*` 等。

### 6. LambdaInline（Lambda 内联）

- **作用**：在满足条件时将 lambda 表达式内联到调用点，减少闭包分配与间接调用。
- **关键接口**：`LambdaInline` 构造函数与 `Run()`（或等价入口）。
- **关键文件**：`LambdaInline.h/cpp`。

### 7. RedundantLoadElimination（冗余加载消除）

- **作用**：将重复的加载表达式替换为已有值，避免重复内存访问。
- **关键接口**：构造函数与 `Run()` 类入口。
- **关键文件**：`RedundantLoadElimination.h/cpp`。

### 8. UselessAllocateElimination（无用分配消除）

- **作用**：删除 CHIR 中未被使用或可证明无副作用的分配指令。
- **关键接口**：`Run()` 类入口。
- **关键文件**：`UselessAllocateElimination.h/cpp`。

### 9. MergeBlocks（基本块合并）

- **作用**：将可合并的连续基本块合并，简化控制流图。
- **关键接口**：构造函数、包/函数级 `Run()`。
- **关键文件**：`MergeBlocks.h/cpp`。

### 10. UnitUnify（Unit 类型统一）

- **作用**：将函数内多处使用的 Unit 统一为一个，减少冗余 Unit 值。
- **关键接口**：构造函数与 `Run()`。
- **关键文件**：`UnitUnify.h/cpp`。

### 11. RedundantFutureRemoval（冗余 Future 消除）

- **作用**：在 spawn 表达式中用闭包调用等形式替换冗余的 future 对象，简化并发相关 IR。
- **关键接口**：`Run()` 类入口。
- **关键文件**：`RedundantFutureRemoval.h/cpp`。

### 12. RedundantGetOrThrowElimination（冗余 GetOrThrow 消除）

- **作用**：将可证明已为确定值的 `GetOrThrow` 调用替换为直接使用该值。
- **依赖分析**：GetOrThrow 结果分析（GetOrThrowResultAnalysis）等。
- **关键接口**：构造函数与 `Run()`。
- **关键文件**：`RedundantGetOrThrowElimination.h/cpp`、`Analysis/GetOrThrowResultAnalysis.*`。

### 13. ArrayLambdaOpt（数组 Lambda 优化）

- **作用**：将用 lambda 初始化的数组等模式优化为更直接的值初始化形式。
- **关键接口**：构造函数与包级 `Run()`。
- **关键文件**：`ArrayLambdaOpt.h/cpp`。

### 14. ArrayListConstStartOpt（数组列表常量起始优化）

- **作用**：对仓颉 ArrayList 循环及起始点进行优化，利用常量起始信息简化循环或访问。
- **关键接口**：构造函数、包级 `Run()`、`GetEffectMap()`。
- **关键文件**：`ArrayListConstStartOpt.h/cpp`。

### 15. OptFuncRetType（函数返回类型优化）

- **作用**：将返回类型为 Unit 的函数优化为 Void 返回等，便于后端生成更简代码。
- **关键接口**：见头文件 `OptFuncRetType.h` 中注释。
- **关键文件**：`OptFuncRetType.h/cpp`。

### 16. GetRefToArrayElem（数组元素引用获取）

- **作用**：对 `ARRAY_GET_UNCHECKED` 等内建进行优化，生成更高效的数组元素引用/访问。
- **关键接口**：`Run()` 类入口。
- **关键文件**：`GetRefToArrayElem.h/cpp`。

### 辅助组件

- **BlockGroupCopyHelper**：为内联等 pass 提供基本块组复制与值映射，非独立优化 pass。  
  文件：`BlockGroupCopyHelper.h/cpp`。

## 分析模块与优化的对应关系

| 优化 Pass           | 主要依赖分析                 |
|---------------------|------------------------------|
| Devirtualization    | TypeAnalysis, DevirtualizationInfo |
| ConstPropagation    | ConstAnalysis / ConstAnalysisWrapper |
| RangePropagation    | ValueRangeAnalysis / 范围域  |
| RedundantGetOrThrowElimination | GetOrThrowResultAnalysis |
| 其他                | 可能依赖 CallGraph、ReachingDefinition、MaybeInit/MaybeUninit 等 |

分析实现位于 `src/CHIR/Analysis/`，包括但不限于：`TypeAnalysis`、`ConstAnalysis`、`ValueRangeAnalysis`、`CallGraphAnalysis`、`ReachingDefinitionAnalysis`、`MaybeInitAnalysis`、`MaybeUninitAnalysis`、`GetOrThrowResultAnalysis`、`DevirtualizationInfo` 以及各类域与工具（Arithmetic、BoolDomain、SInt、ValueDomain 等）。

## 执行顺序与集成

优化 pass 的调用顺序由 CHIR 管线（如 `src/CHIR/CHIR.cpp` 或相关调度逻辑）决定；部分 pass 会产出 `OptEffectCHIRMap` / `OptEffectStrMap`，供增量编译的污染分析使用。  
具体顺序与开关可查阅 `CHIR.cpp` 及编译选项。

## 相关文档

- [CHIR 概念](./chir.md)
- [CHIR 模块](../modules/chir.md)
- [代码导航 - 关键文件](../code-navigation/key-files.md)
