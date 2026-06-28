# Parse (语法分析) — 类关系图

```mermaid
classDiagram
    class CNodeWalker {
        -444 private methods
    }
    class ParserImpl {
        +~ParserImpl()
        +GetLineNum()
        +ParseTopLevel()
        +ParseExpr()
        +ParseType()
        +EnableCustomAnno()
        +GetProcessedTokens()
        +GetPrimaryDeclIdentRawValue()
        -210 private methods
    }
    class Parser {
        <<class>>
        +~Parser()
        +GetLineNum()
        +ParseTopLevel()
        +ParseDecl()
        +ParseExpr()
        +ParseExprLibast()
        +ParseType()
        +ParsePattern()
        -12 private methods
    }
    class ASTHasherImpl {
        -40 private methods
    }
    class OCFFIParserImpl {
        +~OCFFIParserImpl()
        +CheckAnnotation()
        +CheckInitAnnotation()
        +CheckOptionalAnnotation()
        +CheckMirrorSignature()
        +CheckImplSignature()
        +CheckMirrorSignature()
        +DiagObjCMirrorCannotHaveFinalizer()
        -12 private methods
    }
    class JFFIParserImpl {
        +~JFFIParserImpl()
        +CheckAnnotation()
        +CheckMirrorSignature()
        +CheckImplSignature()
        +CheckJavaHasDefaultAnnotation()
        +IsAbstractFunction()
        +DiagJavaMirrorCannotHaveFinalizer()
        +DiagJavaMirrorCannotHavePrivateMember()
        -4 private methods
    }
    class FFIParserImpl {
        +~FFIParserImpl()
        +CheckAnnotationsConflict()
        +CheckAnnotations()
        +CheckForeignNameAnnotation()
        +CheckZeroOrSingleStringLitArgAnnotation()
        +CheckNoArgAnnotation()
        +CheckClassLikeSignature()
        +CheckFuncSignature()
        -4 private methods
    }
    class MPParserImpl {
        +~MPParserImpl()
        +SetCompileOptions()
        +CheckCJMPModifiers()
        +CheckCJMPDecl()
        +HasCJMPModifiers()
        +CheckCJMPCtorPresence()
        -5 private methods
    }
    class ASTHasher {
        +Init()
        +HashDeclBody()
        +HashDeclSignature()
        +HashSpecs()
        +SigHash()
        +SrcUseHash()
        +BodyHash()
        +ImportedDeclBodyHash()
    }
    class ASTChecker {
        +CheckAST()
        +CheckAST()
        +CheckBeginEnd()
        +CheckBeginEnd()
        -2 private methods
    }
    class ParserScope {
        +~ParserScope()
    }
    class CommentGroupsLocInfo {
        <<struct>>
    }
```

## 源文件

共 23 个文件。主要文件：

- `src/Parse/AttachComment.cpp` (2 classes, 21 functions)
- `src/Parse/ParserImpl.h` (4 classes, 8 functions)
- `src/Parse/ParserModifierRules.cpp` (3 classes, 10 functions)
- `src/Parse/ASTHasher.cpp` (1 classes, 8 functions)
- `src/Parse/ParseAtom.cpp` (0 classes, 9 functions)
- `src/Parse/ParserDiag.cpp` (1 classes, 4 functions)
- `include/cangjie/Parse/Parser.h` (1 classes, 1 functions)
- `src/Parse/ParseCJMPDecl.cpp` (0 classes, 4 functions) — This file implements parse and check CJMP Decl. /
- `src/Parse/ParseExpr.cpp` (0 classes, 4 functions)
- `src/Parse/ParseMacro.cpp` (0 classes, 4 functions) — This file implements macro parse apis. /
- `include/cangjie/Parse/ASTChecker.h` (1 classes, 0 functions)
- `include/cangjie/Parse/ASTHasher.h` (1 classes, 0 functions)
- `include/cangjie/Parse/ParseModifiersRules.h` (1 classes, 0 functions)
- `src/Parse/MPParserImpl.h` (1 classes, 0 functions)
- `src/Parse/NativeFFI/FFIParserImpl.h` (1 classes, 0 functions)
- `src/Parse/NativeFFI/Java/JFFIParserImpl.h` (1 classes, 0 functions)
- `src/Parse/NativeFFI/ObjC/OCFFIParserImpl.h` (1 classes, 0 functions)
- `src/Parse/ParseDecl.cpp` (0 classes, 3 functions) — This file implements pattern decl parse apis. /
- `src/Parse/ParserUtils.cpp` (0 classes, 3 functions)
- `src/Parse/NativeFFI/FFIParserImpl.cpp` (0 classes, 2 functions)
