# FrontendTool — 类关系图

```mermaid
classDiagram
    class DefaultCompilerInstance {
        +DefaultCompilerInstance()
        +~DefaultCompilerInstance()
        +PerformParse()
        +PerformImportPackage()
        +PerformConditionCompile()
        +PerformMacroExpand()
        +PerformSema()
        +PerformOverflowStrategy()
        -3 private methods
    }
    class IncrementalCompilerInstance {
        +~IncrementalCompilerInstance()
        +InitCompilerInstance()
        +PerformIncrementalScopeAnalysis()
        +PerformSema()
        +PerformOverflowStrategy()
        +PerformDesugarAfterSema()
        +PerformGenericInstantiation()
        +PerformMangling()
        -4 private methods
    }
    DefaultCompilerInstance <|-- IncrementalCompilerInstance
    class DefaultCIImpl {
        +DefaultCIImpl()
        +~DefaultCIImpl()
        +PerformCodeGen()
        +PerformCjoSaving()
        +PerformResultsSaving()
        +DumpDepPackage()
        +SaveCjo()
        +SaveCjo()
        -3 private methods
    }
    class CjdCompilerInstance {
        <<class>>
        +~CjdCompilerInstance()
        +recorder()
    }
    DefaultCompilerInstance <|-- CjdCompilerInstance
```

## 源文件

共 6 个文件。主要文件：

- `src/FrontendTool/IncrementalCompilerInstance.cpp` (0 classes, 9 functions)
- `src/FrontendTool/FrontendTool.cpp` (0 classes, 5 functions)
- `include/cangjie/FrontendTool/CjdCompilerInstance.h` (1 classes, 0 functions)
- `include/cangjie/FrontendTool/DefaultCompilerInstance.h` (1 classes, 0 functions)
- `include/cangjie/FrontendTool/IncrementalCompilerInstance.h` (1 classes, 0 functions)
- `src/FrontendTool/DefaultCompilerInstance.cpp` (1 classes, 0 functions)
