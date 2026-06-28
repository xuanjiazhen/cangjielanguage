# Module: Lex

Last Updated: 2026-03-19  
Version: 1.0.0

## Purpose

将源代码文本转换为 token 流，供 Parser 消费。条件编译指令在词法阶段被识别并与 ConditionalCompilation 模块协作处理。

## Key Components

- **Lexer**：主词法分析器，驱动扫描并生成 Token；常见 API 包括 `Next()`、`LookAhead(n)`、`Seeing(kinds)`、`GetTokens()` 等（具体以头文件为准）
- **Token**：词法单元，携带类型（TokenKind）与源码位置（SourceLocation）
- **TokenKind**：Token 类型枚举，定义在 `Basic/TokenKinds.h` 与 `Basic/Tokens.inc` 等，种类众多（200+）

## Public APIs

- `Lexer::tokenize(const std::string& source)`: 将源代码字符串转换为 token 列表
- `Lexer::getNextToken()`: 获取下一个 token
- `Lexer::peekToken()`: 查看下一个 token 但不消费
- `Token::getKind()`: 获取 token 类型
- `Token::getLocation()`: 获取源码位置
- `Token::getValue()`: 获取 token 值

## Dependencies

- **Basic**：Token 类型定义（TokenKinds、Tokens.inc 等）位于 `include/cangjie/Basic/`；Lex 自身实现不依赖其他前端模块

## Source Locations

**Headers:**
- `include/cangjie/Lex/Lexer.h`
- `include/cangjie/Lex/Token.h`
- `include/cangjie/Lex/AnnotationToken.h`
- `include/cangjie/Lex/Tokens.inc`
- `include/cangjie/Lex/AnnotationTokens.inc`

**Implementations:**
- `src/Lex/Lexer.cpp`
- `src/Lex/LexerDiag.cpp`
- `src/Lex/LexerImpl.cpp`

**Tests:**
- `unittests/Lex/`

## Usage Examples

```cpp
// 创建词法分析器并分析源代码
Lexer lexer(sourceCode);
std::vector<Token> tokens = lexer.tokenize(sourceCode);

// 逐个获取 token
Token tok = lexer.getNextToken();
TokenKind kind = tok.getKind();
SourceLocation loc = tok.getLocation();
```

## Related Concepts

- [AST](../concepts/ast.md)
- [Conditional Compilation](../concepts/conditional-compilation.md)（词法阶段识别条件编译指令）

## Related Workflows

- [Adding Feature](../workflows/adding-feature.md)
- [Code Navigation - Key Files](../code-navigation/key-files.md)（Lex 关键文件列表）
