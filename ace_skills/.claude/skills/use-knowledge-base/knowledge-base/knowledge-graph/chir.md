# CHIR (高级IR) — 类关系图

```mermaid
classDiagram
    class SInt {
        <<struct>>
        -139 private methods
    }
    class CHIRChecker {
        +CHIRChecker()
        +CheckPackage()
        -132 private methods
    }
    class ConstAnalysis {
        +ConstAnalysis()
        -77 private methods
    }
    class Bchir {
        +Clone()
        +Push()
        +Push()
        +Push8bytes()
        +Set()
        +SetOp()
        +CJC_ASSERT()
        +CJC_ASSERT()
        -50 private methods
    }
    class AST2CHIR {
        +CJC_NULLPTR_CHECK()
        +CJC_NULLPTR_CHECK()
        +CJC_NULLPTR_CHECK()
        +CJC_NULLPTR_CHECK()
        +AST2CHIR()
        +ToCHIRPackage()
        -62 private methods
    }
    class ClosureConversion {
        <<class>>
        +Convert()
        +GetCCOutFuncsRawMangle()
        +GetUselessClassDef()
        +GetUselessLambda()
        -64 private methods
    }
    class ConstantRange {
        <<class>>
        +ConstantRange()
        +ConstantRange()
        +ConstantRange()
        +From()
        +Empty()
        +Full()
        +NonEmpty()
        +Lower()
        -9 private methods
    }
    class BCHIRInterpreter {
        +Run()
        +GetBchir()
        +ToArena()
        +PeekValueOfGlobal()
        +SetGlobalVars()
        +GetLastResult()
        +DebugGetPosition()
        +DebugGetMangledName()
        -55 private methods
    }
    class ValueAnalysis {
        +ValueAnalysis()
        +SetObjChildrenStateToTop()
        +HandleFuncParam()
        +CJC_ASSERT()
        +HandleFuncParam()
        +PreHandleMemoryExpr()
        +PreHandleOthersExpr()
        +InternalError()
        -49 private methods
    }
    class CustomTypeDef {
        +GetCustomKind()
        +GetIdentifier()
        +GetIdentifierWithoutPrefix()
        +GetSrcCodeIdentifier()
        +GetPackageName()
        +GetType()
        +SetType()
        +GetGenericTypeParams()
        -9 private methods
    }
    class Package {
        +Dump()
        +ToString()
        +GetName()
        +GetPackageAccessLevel()
        +SetPackageAccessLevel()
        +AddGlobalVar()
        +TryGetGlobalVar()
        +GetGlobalVars()
        -2 private methods
    }
    class ToCHIR {
        +~ToCHIR()
        +Run()
        +ComputeAnnotations()
        +GetVarInitDepMap()
        +builderTaskQueue()
        -47 private methods
    }
    class Expression {
        <<class>>
        +GetExprKind()
        +GetExprKindName()
        +GetExprMajorKind()
        +IsApply()
        +IsApplyWithException()
        +IsBinaryExpr()
        +IsConstant()
        +IsConstantNull()
        -5 private methods
    }
    class CHIR2BCHIR {
        +chir2bchir()
        -48 private methods
    }
    class FuncBase {
        +IsConstructor()
        +IsFinalizer()
        +IsGVInit()
        +IsLambda()
        +IsPrimalConstructor()
        +IsInstanceVarInit()
        +IsStaticInit()
        +GetFuncKind()
    }
    class Value {
        +IsBlock()
        +IsBlockGroup()
        +IsFunc()
        +IsFuncWithBody()
        +IsGlobal()
        +IsGlobalVar()
        +IsGlobalVarInCurPackage()
        +IsImportedFunc()
        -6 private methods
    }
    class Translator {
        +GetEnumCtorId()
        +GetEnumPatternID()
        +TranslateType()
        +GetValueDebugLocationInfo()
        +TranslateLocation()
        +TranslateFileLocation()
        +TranslateLocation()
        +constexpr()
    }
    class State {
        +InitToTopOrTopRef()
        +InitToTopOrTopRef()
        +CheckAbstractValueWithTopBottom()
        +PropagateWithoutChildren()
        +CJC_ASSERT()
        +PropagateWithoutChildren()
        +CJC_ASSERT()
        +CJC_ASSERT()
        -18 private methods
    }
    class Block {
        +ToString()
        +GetSuccessors()
        +GetPredecessors()
        +GetExceptions()
        +SetExceptions()
        +IsLandingPadBlock()
        +IsEntry()
        +AppendExpressions()
        -13 private methods
    }
    Value <|-- Block
    class DeadCodeElimination {
        <<class>>
        +DeadCodeElimination()
        +UselessFuncElimination()
        +UselessExprElimination()
        +NothingTypeExprElimination()
        +UnreachableBlockElimination()
        +UnreachableBlockElimination()
        +ClearUnreachableMarkBlock()
        +ReportUnusedCode()
        -24 private methods
    }
    class SIntDomain {
        <<class>>
        +SIntDomain()
        +SIntDomain()
        +SIntDomain()
        +~SIntDomain()
        +SIntDomain()
        +SIntDomain()
        +IsTop()
        +IsNonTrivial()
        -7 private methods
    }
    class SanitizerCoverage {
        <<class>>
        +SanitizerCoverage()
        +RunOnPackage()
        -29 private methods
    }
    class Type {
        <<class>>
        +ToString()
        +ToSrcCodeString()
        +Dump()
        +SatisfyCType()
        +IsAutoEnv()
        +IsAutoEnvBase()
        +IsAutoEnvInstBase()
        +IsAutoEnvGenericBase()
        -1 private methods
    }
    class GlobalVarInitializer {
        +Run()
        -27 private methods
    }
    class CHIRBuilder {
        +CHIRBuilder()
        +~CHIRBuilder()
        +CreateBlockGroup()
        +CreateBlock()
        +SplitBlock()
        +CreateParameter()
        +CreateParameter()
        +StoreAllocatedPtrInFuncOrLambda()
        -2 private methods
    }
    class Func {
        <<class>>
        +ToString()
        +GenerateBlockId()
        +GenerateBlockGroupId()
        +GenerateLocalId()
        +InheritIDFromFunc()
        +GetPropLocation()
        +SetPropLocation()
        +GetBody()
        -7 private methods
    }
    FuncBase <|-- Func
    class Lambda {
        <<class>>
        +IsCompileTimeValue()
        +SetCompileTimeValue()
        +IsLocalFunc()
        +GetFuncType()
        +GetIdentifier()
        +GetIdentifierWithoutPrefix()
        +GetSrcCodeIdentifier()
        +SetParamDftValHostFunc()
        -2 private methods
    }
    Expression <|-- Lambda
    class IValUtils {
        -25 private methods
    }
    class CHIRDeserializer {
        +ConfigBase()
        +ConfigValue()
        +ConfigCustomTypeDef()
        +ConfigExpression()
        +Create()
        +Create()
        +Deserialize()
        +GetValue()
        -2 private methods
    }
    class BlockGroup {
        <<class>>
        +GetExpressionsNum()
        +ToString()
        +AddBlock()
        +AddBlocks()
        +GetBlockByIdx()
        +GetBlocks()
        +GetEntryBlock()
        +SetEntryBlock()
        -8 private methods
    }
    Value <|-- BlockGroup
```

## 源文件

共 199 个文件。主要文件：

- `include/cangjie/CHIR/IR/Expression/Expression.h` (51 classes, 6 functions)
- `src/CHIR/Utils/Utils.cpp` (1 classes, 98 functions)
- `include/cangjie/CHIR/Interpreter/InterpreterValue.h` (26 classes, 0 functions)
- `include/cangjie/CHIR/IR/Type/Type.h` (24 classes, 3 functions)
- `include/cangjie/CHIR/IR/Expression/Terminator.h` (18 classes, 0 functions)
- `include/cangjie/CHIR/IR/Annotation.h` (16 classes, 0 functions)
- `include/cangjie/CHIR/IR/Value/Value.h` (15 classes, 0 functions)
- `src/CHIR/Transformation/ClosureConversion.cpp` (0 classes, 45 functions)
- `src/CHIR/Analysis/SIntDomain.cpp` (1 classes, 34 functions)
- `include/cangjie/CHIR/IR/Expression/ExpressionWrapper.h` (12 classes, 0 functions)
- `include/cangjie/CHIR/Utils/CHIRCasting.h` (0 classes, 36 functions)
- `include/cangjie/CHIR/AST2CHIR/TranslateASTNode/Translator.h` (8 classes, 10 functions)
- `src/CHIR/Checker/CHIRChecker.cpp` (0 classes, 29 functions)
- `include/cangjie/CHIR/IR/Type/PrivateTypeConverter.h` (7 classes, 7 functions)
- `src/CHIR/AST2CHIR/AST2CHIRChecker.cpp` (0 classes, 28 functions)
- `src/CHIR/AST2CHIR/Utils.cpp` (0 classes, 25 functions)
- `src/CHIR/IR/Expression/Expression.cpp` (0 classes, 25 functions)
- `include/cangjie/CHIR/Analysis/ConstAnalysis.h` (8 classes, 0 functions)
- `include/cangjie/CHIR/IR/Value/LiteralValue.h` (8 classes, 0 functions)
- `src/CHIR/Checker/ComputeAnnotations.cpp` (4 classes, 10 functions)
