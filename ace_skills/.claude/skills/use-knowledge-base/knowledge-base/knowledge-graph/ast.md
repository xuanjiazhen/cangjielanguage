# AST (抽象语法树) — 类关系图

```mermaid
classDiagram
    class ASTCloner {
        -83 private methods
    }
    class Ty {
        <<struct>>
        -75 private methods
    }
    class Searcher {
        <<class>>
        +Search()
        +InvalidateCacheBut()
        +GetScopeNamesByPrefix()
        -21 private methods
    }
    class ASTContext {
        <<class>>
        +ASTContext()
        +~ASTContext()
        +DeleteDesugarExpr()
        +DeleteInvertedIndexes()
        +DeleteCurrentInvertedIndexes()
        +ClearTypeCheckCache()
        +RemoveTypeCheckCache()
        +SkipSynForCorrectTy()
        -1 private methods
    }
    class Node {
        <<struct>>
        -19 private methods
    }
    class IntLiteral {
        +IntLiteral()
        +InitIntLiteral()
        +CalcWrappingAndSaturatingVal()
        +CalcWrappingAndSaturatingVal()
        +~IntLiteral()
        +CalcWrappingAndSaturatingVal()
        +SetWrappingValue()
        +SetSaturatingValue()
        -3 private methods
    }
    class Decl {
        <<struct>>
        -10 private methods
    }
    Node <|-- Decl
    class Identifier {
        <<struct>>
        -8 private methods
    }
    class Trie {
        +Insert()
        +Insert()
        +Insert()
        +Insert()
        +Delete()
        +GetPrefixRootNode()
        +PrefixMatch()
        +SuffixMatch()
    }
    class QueryParser {
        <<class>>
        +Parse()
        -6 private methods
    }
    class PosSearchApi {
        <<class>>
        +PosToStr()
        +FindCommonRootInPosTrie()
        +FindCommonRootInPosTrie()
        +GetIDsGreaterThanPos()
        +GetIDsLessThanPos()
        +UpdatePosLimit()
    }
    class ClassTy {
        <<struct>>
        -6 private methods
    }
    class EnumTy {
        <<struct>>
        -6 private methods
    }
    Ty <|-- EnumTy
    class ImportContent {
        <<struct>>
        -5 private methods
    }
    Node <|-- ImportContent
    class InterfaceTy {
        <<struct>>
        -5 private methods
    }
    class StructTy {
        <<struct>>
        -5 private methods
    }
    Ty <|-- StructTy
    class ASTTypeValidator {
        +~ASTTypeValidator()
        +Walker()
        +CJC_ASSERT()
        +CJC_ASSERT()
        +CJC_ASSERT()
    }
    class SrcIdentifier {
        <<struct>>
        -4 private methods
    }
    Identifier <|-- SrcIdentifier
    class Reference {
        <<struct>>
        -4 private methods
    }
    class InvertedIndex {
        <<struct>>
        -3 private methods
    }
    class AttributePack {
        +~AttributePack()
        +GetAllIdxOfAttr()
        +ToString()
    }
    class RefType {
        <<struct>>
        -3 private methods
    }
    class InheritableDecl {
        -3 private methods
    }
    Decl <|-- InheritableDecl
    class FuncDecl {
        <<struct>>
        -3 private methods
    }
    Decl <|-- FuncDecl
    class PropDecl {
        <<struct>>
        -3 private methods
    }
    class MacroExpandExpr {
        <<struct>>
        -3 private methods
    }
    class NameReferenceExpr {
        <<struct>>
        -3 private methods
    }
    class UnionTy {
        <<struct>>
        -3 private methods
    }
    Ty <|-- UnionTy
    class IntersectionTy {
        <<struct>>
        -3 private methods
    }
    Ty <|-- IntersectionTy
    class TypeAliasTy {
        -3 private methods
    }
    Ty <|-- TypeAliasTy
```

## 源文件

共 33 个文件。主要文件：

- `include/cangjie/AST/Node.h` (122 classes, 2 functions)
- `src/AST/PrintNode.cpp` (0 classes, 103 functions)
- `include/cangjie/AST/Types.h` (26 classes, 0 functions)
- `src/AST/Create.cpp` (0 classes, 48 functions)
- `src/AST/Utils.cpp` (0 classes, 47 functions)
- `include/cangjie/AST/Utils.h` (2 classes, 19 functions)
- `include/cangjie/AST/Cache.h` (6 classes, 0 functions)
- `include/cangjie/AST/ASTCasting.h` (0 classes, 17 functions)
- `include/cangjie/AST/Searcher.h` (5 classes, 0 functions)
- `src/AST/RecoverDesugar.cpp` (0 classes, 11 functions)
- `include/cangjie/AST/ASTContext.h` (3 classes, 0 functions)
- `include/cangjie/AST/Comment.h` (3 classes, 0 functions)
- `include/cangjie/AST/Symbol.h` (3 classes, 0 functions)
- `src/AST/Node.cpp` (1 classes, 4 functions)
- `include/cangjie/AST/Identifier.h` (2 classes, 0 functions)
- `src/AST/Clone.cpp` (0 classes, 6 functions)
- `src/AST/ASTTypeValidator.cpp` (1 classes, 1 functions)
- `src/AST/IntLiteral.cpp` (0 classes, 4 functions)
- `include/cangjie/AST/AttributePack.h` (1 classes, 0 functions)
- `include/cangjie/AST/Clone.h` (1 classes, 0 functions)
