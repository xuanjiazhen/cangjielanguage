# 架构文档索引

> Last Updated: 2026-03-19
> Version: 1.0.0

本目录包含仓颉编译器架构相关文档。

## 文档列表

| 文档 | 说明 |
|------|------|
| [overview.md](overview.md) | 编译器整体架构、模块总览、源码结构、模块间关系 |
| [pipeline.md](pipeline.md) | 各阶段输入输出、支撑流程、错误处理；CHIR 优化见 [chir-optimization](../../concepts/chir-optimization.md) |
| [frontend.md](frontend.md) | Lex / Parse / Sema / AST 职责、关键类与处理流程 |
| [backend.md](backend.md) | CHIR 与 CodeGen 职责、LLVM 集成、增量代码生成 |
| [data-flow.md](data-flow.md) | 各阶段数据变换、支撑系统数据流、诊断信息流 |
