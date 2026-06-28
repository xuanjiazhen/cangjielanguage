# Mangle (名称修饰) — 类关系图

```mermaid
classDiagram
    class BaseMangler {
        +BaseMangler()
        +BaseMangler()
        +Mangle()
        +Mangle()
        +ManglePackage()
        +MangleLambda()
        +GetMangledLocalFuncIndex()
        +IsLocalVariable()
        -8 private methods
    }
    class Cangjie {
        -19 private methods
    }
    class ManglerContext {
        +SaveGlobalWildcardVar()
        +SaveLocalWildcardVar2Decl()
        +SaveVar2CurDecl()
        +SaveFunc2CurDecl()
        +SaveLambda2CurDecl()
        +SaveExtend2CurFile()
        +CheckAllElementsWildcard()
    }
    class ASTMangler {
        <<class>>
        +ASTMangler()
        +~ASTMangler()
        +Mangle()
        +ManglePrimitiveType()
        +MangleBuiltinType()
        +TruncateExtendMangledName()
    }
    class CHIRMangler {
        <<class>>
        +CHIRMangler()
        +BaseMangler()
        -2 private methods
    }
    BaseMangler <|-- CHIRMangler
    class FunctionEntity {
    }
    class DataEntity {
    }
    class ExtendEntity {
    }
    class CompositeType {
    }
    class FunctionType {
    }
    class TupleType {
    }
```

## 源文件

共 10 个文件。主要文件：

- `src/Mangle/Compression.cpp` (0 classes, 38 functions)
- `src/Mangle/Compression.h` (8 classes, 0 functions)
- `src/Mangle/CHIRTypeManglingUtils.cpp` (0 classes, 20 functions)
- `src/Mangle/CHIRManglingUtils.cpp` (0 classes, 18 functions)
- `src/Mangle/ASTMangler.cpp` (1 classes, 12 functions)
- `src/Mangle/BaseMangler.cpp` (0 classes, 15 functions)
- `include/cangjie/Mangle/BaseMangler.h` (2 classes, 7 functions)
- `include/cangjie/Mangle/ASTMangler.h` (1 classes, 0 functions)
- `include/cangjie/Mangle/CHIRMangler.h` (1 classes, 0 functions)
- `include/cangjie/Mangle/CHIRTypeManglingUtils.h` (0 classes, 1 functions)
