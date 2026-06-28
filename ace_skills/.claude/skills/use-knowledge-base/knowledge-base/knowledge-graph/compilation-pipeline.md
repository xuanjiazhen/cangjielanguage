# 仓颉编译器 — 编译流水线

```mermaid
graph LR
    Source["源代码<br/>.cj 文件"] --> Lex["Lex<br/>词法分析"]
    Lex --> |Token流| Parse["Parse<br/>语法分析"]
    Parse --> |AST| Sema["Sema<br/>语义分析"]
    Sema --> |类型标注AST| CHIR["CHIR<br/>高级IR生成"]
    CHIR --> |优化后CHIR| CodeGen["CodeGen<br/>代码生成"]
    CodeGen --> |LLVM IR| LLVM["LLVM<br/>后端"]
    LLVM --> Object["目标文件<br/>.o"]

    Macro["Macro<br/>宏展开"] -.-> Parse
    Modules["Modules<br/>模块系统"] -.-> Sema
    Mangle["Mangle<br/>名称修饰"] -.-> CodeGen
    Driver["Driver<br/>编译驱动"] ==> Source
    Driver ==> Object

    classDef core fill:#4CAF50,stroke:#333,color:#fff
    classDef support fill:#2196F3,stroke:#333,color:#fff
    classDef external fill:#FF9800,stroke:#333,color:#fff
    class Lex,Parse,Sema,CHIR,CodeGen core
    class Macro,Modules,Mangle,Driver support
    class Source,Object,LLVM external
```

## 各阶段关键类

| 阶段 | 入口类 | 核心方法 | 输入 | 输出 |
|------|--------|----------|------|------|
| Lex | `Lexer` | `GetNextToken()` | 源代码字符流 | Token 流 |
| Parse | `Parser` | `ParseTopLevel()` | Token 流 | AST |
| Sema | `TypeChecker` | `TypeCheckForPackages()` | AST | 类型标注 AST |
| CHIR | `CHIRBuilder` | `Build()` | AST | CHIR IR |
| CodeGen | `CGModule` | `EmitModule()` | CHIR IR | LLVM IR |
| Macro | `MacroExpander` | `Expand()` | AST 片段 | 展开后 AST |

## 数据流说明

1. **Lex → Parse**: Lexer 将源代码分解为 Token 流，Parser 消费 Token 构建 AST
2. **Parse → Sema**: Parser 生成未类型化的 AST，Sema 进行类型检查、符号解析、泛型实例化
3. **Sema → CHIR**: 语义分析后的 AST 被转换为 CHIR（Cangjie High-level IR），进行高级优化
4. **CHIR → CodeGen**: 优化后的 CHIR 被翻译为 LLVM IR，最终由 LLVM 后端生成目标代码
5. **Macro**: 宏展开发生在 Parse 阶段，通过独立的 MacroServer 进程处理
6. **Driver**: 编译驱动协调整个流水线，管理编译选项和文件 I/O
