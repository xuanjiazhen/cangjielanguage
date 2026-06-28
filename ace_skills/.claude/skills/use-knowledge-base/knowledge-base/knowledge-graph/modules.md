# Modules (模块系统) — 类关系图

```mermaid
classDiagram
    class ASTLoader {
        +InitializeTypeLoader()
        +LoadPackageDependencies()
        +LoadPackageDecls()
        +PreloadCommonPartOfPackage()
        +LoadImportSpecs()
        +ReadFileNames()
        +LoadPackageDepInfo()
        +LoadRefs()
        -96 private methods
    }
    class ASTWriter {
        +SetSerializingCommon()
        +PreSaveFullExportDecls()
        +NeedToExportDecl()
        +ExportAST()
        +AST2FB()
        +SaveType()
        -89 private methods
    }
    class ImportManager {
        <<class>>
        +CJC_NULLPTR_CHECK()
        +CJC_NULLPTR_CHECK()
        +~ImportManager()
        +ExportASTSignature()
        +ExportDeclsWithContent()
        +GetAllImportedPackages()
        +GetCurImportedPackages()
        +GetPackageMembersByName()
        -17 private methods
    }
    class CjoManager {
        +CjoManager()
        +~CjoManager()
        +AddSourcePackage()
        +AddImportedPackageFromASTNode()
        +LoadPackageHeader()
        +LoadAllDeclsAndRefs()
        +NeedCollectDependency()
        +LoadPackageDeclsOnDemand()
    }
    class ASTLoader {
        +~ASTLoader()
        +LoadPackageDependencies()
        +LoadPackageDecls()
        +LoadPackageDepInfo()
        +LoadRefs()
        +GetImportedPackageName()
        +SetImportSourceCode()
        +GetDependentPackageNames()
    }
    class CjoManagerImpl {
        +CjoManagerImpl()
        +GetPackageInfo()
        +GetExportIdDeclMap()
        +IsReExportBy()
        +ClearForReBuildIndex()
        +GetCommonPartCjos()
        +SubstituteImportedTypeAliasTy()
        +ReplaceTypeAliasInNode()
    }
    class ASTWriter {
        +~ASTWriter()
        +SetSerializingCommon()
        +ExportAST()
        +PreSaveFullExportDecls()
        +AST2FB()
        +SaveType()
        +SetIsChirNow()
    }
    class DependencyGraph {
        +GetDirectDependencyPackageDecls()
        +AddDependenciesForPackage()
        +Clear()
        -2 private methods
    }
    class PackageManager {
        <<class>>
        +ResolveDependence()
        -3 private methods
    }
    class ParsedPackageContext {
        <<struct>>
    }
    class PackageInfo {
        <<struct>>
    }
```

## 源文件

共 20 个文件。主要文件：

- `src/Modules/ASTSerialization/ASTWriter.cpp` (0 classes, 24 functions) — This file implements the AST Writer related classes. /
- `src/Modules/ImportManager.cpp` (1 classes, 21 functions)
- `include/cangjie/Modules/ImportManager.h` (4 classes, 0 functions)
- `src/Modules/ASTSerialization/ReferenceLoader.cpp` (0 classes, 10 functions) — This file implements the AST Loader related classes. /
- `include/cangjie/Modules/PackageManager.h` (3 classes, 0 functions)
- `src/Modules/ASTSerialization/ASTLoader.cpp` (0 classes, 9 functions) — This file implements the AST Loader related classes. /
- `src/Modules/ASTSerialization/ASTWriterImpl.h` (3 classes, 0 functions)
- `src/Modules/CjoManagerImpl.h` (3 classes, 0 functions)
- `src/Modules/ModulesDiag.cpp` (0 classes, 8 functions)
- `include/cangjie/Modules/ASTSerialization.h` (2 classes, 0 functions)
- `include/cangjie/Modules/CjoManager.h` (2 classes, 0 functions)
- `include/cangjie/Modules/ModulesUtils.h` (0 classes, 6 functions)
- `src/Modules/ASTSerialization/ASTLoaderImpl.h` (2 classes, 0 functions)
- `src/Modules/ASTSerialization/ASTLoaderCJMP.cpp` (0 classes, 4 functions) — This file implements CJMP (Common JavaScript/Multi-platform) related loading functions. /
- `include/cangjie/Modules/ASTSerializationTypeDef.h` (1 classes, 0 functions)
- `src/Modules/ASTSerialization/ASTSerializeUtils.h` (0 classes, 3 functions)
- `src/Modules/ASTSerialization/IncrementalLoader.cpp` (0 classes, 3 functions) — This file implements the AST Loader related classes. /
- `src/Modules/CjoManager.cpp` (0 classes, 2 functions)
- `src/Modules/ASTSerialization/ExprLoader.cpp` (0 classes, 1 functions) — This file implements the AST Loader related classes. /
- `src/Modules/ModulesUtils.cpp` (0 classes, 1 functions)
