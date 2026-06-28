# 仓颉编译器 — 模块依赖全景图

```mermaid
graph TD
    classDef pipeline fill:#4CAF50,stroke:#333,color:#fff
    classDef support fill:#2196F3,stroke:#333,color:#fff
    classDef infra fill:#9E9E9E,stroke:#333,color:#fff

    ast["AST (抽象语法树)<br/>33 files, 182 classes"]
    basic["Basic (基础设施)<br/>20 files, 39 classes"]
    chir["CHIR (高级IR)<br/>199 files, 386 classes"]
    codegen["CodeGen (代码生成)<br/>81 files, 96 classes"]
    conditional_compilation["ConditionalCompilation (条件编译)<br/>3 files, 2 classes"]
    driver["Driver (编译驱动)<br/>27 files, 26 classes"]
    frontend["Frontend (前端协调)<br/>9 files, 13 classes"]
    frontend_tool["FrontendTool<br/>6 files, 4 classes"]
    incremental_compilation["IncrementalCompilation (增量编译)<br/>17 files, 38 classes"]
    lex["Lex (词法分析)<br/>4 files, 6 classes"]
    macro["Macro (宏展开)<br/>22 files, 23 classes"]
    mangle["Mangle (名称修饰)<br/>10 files, 13 classes"]
    meta_transformation["MetaTransformation (元变换)<br/>1 files, 4 classes"]
    modules["Modules (模块系统)<br/>20 files, 21 classes"]
    option["Option (编译选项)<br/>5 files, 14 classes"]
    parse["Parse (语法分析)<br/>23 files, 19 classes"]
    sema["Sema (语义分析)<br/>175 files, 161 classes"]
    utils["Utils (工具库)<br/>28 files, 28 classes"]

    ast --> basic
    ast --> lex
    ast --> parse
    ast --> utils
    basic --> ast
    basic --> lex
    basic --> option
    basic --> utils
    chir --> ast
    chir --> basic
    chir --> driver
    chir --> incremental_compilation
    chir --> mangle
    chir --> meta_transformation
    chir --> modules
    chir --> option
    chir --> sema
    chir --> utils
    codegen --> basic
    codegen --> chir
    codegen --> frontend
    codegen --> frontend_tool
    codegen --> incremental_compilation
    codegen --> mangle
    codegen --> option
    codegen --> utils
    conditional_compilation --> ast
    conditional_compilation --> basic
    conditional_compilation --> frontend
    conditional_compilation --> option
    conditional_compilation --> utils
    driver --> basic
    driver --> frontend_tool
    driver --> option
    driver --> utils
    frontend --> ast
    frontend --> basic
    frontend --> chir
    frontend --> conditional_compilation
    frontend --> driver
    frontend --> incremental_compilation
    frontend --> macro
    frontend --> mangle
    frontend --> meta_transformation
    frontend --> modules
    frontend --> option
    frontend --> parse
    frontend --> sema
    frontend --> utils
    frontend_tool --> ast
    frontend_tool --> basic
    frontend_tool --> chir
    frontend_tool --> codegen
    frontend_tool --> driver
    frontend_tool --> frontend
    frontend_tool --> incremental_compilation
    frontend_tool --> macro
    frontend_tool --> modules
    frontend_tool --> parse
    frontend_tool --> sema
    frontend_tool --> utils
    incremental_compilation --> ast
    incremental_compilation --> basic
    incremental_compilation --> mangle
    incremental_compilation --> modules
    incremental_compilation --> parse
    incremental_compilation --> sema
    incremental_compilation --> utils
    lex --> basic
    lex --> utils
    macro --> ast
    macro --> basic
    macro --> conditional_compilation
    macro --> frontend
    macro --> lex
    macro --> modules
    macro --> parse
    macro --> utils
    mangle --> ast
    mangle --> basic
    mangle --> chir
    mangle --> driver
    mangle --> parse
    mangle --> utils
    modules --> ast
    modules --> basic
    modules --> chir
    modules --> frontend
    modules --> incremental_compilation
    modules --> lex
    modules --> mangle
    modules --> sema
    modules --> utils
    option --> basic
    option --> driver
    option --> utils
    parse --> ast
    parse --> basic
    parse --> incremental_compilation
    parse --> lex
    parse --> option
    parse --> utils
    sema --> ast
    sema --> basic
    sema --> driver
    sema --> frontend
    sema --> incremental_compilation
    sema --> macro
    sema --> mangle
    sema --> modules
    sema --> option
    sema --> parse
    sema --> utils
    utils --> ast
    utils --> basic
    utils --> chir
    utils --> driver
    utils --> frontend
    utils --> lex
    utils --> macro
    utils --> modules
    utils --> parse

    class lex parse ast sema chir codegen pipeline
    class conditional_compilation driver frontend_tool frontend incremental_compilation macro mangle meta_transformation modules support
    class utils basic option infra
```

**图例**: 🟢 编译流水线核心模块 | 🔵 支撑模块 | ⚫ 基础设施

## 模块统计

| 模块 | 文件数 | 类数 | 方法数 | 自由函数 |
|------|--------|------|--------|----------|
| AST (抽象语法树) | 33 | 182 | 429 | 273 |
| Basic (基础设施) | 20 | 39 | 390 | 66 |
| CHIR (高级IR) | 199 | 386 | 3140 | 782 |
| CodeGen (代码生成) | 81 | 96 | 730 | 383 |
| ConditionalCompilation (条件编译) | 3 | 2 | 21 | 1 |
| Driver (编译驱动) | 27 | 26 | 186 | 48 |
| Frontend (前端协调) | 9 | 13 | 107 | 29 |
| FrontendTool | 6 | 4 | 50 | 14 |
| IncrementalCompilation (增量编译) | 17 | 38 | 136 | 54 |
| Lex (词法分析) | 4 | 6 | 159 | 7 |
| Macro (宏展开) | 22 | 23 | 246 | 105 |
| Mangle (名称修饰) | 10 | 13 | 62 | 111 |
| MetaTransformation (元变换) | 1 | 4 | 2 | 2 |
| Modules (模块系统) | 20 | 21 | 329 | 92 |
| Option (编译选项) | 5 | 14 | 103 | 27 |
| Parse (语法分析) | 23 | 19 | 856 | 87 |
| Sema (语义分析) | 175 | 161 | 2304 | 1029 |
| Utils (工具库) | 28 | 28 | 121 | 182 |
| **合计** | **683** | **1075** | **9371** | **3292** |
