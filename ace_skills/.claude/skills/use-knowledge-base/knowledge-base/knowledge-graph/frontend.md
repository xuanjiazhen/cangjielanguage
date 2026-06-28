# Frontend (前端协调) — 类关系图

```mermaid
classDiagram
    class CompilerInstance {
        <<class>>
        +CompilerInstance()
        +InitCompilerInstance()
        +Compile()
        +PerformPluginLoad()
        +PerformParse()
        +PerformConditionCompile()
        +PerformImportPackage()
        +PerformMacroExpand()
        -12 private methods
    }
    class CHIRData {
        +InitData()
        +GetCHIRContext()
        +AppendNewPackage()
        +GetAllCHIRPackages()
        +GetCurrentCHIRPackage()
        +SetImplicitFuncs()
        +GetImplicitFuncs()
        +SetConstVarInitFuncs()
    }
    class CompileStrategy {
        <<class>>
        +Parse()
        +ConditionCompile()
        +DesugarAfterSema()
        +ImportPackages()
        +MacroExpand()
        +Sema()
        +OverflowStrategy()
        -4 private methods
    }
    class FullCompileStrategyImpl {
        +FullCompileStrategyImpl()
        +InitializePackageInfoFromFirstFile()
        +CheckPackageConsistency()
        +taskQueue()
        +CJC_ASSERT_WITH_MSG()
        +CheckPackageConsistency()
        +DeleteFileInPackage()
        +DeleteFileInPackage()
    }
    class SrcCodeCacheInfo {
        -7 private methods
    }
    class FullCompileStrategy {
        <<class>>
        +FullCompileStrategy()
        +~FullCompileStrategy()
        +Parse()
        +Sema()
    }
    CompileStrategy <|-- FullCompileStrategy
    class MetaTransformPlugin {
        +Get()
        +RegisterCallbackTo()
        -2 private methods
    }
    class CompilerInvocation {
        <<class>>
        +~CompilerInvocation()
        +ParseArgs()
        +GetRuntimeLibPath()
    }
    class FrontendObserver {
        <<class>>
        +FrontendObserver()
        +ParsedAST()
    }
    class FrontendOptions {
        +FrontendOptions()
        -1 private methods
    }
    class MultiFrontendObserver {
        <<class>>
        +Add()
    }
    FrontendObserver <|-- MultiFrontendObserver
    class CHIRInfo {
        <<struct>>
    }
```

## 源文件

共 9 个文件。主要文件：

- `src/Frontend/CompilerInstance.cpp` (2 classes, 8 functions)
- `include/cangjie/Frontend/CompilerInstance.h` (4 classes, 0 functions)
- `src/Frontend/PrintSymbolTable.cpp` (0 classes, 11 functions)
- `src/Frontend/MergeAnnoFromCjd.cpp` (0 classes, 9 functions)
- `include/cangjie/Frontend/CompileStrategy.h` (2 classes, 0 functions)
- `include/cangjie/Frontend/FrontendObserver.h` (2 classes, 0 functions)
- `src/Frontend/CompileStrategy.cpp` (1 classes, 1 functions)
- `include/cangjie/Frontend/CompilerInvocation.h` (1 classes, 0 functions)
- `include/cangjie/Frontend/FrontendOptions.h` (1 classes, 0 functions)
