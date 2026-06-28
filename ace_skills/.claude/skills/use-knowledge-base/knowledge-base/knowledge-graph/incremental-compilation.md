# IncrementalCompilation (增量编译) — 类关系图

```mermaid
classDiagram
    class PollutionAnalyzer {
        +Get()
        -48 private methods
    }
    class ASTCacheCalculatorImpl {
        +WalkDecl()
        -22 private methods
    }
    class HashedASTWriter {
        +HashedASTWriter()
        +~HashedASTWriter()
        +SetImportSpecs()
        +SetLambdaCounter()
        +SetEnvClassCounter()
        +SetStringLiteralCounter()
        +SetCompileArgs()
        +SetCHIROptInfo()
    }
    class ASTDiffImpl {
        +ASTDiffImpl()
        +CompareCommonDecls()
        +CompareCommonDecls()
        -8 private methods
    }
    class HashedASTLoader {
        +~HashedASTLoader()
        +DeserializeData()
        -5 private methods
    }
    class ImportPackageWalker {
        -7 private methods
    }
    class PollutionMapGen {
        -7 private methods
    }
    class OrderDiffCompare {
        -5 private methods
    }
    class ASTCacheCalculator {
        <<class>>
        +ASTCacheCalculator()
        +~ASTCacheCalculator()
        +Walk()
    }
    class ModifiedDecls {
        -3 private methods
    }
    class TypeMap {
        -3 private methods
    }
    class CachedMangleMap {
        <<struct>>
        -1 private methods
    }
    class IncrementalCompilationLogger {
        <<class>>
        -1 private methods
    }
    class IncreResult {
        -1 private methods
    }
    class GlobalVarIndex {
        <<struct>>
    }
    class DeclCacheBase {
        <<struct>>
    }
    class MemberDeclCache {
    }
    DeclCacheBase <|-- MemberDeclCache
    class TopLevelDeclCache {
    }
    DeclCacheBase <|-- TopLevelDeclCache
    class CompilationCache {
        <<struct>>
    }
```

## 源文件

共 17 个文件。主要文件：

- `include/cangjie/IncrementalCompilation/CompilationCache.h` (10 classes, 0 functions)
- `src/IncrementalCompilation/PollutionAnalyzer.h` (10 classes, 0 functions)
- `src/IncrementalCompilation/IncrementalScopeAnalysis.cpp` (2 classes, 14 functions)
- `src/IncrementalCompilation/ASTDiff.h` (5 classes, 0 functions)
- `src/IncrementalCompilation/CachedDataSerialization.cpp` (0 classes, 11 functions) — This file implements the serialization of cached data for incremental compilation. /
- `include/cangjie/IncrementalCompilation/Utils.h` (0 classes, 9 functions)
- `src/IncrementalCompilation/DependencySerialization.cpp` (0 classes, 8 functions) — This file implements the methods of serialize semantic dependency informations. /
- `src/IncrementalCompilation/ASTDiff.cpp` (2 classes, 1 functions)
- `include/cangjie/IncrementalCompilation/IncrementalScopeAnalysis.h` (2 classes, 0 functions)
- `src/IncrementalCompilation/CompilationCacheSerialization.h` (2 classes, 0 functions)
- `src/IncrementalCompilation/PollutionAnalyzer.cpp` (0 classes, 6 functions)
- `src/IncrementalCompilation/Utils.cpp` (0 classes, 5 functions)
- `include/cangjie/IncrementalCompilation/ASTCacheCalculator.h` (1 classes, 0 functions)
- `include/cangjie/IncrementalCompilation/CachedMangleMap.h` (1 classes, 0 functions)
- `include/cangjie/IncrementalCompilation/IncrementalCompilationLogger.h` (1 classes, 0 functions)
- `src/IncrementalCompilation/ASTCacheCalculator.cpp` (1 classes, 0 functions)
- `src/IncrementalCompilation/PollutionMapGen.h` (1 classes, 0 functions)
