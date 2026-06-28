# Lex (词法分析) — 类关系图

```mermaid
classDiagram
    class LexerImpl {
        +EnterNormalMod()
        +EnterNormalMod()
        +tempLexer()
        +Next()
        +ReserveToken()
        +LookAhead()
        +Seeing()
        +LookAheadSkipNL()
        -102 private methods
    }
    class Lexer {
        +Lexer()
        +Lexer()
        +Lexer()
        +Lexer()
        +~Lexer()
        +Next()
        +LookAhead()
        +Seeing()
    }
    class Token {
        -14 private methods
    }
    class StringPart {
        <<struct>>
    }
    class LexerConfig {
        <<struct>>
    }
    class PositionHash32 {
        <<struct>>
    }
```

## 源文件

共 4 个文件。主要文件：

- `src/Lex/LexerImpl.h` (3 classes, 0 functions)
- `include/cangjie/Lex/Token.h` (2 classes, 2 functions)
- `src/Lex/Lexer.cpp` (0 classes, 5 functions)
- `include/cangjie/Lex/Lexer.h` (1 classes, 0 functions)
