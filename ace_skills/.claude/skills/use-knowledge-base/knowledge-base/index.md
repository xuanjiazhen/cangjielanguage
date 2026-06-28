# Cangjie Compiler Knowledge Base

**Last Updated:** 2026-03-19  
**Version:** 1.0.0

## Quick Navigation

| 领域 | 链接 | 说明 |
|------|------|------|
| 架构 | [architecture/index.md](./architecture/index.md) | 编译器整体架构、管线、前端、后端、数据流 |
| 模块 | [modules/index.md](./modules/index.md) | Lex、Parse、AST、Sema、CHIR、CodeGen、Driver、Macro、Mangle、Modules、Utils 等 |
| 概念 | [concepts/index.md](./concepts/index.md) | AST、CHIR、CHIR 优化、增量编译、类型系统、条件编译、名称修饰、序列化等 |
| 工作流 | [workflows/index.md](./workflows/index.md) | 构建、添加特性、调试、测试 |
| 代码导航 | [code-navigation/index.md](./code-navigation/index.md) | 目录结构、关键文件、命名约定 |

## How to Use This Knowledge Base

- **不确定查什么**：从本页或 [concepts/index.md](./concepts/index.md) 进入对应领域。
- **查模块/类/文件**：用 [code-navigation/key-files.md](./code-navigation/key-files.md) 与 [code-navigation/directory-structure.md](./code-navigation/directory-structure.md)。
- **查优化/增量编译**：直接看 [concepts/chir-optimization.md](./concepts/chir-optimization.md)、[concepts/incremental-compilation.md](./concepts/incremental-compilation.md)。
- 详细检索策略见技能说明（use-knowledge-base 的 SKILL.md）。

## Architecture Overview

仓颉编译器将仓颉语言源码编译为可执行文件，采用前端–CHIR–代码生成的分层架构：

```
Source Code → Lex → Parse → Sema → CHIR（含优化）→ CodeGen → LLVM → Executable
```

- **前端**：Lex（词法）、Parse（语法）、Sema（语义），产出带类型 AST。
- **CHIR**：高层中间表示，含 AST2CHIR、多种优化 pass 与分析，详见 [concepts/chir-optimization.md](./concepts/chir-optimization.md)。
- **CodeGen**：CHIR → LLVM IR；增量编译时由 [IncrementalCompilation](./concepts/incremental-compilation.md) 决定重编范围。

## Key Directories（编译器仓库内）

| 目录 | 说明 |
|------|------|
| `src/` | 各模块实现（Lex、Parse、Sema、CHIR、CodeGen、Driver、Macro、Mangle、Modules、Utils、Basic、Option、ConditionalCompilation、IncrementalCompilation、MetaTransformation 等） |
| `include/cangjie/` | 公共头文件，与 `src/` 下模块一一对应 |
| `unittests/` | 单元测试，按模块划分子目录（如 IncrCompile 对应增量编译） |
| `schema/` | FlatBuffers 序列化格式（BCHIRFormat.fbs、ModuleFormat.fbs、IncrementalCompilationFormat.fbs 等） |
| `doc/`、`docs/` | 设计文档与说明 |
| `figures/` | 架构图等资源 |
| `cmake/` | CMake 构建配置 |
| `demangler/` | 独立反修饰工具 |
| `utils/` | 构建与开发用脚本 |

更多路径与关键文件见 [code-navigation/directory-structure.md](./code-navigation/directory-structure.md) 与 [code-navigation/key-files.md](./code-navigation/key-files.md)。
