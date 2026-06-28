# CodeGen (代码生成) — 类关系图

```mermaid
classDiagram
    class IRBuilder2 {
        +IRBuilder2()
        +setFastMathFlags()
        +GetCGContext()
        +GetLLVMContext()
        +CreateEntryAlloca()
        +CreateLoad()
        +CreateLoad()
        +CreateStore()
        -10 private methods
    }
    class CGType {
        +CGType()
        +CJC_NULLPTR_CHECK()
        +GetOrCreateTypeInfo()
        +GetOrCreateTypeTemplate()
        +GetOrCreateGenericCustomTypeInfo()
        +GenTypeArgsOfGenericCustomTypeInfo()
        +GetLLVMType()
        +GetLLVMType()
        -17 private methods
    }
    class DIBuilder {
        +DIBuilder()
        +Finalize()
        +CreateGlobalVar()
        +CreateAnonymousTypeForGenericType()
        +SetSubprogram()
        +FinalizeSubProgram()
        +EmitDeclare()
        +CreateDILoc()
        -49 private methods
    }
    class CGModule {
        +CGModule()
        +~CGModule()
        +CJC_ASSERT()
        +CJC_ASSERT()
        +CJC_ASSERT()
        +InitIncrementalGen()
        +GenIncremental()
        +GenCodeGenAddedMetadata()
        -4 private methods
    }
    class CGEnumType {
        +CJC_ASSERT_WITH_MSG()
        +CJC_ASSERT_WITH_MSG()
        +IsOptionLikeNonRef()
        +GetEnumTypeName()
        +GenFieldsFnsOfTypeTemplateForOptionLikeT()
        -17 private methods
    }
    CGCustomType <|-- CGEnumType
    class CGCustomType {
        +GenOffsetsArray()
        -19 private methods
    }
    CGType <|-- CGCustomType
    class IncrementalGen {
        +IncrementalGen()
        +~IncrementalGen()
        +Init()
        +LinkModules()
        +GetIncrLLVMUsedNames()
        +GetIncrCachedStaticGINames()
        -13 private methods
    }
    class CGContext {
        +CGContext()
        +~CGContext()
        +Clear()
        +GetCjStringType()
        +PushUnwindBlockStack()
        +TopUnwindBlockStack()
        +PopUnwindBlockStack()
        +AddGeneratedStructType()
    }
    class LinuxAmd64CJNativeCGCFFI {
        +GetCFuncType()
        +AddFunctionAttr()
        +ProcessRetValue()
        +ProcessParam()
        -13 private methods
    }
    class OverflowHandler {
        +GenerateExpectValueAsFalse()
        +GenerateCheckOverflowFlag()
        +GenerateOverflowElseBody()
        +GenerateOverflowThenBody()
        +GenerateOverflowOption()
        +GenerateOverflowOpKindOption()
        +GenerateOverflowDivOrMod()
        +GenerateOverflowPowCalc()
        -3 private methods
    }
    class EnumCtorTIOrTTGenerator {
        +EnumCtorTIOrTTGenerator()
        +Emit()
        -13 private methods
    }
    class CGArrayType {
        +CJC_ASSERT()
        +GenerateArrayLayoutType()
        +IsRefArray()
        +GenerateRefArrayLayoutType()
        +GetTypeNameByArrayType()
        +GetTypeNameByArrayElementType()
        -8 private methods
    }
    CGType <|-- CGArrayType
    class CGPkgContext {
        +~CGPkgContext()
        +Clear()
        +GetCHIRPackage()
        +GetCurrentPkgName()
        +GetImplicitUsedFunc()
        +AddCGModule()
        +GetCGModules()
        +ReleaseLLVMModules()
    }
    class CGExtensionDef {
        +CGExtensionDef()
        +Emit()
        +GetEmptyExtensionDefContent()
        -10 private methods
    }
    class CHIRSplitter {
        +CHIRSplitter()
        +SplitCHIRPackage()
        -11 private methods
    }
    class CGClassType {
        -12 private methods
    }
    CGCustomType <|-- CGClassType
    class CGFunctionType {
        +GetLLVMFunctionType()
        +CJC_ASSERT()
        +CJC_ASSERT()
        +CalculateSizeAndAlign()
        +CJC_ASSERT()
        -6 private methods
    }
    CGType <|-- CGFunctionType
    class CGTupleType {
        -11 private methods
    }
    CGType <|-- CGTupleType
    class CGVArrayType {
        -11 private methods
    }
    CGType <|-- CGVArrayType
    class CHIRApplyWrapper {
        +Errorln()
        +CJC_ASSERT_WITH_MSG()
        +Errorln()
        +CJC_ASSERT_WITH_MSG()
        +~CHIRApplyWrapper()
        +GetCallee()
        +Errorln()
        +CJC_ASSERT()
    }
    CHIRCallExpr <|-- CHIRApplyWrapper
    class CGFunction {
        +GetRawValue()
        +GetArgByIndexFromCHIR()
        +Opt()
        +DumpIR()
        +RemoveUnreachableBlocks()
        +EraseReplaceableAlloca()
        +AddZeroInitForStructWithRefField()
        +LICM4GetMethodOuterTI()
    }
    class LinuxAarch64CJNativeCGCFFI {
        +GetCFuncType()
        +AddFunctionAttr()
        +ProcessParam()
        +ProcessRetValue()
        -4 private methods
    }
    class CGCPointerType {
        -7 private methods
    }
    CGType <|-- CGCPointerType
    class CGGenericType {
        +GetOrCreateTypeInfo()
        -6 private methods
    }
    CGType <|-- CGGenericType
    class CHIRCallExpr {
        +GetThisType()
        +GetInstantiatedTypeArgs()
        +IsCalleeMethod()
        +IsCalleeStructInstanceMethod()
        +IsCalleeStatic()
        +GetOuterType()
        +GetThisParam()
    }
    class WindowsAmd64CJNativeCGCFFI {
        +GetCFuncType()
        +ProcessParam()
        +ProcessRetValue()
        +AddFunctionAttr()
        -3 private methods
    }
    class ClassMetadataInfo {
        +GenerateAllClassesMetadata()
        -6 private methods
    }
    class CGBoxType {
        -6 private methods
    }
    CGType <|-- CGBoxType
    class CGStructType {
        -6 private methods
    }
    CGCustomType <|-- CGStructType
    class CHIRInvokeWrapper {
        +~CHIRInvokeWrapper()
        +CJC_ASSERT()
        +Errorln()
        +CJC_ASSERT()
        +CJC_ASSERT()
        +GetObject()
    }
```

## 源文件

共 81 个文件。主要文件：

- `src/CodeGen/Utils/CGUtils.h` (1 classes, 48 functions)
- `src/CodeGen/Base/IntrinsicsDispatcher.cpp` (1 classes, 38 functions)
- `src/CodeGen/Base/CHIRExprWrapper.h` (13 classes, 0 functions)
- `src/CodeGen/Utils/CGUtils.cpp` (0 classes, 34 functions)
- `src/CodeGen/CJNative/CJNativeMetadata.h` (9 classes, 0 functions)
- `src/CodeGen/Base/ExprDispatcher/OtherExprDispatcher.cpp` (0 classes, 24 functions)
- `src/CodeGen/CJNative/CJNativeCGCFFI.h` (7 classes, 0 functions)
- `src/CodeGen/EmitPackageIR.cpp` (1 classes, 18 functions)
- `src/CodeGen/Base/TypeCastImpl.cpp` (0 classes, 20 functions)
- `src/CodeGen/IRAttribute.h` (0 classes, 20 functions)
- `src/CodeGen/CJNative/EmitPackageIR.cpp` (0 classes, 16 functions)
- `src/CodeGen/Base/CGTypes/CGType.h` (5 classes, 0 functions)
- `src/CodeGen/Base/IntrinsicsDispatcher.h` (0 classes, 15 functions)
- `src/CodeGen/CJNative/CHIRSplitter.h` (5 classes, 0 functions)
- `src/CodeGen/CJNative/CJNativeIRBuilder.cpp` (1 classes, 12 functions)
- `src/CodeGen/EmitFunctionIR.cpp` (1 classes, 11 functions)
- `src/CodeGen/Base/ArithmeticOpImpl.cpp` (0 classes, 13 functions)
- `src/CodeGen/CGContext.h` (4 classes, 0 functions)
- `src/CodeGen/Base/ApplyImpl.cpp` (0 classes, 10 functions)
- `src/CodeGen/CGFunction.cpp` (1 classes, 6 functions)
