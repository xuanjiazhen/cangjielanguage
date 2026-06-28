# Sema (语义分析) — 类关系图

```mermaid
classDiagram
    class TypeChecker {
        +TypeCheckerImpl()
        +~TypeCheckerImpl()
        +DoTypeCheck()
        +PostTypeCheck()
        +PerformDesugarAfterInstantiation()
        +ParsePackageConfigFile()
        +PerformDesugarAfterSema()
        +SynReferenceSeparately()
        -569 private methods
    }
    class TypeManager {
        +TypeManager()
        +~TypeManager()
        +GetPrimitiveTy()
        +GetPrimitiveTy()
        +GetPrimitiveTy()
        +GetNonNullTy()
        +IsCoreFutureType()
        +GetGenericsTy()
        -29 private methods
    }
    class InteropLibBridge {
        +importManager()
        +GetJobjectDecl()
        +GetJavaEntityDecl()
        +GetJavaEntityKindDecl()
        +GetJavaObjectControllerDecl()
        +GetJavaEntityKindJObject()
        +GetNewGlobalRefDecl()
        +GetDeleteGlobalRefDecl()
        -7 private methods
    }
    class ConstEvaluationChecker {
        +~ConstEvaluationChecker()
        -82 private methods
    }
    class ASTFactory {
        +UnwrapEntity()
        +WrapEntity()
        +GetOptionTy()
        +GetOptionDecl()
        +GetOptionSomeDecl()
        +GetOptionNoneDecl()
        +CreateOptionSomeRef()
        +CreateOptionNoneRef()
        -5 private methods
    }
    class PartialInstantiation {
        -71 private methods
    }
    class InteropLibBridge {
        +GetForwarderMutexDecl()
        +GetForwarderMutexTy()
        +GetMutexConstructor()
        +GetMutexLock()
        +GetMutexUnlock()
        +GetNativeObjCIdDecl()
        +GetNativeObjCIdTy()
        +GetNativeObjCSelDecl()
        -6 private methods
    }
    class SemanticUsageCollector {
        +IterateToplevelDecls()
        -56 private methods
    }
    class GenericInstantiationManager {
        +GenericInstantiationManagerImpl()
        +GenericInstantiatePackage()
        +GetInstantiatedDeclWithGenericInfo()
        +ClearCache()
        +RebuildGenericInstantiationManager()
        +recorder()
        +BuildAbstractFuncMap()
        +GetAllGenericToInsDecls()
        -48 private methods
    }
    class JavaDesugarManager {
        +GenerateInMirrors()
        +GenerateInMirror()
        +GenerateInSynthetic()
        +DesugarMirrors()
        +GenerateInJavaImpls()
        +DesugarInJavaImpls()
        +DesugarTypechecks()
        +DesugarJavaMirror()
        -39 private methods
    }
    class ObjCGenerator {
        +Generate()
        -50 private methods
    }
    class JavaSourceCodeGenerator {
        +IsDeclAppropriateForGeneration()
        -44 private methods
    }
    class StructInheritanceChecker {
        +diag()
        +~StructInheritanceChecker()
        +Check()
        +MoveStructInheritedMembers()
        -40 private methods
    }
    class MockSupportManager {
        +MockSupportManager()
        +IsDeclOpenToMock()
        +DoesClassLikeSupportMocking()
        +NeedToSearchCallsToReplaceWithAccessors()
        +GenerateSpyCallMarker()
        +GenerateAccessors()
        +ReplaceInterfaceDefaultFunc()
        +ReplaceInterfaceDefaultFuncInCall()
        -30 private methods
    }
    class LocalTypeArgumentSynthesis {
        +~LocalTypeArgumentSynthesis()
        +SynthesizeTypeArguments()
        +HasUnsolvedTyVars()
        +CountUnsolvedTyVars()
        +GetErrInfo()
        +Unify()
        +SolveConstraints()
        -33 private methods
    }
    class TypeMapper {
        +BuildFunctionalCType()
        +Cj2ObjCForObjC()
        +Cj2CType()
        +IsObjCCompatible()
        +IsObjCMirror()
        +IsObjCMirrorSubtype()
        +IsObjCImpl()
        +IsValidObjCMirror()
    }
    class TypeChecker {
        +~Synthesizer()
        -35 private methods
    }
    class Collector {
        +BuildSymbolTable()
        +AddSymbol()
        +UpdatePosLimit()
        -31 private methods
    }
    class MockUtils {
        +IsMockAccessor()
        +LoadStdDecls()
        +CJC_NULLPTR_CHECK()
        +CreateThrowExpr()
        +CreateTypeCastOrZeroValue()
        +EraseFuncTypes()
        +BuildArgumentList()
        +GetOriginalIdentifierOfAccessor()
        -23 private methods
    }
    class TestManager {
        +PreparePackageForTestIfNeeded()
        +MarkDeclsForTestIfNeeded()
        +IsDeclOpenToMock()
        +IsDeclGeneratedForTest()
        +IsMockAccessor()
        +~TestManager()
        +PrepareToMock()
        +HandleCreateMock()
        -23 private methods
    }
    class InitializationChecker {
        +checker()
        -30 private methods
    }
    class MPTypeCheckerImpl {
        +MPTypeCheckerImpl()
        +PrepareTypeCheck4CJMP()
        +PreCheck4CJMP()
        +RemoveCommonCandidatesIfHasSpecific()
        +CheckReturnAndVariableTypes()
        +ValidateMatchedAnnotationsAndModifiers()
        +CheckMatchedFunctionReturnTypes()
        +CheckMatchedVariableTypes()
        -17 private methods
    }
    class DestructedPattern {
        +FromConstPattern()
        +FromTuplePattern()
        +FromEnumPattern()
        +FromTypePattern()
        +FromPattern()
        +CJC_ABORT()
        +CJC_ASSERT()
        +CJC_NULLPTR_CHECK()
        -16 private methods
    }
    class Graph {
        +CJC_NULLPTR_CHECK()
        +AddArcs()
        +CJC_NULLPTR_CHECK()
        +TarjanSCC()
        -23 private methods
    }
    class MockManager {
        +MockManager()
        +LoadMockLibDecls()
        +WriteGeneratedClasses()
        +HandleMockAnnotatedLambdaValue()
        +WrapWithRequireMockObject()
        +IsMockCall()
        +IsMockClass()
        +GetMockKind()
        -18 private methods
    }
    class GenerateFwdClass {
        <<class>>
        +HandleImpl()
        -25 private methods
    }
    class NameGenerator {
        +NameGenerator()
        +GenerateInitCjObjectName()
        +GenerateInitCjObjectName()
        +GenerateInitCjObjectName()
        +GenerateDeleteCjObjectName()
        +GenerateLockCjObjectName()
        +GenerateUnlockCjObjectName()
        +GenerateMethodWrapperName()
    }
    class ExternalLinkageAnalyzer {
        +IterateToplevelDecls()
        +AnalyzeExternalLinkageBySrcExportedDecl()
        +AnalyzeExternalLinkageByExportedTy()
        +AnalyzeExternalLinkageBySrcExportedExpr()
        -13 private methods
    }
    class CheckUnusedImportImpl {
        +~CheckUnusedImportImpl()
        +Check()
        -15 private methods
    }
    class GlobalVarChecker {
        +DoCollect()
        +DoCheck()
        -15 private methods
    }
```

## 源文件

共 175 个文件。主要文件：

- `src/Sema/NativeFFI/ObjC/AfterTypeCheck/Interop/Handlers.h` (31 classes, 2 functions)
- `src/Sema/TypeCheckUtil.cpp` (0 classes, 67 functions)
- `src/Sema/NativeFFI/Java/AfterTypeCheck/Utils.cpp` (0 classes, 49 functions)
- `src/Sema/TypeCheckCall.cpp` (0 classes, 41 functions)
- `src/Sema/Diags.cpp` (0 classes, 40 functions)
- `src/Sema/NativeFFI/Utils.cpp` (0 classes, 40 functions)
- `include/cangjie/Sema/TypeManager.h` (13 classes, 0 functions)
- `src/Sema/LegalityOfUsage/InitializationChecker.cpp` (1 classes, 27 functions)
- `src/Sema/NativeFFI/ObjC/TypeCheck/Handlers.h` (10 classes, 0 functions)
- `src/Sema/Desugar/DesugarBeforeTypeCheck.cpp` (2 classes, 22 functions)
- `src/Sema/PatternUsefulness.cpp` (6 classes, 10 functions)
- `src/Sema/Desugar/DesugarMacro.cpp` (0 classes, 27 functions)
- `src/Sema/NativeFFI/Java/JavaCodeGenerator/JavaSourceCodeGenerator.cpp` (0 classes, 27 functions)
- `src/Sema/LegalityOfUsage/GlobalVarChecker.cpp` (5 classes, 9 functions)
- `src/Sema/TypeCheckerImpl.h` (8 classes, 0 functions)
- `src/Sema/MultiTypeSubstUtils.cpp` (0 classes, 23 functions)
- `src/Sema/CheckFunctionLinkage.cpp` (1 classes, 19 functions)
- `src/Sema/TypeChecker.cpp` (0 classes, 22 functions)
- `src/Sema/CJMP/CheckCJMP.cpp` (0 classes, 21 functions)
- `src/Sema/Desugar/DesugarInTypeCheck.cpp` (0 classes, 18 functions)
