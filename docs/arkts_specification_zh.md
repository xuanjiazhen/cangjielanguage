# ArkTS 语言规范

本文档是 ArkTS 语言规范的完整中文翻译版本。

---

# 1 介绍

# 1 Introduction
### 1.1 OverallDescription . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 1.2 LexicalandSyntacticNotation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 1.3 TermsandDefinitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 2 词法元素

# 2 LexicalElements
### 2.1 UseofUnicodeCharacters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.2 LexicalInputElements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.3 WhiteSpaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.4 LineSeparators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.5 Tokens . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.6 Identifiers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.7 Keywords . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.8 OperatorsandPunctuators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.9 Literals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.1 NumericLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.2 IntegerLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.3 Floating-PointLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.4 BigintLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.5 BooleanLiterals. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.6 StringLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.7 MultilineStringLiteral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.8 NullLiteral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 2.9.9 UndefinedLiteral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.10 Comments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 2.11 Semicolons . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 3 类型

# 3 Types
### 3.1 PredefinedTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.2 User-DefinedTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.3 UsingTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.4 NamedTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.5 TypeReferences . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.6 ValueTypes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.6.1 NumericTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.6.2 IntegerTypesandOperations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.6.3 Floating-PointTypesandOperations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.6.4 Typeboolean. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.7 ReferenceTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.8 TypeAny . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

i
### 3.9 TypeObject . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.10 Typenever . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.11 Typevoid . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.12 Typeundefined . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.13 Typenull . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.14 Typestring . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.15 Typebigint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.16 LiteralTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.16.1 StringLiteralTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.17 ArrayTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.17.1 ResizableArrayTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.17.2 ReadonlyArrayTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.18 TupleTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.18.1 ReadonlyTupleTypes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.19 FunctionTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.19.1 TypeFunction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.20 UnionTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.20.1 UnionTypesNormalization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.20.2 AccesstoCommonUnionMembers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 3.20.3 KeyofTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.21 NullishTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 3.22 DefaultValuesforTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 4 名称、声明和作用域

# 4 Names,DeclarationsandScopes
### 4.1 Names . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 4.2 Declarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 4.3 Scopes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 4.4 Accessible . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 4.5 TypeDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.5.1 TypeAliasDeclaration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 4.6 VariableandConstantDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.6.1 VariableDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.6.2 ConstantDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.6.3 AssignabilitywithInitializer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.6.4 TypeInferencefromInitializer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 4.7 FunctionDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.1 Signatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.2 ParameterList . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.3 ReadonlyParameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.4 OptionalParameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.5 RestParameter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.6 ShadowingbyParameter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.7 ReturnType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 4.7.8 ReturnTypeInference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 5 泛型

# 5 Generics
### 5.1 TypeParameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.1.1 TypeParameterConstraint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.1.2 TypeParameterDefault . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.1.3 TypeParameterVariance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 5.2 GenericInstantiations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.2.1 TypeArguments. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.2.2 ExplicitGenericInstantiations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.2.3 ImplicitGenericInstantiations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

ii
### 5.3 UtilityTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.1 AwaitedUtilityType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.2 NonNullableUtilityType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.3 PartialUtilityType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.4 RequiredUtilityType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.5 ReadonlyUtilityType. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.6 RecordUtilityType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 5.3.7 UtilityTypePrivateFields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 6 上下文和转换

# 6 ContextsandConversions
### 6.1 Assignment-likeContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 6.2 StringOperatorContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 6.3 NumericOperatorContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 6.3.1 NumericConversionsforRelationalandEqualityOperands . . . . . . . . . . . . . . . . . .

### 6.4 ImplicitConversions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 6.4.1 WideningNumericConversions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 6.4.2 EnumerationtoConstantsTypeConversions . . . . . . . . . . . . . . . . . . . . . . . . . .

### 6.5 NumericCastingConversions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 7 表达式

# 7 Expressions
### 7.1 EvaluationofExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.1.1 TypeofExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.1.2 NormalandAbruptCompletionofExpressionEvaluation. . . . . . . . . . . . . . . . . . .

#### 7.1.3 OrderofExpressionEvaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.1.4 OperatorPrecedence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.1.5 EvaluationofArguments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.1.6 EvaluationofOtherExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.2 Literal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.3 NamedReference. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.3.1 FunctionReference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.3.2 MethodReference. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.4 ArrayLiteral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.4.1 ArrayLiteralTypeInferencefromContext . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.4.2 ArrayTypeInferencefromTypesofElements . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.5 ObjectLiteral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.5.1 ObjectLiteralofClassType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.5.2 ObjectLiteralofInterfaceType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.5.3 ObjectLiteralof RecordType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.5.4 ObjectLiteralEvaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.6 SpreadExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.7 ParenthesizedExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.8 thisExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.9 FieldAccessExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.9.1 AccessingCurrentObjectFields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.9.2 AccessingSuperClassProperties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.10 MethodCallExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.10.1 Step1: SelectionofTypetoUse . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.10.2 Step2: SelectionofMethod . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.10.3 Step3: CheckingMethodModifiers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.10.4 TypeofMethodCallExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.11 FunctionCallExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.12 IndexingExpressions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.12.1 ArrayIndexingExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.12.2 StringIndexingExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

iii
#### 7.12.3 RecordIndexingExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.13 ChainingOperator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.14 NewExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.15 InstanceOfExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.16 CastExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.16.1 TypeInferenceinCastExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.16.2 RuntimeCheckinginCastExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.17 TypeOfExpression. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.18 Ensure-Not-NullishExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.19 Nullish-CoalescingExpression. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.20 UnaryExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.1 PostfixIncrement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.2 PostfixDecrement. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.3 PrefixIncrement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.4 PrefixDecrement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.5 UnaryPlus . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.6 UnaryMinus . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.7 BitwiseComplement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.20.8 LogicalComplement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.21 MultiplicativeExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.21.1 Multiplication . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.21.2 Division . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.21.3 Remainder. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.21.4 Exponentiation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.22 AdditiveExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.22.1 StringConcatenation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.22.2 AdditiveOperatorsforNumericTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.23 ShiftExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.24 RelationalExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.24.1 NumericRelationalOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.24.2 StringRelationalOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.24.3 BooleanRelationalOperators. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.24.4 EnumerationRelationalOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.25 EqualityExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.25.1 NumericEqualityOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.25.2 FunctionTypeEqualityOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.25.3 ExtendedEqualitywithnullorundefined. . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.26 BitwiseandLogicalExpressions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.26.1 IntegerBitwiseOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.26.2 BooleanLogicalOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.27 Conditional-AndExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.28 Conditional-OrExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.29 Assignment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.29.1 SimpleAssignmentOperator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.29.2 CompoundAssignmentOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.29.3 Left-Hand-SideExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.30 TernaryConditionalExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.31 StringInterpolationExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.32 LambdaExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.32.1 LambdaSignature. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.32.2 LambdaBody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.32.3 LambdaExpressionType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 7.32.4 RuntimeEvaluationofLambdaExpressions . . . . . . . . . . . . . . . . . . . . . . . . . .

### 7.33 ConstantExpressions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

iv

---

# 8 语句

# 8 Statements
### 8.1 NormalandAbruptStatementExecution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.2 ExpressionStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.3 Block . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.4 LocalDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.5 ifStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.6 LoopStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.7 whileStatementsanddoStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.8 forStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.9 for-ofStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.10 breakStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.11 continueStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.12 returnStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.13 switchStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.14 throwStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 8.15 tryStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 8.15.1 catchClause . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 8.15.2 finallyClause. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 8.15.3 tryStatementExecution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 9 类

# 9 Classes
### 9.1 ClassDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.1.1 AbstractClasses. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.2 ClassExtensionClause. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.3 ClassImplementationClause . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.3.1 ImplementingInterfaceMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.3.2 ImplementingRequiredInterfaceProperties . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.3.3 ImplementingOptionalInterfaceProperties . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.4 ClassMembers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.5 AccessModifiers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.5.1 PrivateAccessModifier. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.5.2 ProtectedAccessModifier . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.5.3 PublicAccessModifier . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.6 FieldDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.6.1 StaticandInstanceFields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.6.2 Readonly(Constant)Fields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.6.3 OptionalFields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.6.4 FieldInitialization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.6.5 FieldswithLateInitialization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.6.6 OverridingFields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.7 MethodDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.1 StaticMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.2 InstanceMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.3 AbstractMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.4 AsyncMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.5 OverridingMethods. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.6 NativeMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.7 MethodBody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.7.8 MethodsReturningthis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.8 ClassAccessorDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.9 ConstructorDeclaration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.9.1 FormalParameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.9.2 ConstructorBody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 9.9.3 ExplicitConstructorCall . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

v
#### 9.9.4 DefaultConstructor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 9.10 Inheritance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 10 接口

# 10 Interfaces
### 10.1 InterfaceDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 10.2 SuperinterfacesandSubinterfaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 10.3 InterfaceMembers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 10.4 InterfaceProperties. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 10.4.1 RequiredInterfaceProperties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 10.4.2 OptionalInterfaceProperties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 10.5 InterfaceMethodDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 10.6 InterfaceInheritance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 11 枚举

# 11 Enumerations
### 11.1 EnumerationIntegerValues . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 11.2 EnumerationStringValues . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 11.3 EnumerationOperations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 12 错误处理

# 12 ErrorHandling
### 12.1 Errors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 13 模块和命名空间

# 13 ModulesandNamespaces
### 13.1 ImportDirectives . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.1.1 BindAllwithQualifiedAccess . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.1.2 DefaultImportBinding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.1.3 SelectiveBinding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.1.4 ImportTypeDirective. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.1.5 ImportPath . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.1.6 SeveralBindingsforOneImportPath . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 13.2 StandardLibraryUsage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 13.3 Top-LevelDeclarations. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.3.1 ExportedDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 13.4 NamespaceDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 13.5 ExportDirectives . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.5.1 SelectiveExportDirective . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.5.2 SingleExportDirective . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.5.3 ExportTypeDirective. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 13.5.4 Re-ExportDirective. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 13.6 Top-LevelStatements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 13.7 ProgramEntryPoint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 14 环境声明

# 14 AmbientDeclarations
### 14.1 AmbientConstantDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 14.2 AmbientFunctionDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 14.3 AmbientOverloadFunctionDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 14.4 AmbientClassDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 14.4.1 AmbientIndexer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 14.4.2 AmbientCallSignature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 14.4.3 AmbientIterable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 14.5 AmbientInterfaceDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 14.6 AmbientNamespaceDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 14.6.1 ImplementingAmbientNamespaceDeclaration . . . . . . . . . . . . . . . . . . . . . . . .


---

# 15 语义规则

# 15 SemanticRules
### 15.1 SemanticEssentials . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

vi
#### 15.1.1 TypeofStandaloneExpression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.2 SpecificsofAssignment-likeContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.3 SpecificsofVariableInitializationContext . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.4 SpecificsofNumericOperatorContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.5 SpecificsofStringOperatorContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.6 OtherContexts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.7 SpecificsofTypeParameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.1.8 SemanticEssentialsSummary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.2 Subtyping. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.1 SubtypingforNon-GenericClassesandInterfaces . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.2 SubtypingforGenericClassesandInterfaces . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.3 SubtypingforLiteralTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.4 SubtypingforUnionTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.5 SubtypingforFunctionTypes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.6 SubtypingforFixed-SizeArrayTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.7 SubtypingforIntersectionTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.2.8 SubtypingforDifferenceTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.3 TypeIdentity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.4 Assignability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.5 Invariance,CovarianceandContravariance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.6 CompatibilityofCallArguments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.7 TypeInference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.7.1 TypeInferenceforNumericLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.7.2 SmartTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.8 Overriding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.8.1 OverridinginClasses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.8.2 OverridingandOverloadinginInterfaces . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.8.3 Override-CompatibleSignatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.9 Overloading . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.9.1 OverloadResolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.10 TypeErasure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.11 StaticInitialization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.11.1 StaticInitializationSafety. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.12 Dispatch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 15.13 CompatibilityFeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 15.13.1 ExtendedConditionalExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 16 并发

# 16 Concurrency
### 16.1 IntroductoryNote . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 16.2 ConcurrencySubsystemOverview. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.2.1 MajorConcurrencyFeatures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 16.3 AsynchronousAPI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.3.1 AsyncFunctions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.3.2 AsyncLambdas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.3.3 AsyncMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.3.4 await . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.3.5 Promise . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 16.3.6 UnhandledRejectedPromises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 16.4 Coroutines(Experimental) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 17 实验性特性

# 17 ExperimentalFeatures
### 17.1 Typechar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.1.1 CharacterLiterals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.1.2 CharacterEqualityOperators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

vii
### 17.2 Fixed-SizeArrayTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.2.1 Fixed-SizeArrayCreation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.3 ResizableArrayCreationExpressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.3.1 RuntimeEvaluationofArrayCreationExpressions . . . . . . . . . . . . . . . . . . . . . .

### 17.4 EnumerationsExperimental . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.4.1 EnumerationMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.5 IndexableTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.6 IterableTypes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.7 CallableTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.7.1 CallableTypeswith$_invokeMethod . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.7.2 CallableTypeswith$_instantiateMethod . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.8 Statements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.8.1 For-ofExplicitTypeAnnotation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.9 OverloadDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.9.1 FunctionOverloadDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.9.2 ClassMethodOverloadDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.9.3 InterfaceMethodOverloadDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.9.4 ConstructorOverloadDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.9.5 OverloadAliasNameSameAsFunctionName . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.9.6 OverloadAliasNameSameAsMethodName . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.10 NativeFunctionsandMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.10.1 NativeFunctions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.10.2 NativeMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.10.3 NativeConstructors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.11 ClassesExperimental . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.11.1 FinalClasses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.11.2 FinalMethods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.11.3 ConstructorNames . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.12 DefaultInterfaceMethodDeclarations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.13 AddingFunctionalitytoExistingTypes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.13.1 FunctionswithReceiver . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.13.2 ReceiverType . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.13.3 AccessorswithReceiver . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.13.4 FunctionTypeswithReceiver . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.13.5 LambdaExpressionswithReceiver. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 17.13.6 ImplicitthisinLambdawithReceiverBody . . . . . . . . . . . . . . . . . . . . . . . . .

### 17.14 TrailingLambdas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 18 注解

# 18 Annotations
### 18.1 DeclaringAnnotations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 18.1.1 TypesofAnnotationFields . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 18.2 UsingAnnotations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 18.2.1 UsingSingleFieldAnnotations. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 18.3 ExportingandImportingAnnotations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 18.4 AmbientAnnotations. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 18.5 StandardAnnotations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

#### 18.5.1 RetentionAnnotation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 18.6 RuntimeAccesstoAnnotations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 19 标准库

# 19 StandardLibrary

---

# 20 实现细节

# 20 ImplementationDetails
### 20.1 ImportPathLookup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 20.2 ModulesinHostSystem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

viii
### 20.3 GettingTypeViaReflection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 20.4 EnsuringModuleInitialization. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 20.5 GenericandFunctionTypesPeculiarities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 20.6 KeywordstructandArkUI. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 20.7 OutOfMemoryErrorforPrimitiveTypeOperations . . . . . . . . . . . . . . . . . . . . . . . . . . .

### 20.8 MakeaBridgeMethodforOverridingMethod . . . . . . . . . . . . . . . . . . . . . . . . . . . . .


---

# 21 语法总结

# 21 GrammarSummary

---

# 22 贡献者

# 22 Contributors
Index 323
ix
x
CHAPTER
ONE
INTRODUCTION
This document presents complete information on the new common-purpose, multiparadigm programming language
calledArkTS.
### 1.1 Overall Description

TheArkTSlanguagecombinesandsupportsfeaturesthathavealreadyprovenhelpfulandpowerfulinmanywell-known
programminglanguages.
ArkTS supports imperative, object-oriented, functional, and generic programming paradigms, and combines them
safelyandconsistently.
Atthesametime,ArkTSdoesnotsupportfeaturesthatallowsoftwaredeveloperstowritedangerous,unsafe,orinef-
ficientcode. Inparticular, thelanguageusesthestrongstatictypingprinciple. Objecttypesaredeterminedbytheir
declarations,andnodynamictypechangeisallowed. Thesemanticcorrectnessischeckedatcompiletime.
ArkTSisdesignedasapartofthemodernlanguagemanifold. Toprovideanefficientandsafelyexecutablecode,the
language takes flexibility and power from TypeScript and its predecessor JavaScript, and the static typing principle
fromJavaandKotlin. TheoveralldesignkeepstheArkTSsyntaxstylesimilartothatofthoselanguages,andsomeof
itsimportantconstructsarealmostidenticaltotheirsonpurpose.
Inotherwords,thereisasignificantcommonsubsetoffeaturesofArkTSontheonehand,andofTypeScript,JavaScript,
Java,andKotlinontheother. Consequently,theArkTSstyleandconstructsarenopuzzlefortheTypeScriptandJava
users who can intuitively sense the meaning of most constructs of the new language even if not understand them
completely.
This stylistic and semantic similarity permits smoothly migrating the applications originally written in TypeScript,
Java,orKotlintoArkTS.
Like its predecessors, ArkTS is a relatively high-level language. It means that the language provides no access to
low-levelmachinerepresentations. Asahigh-levellanguage,ArkTSsupportsautomaticstoragemanagement,i.e.,all
dynamicallycreatedobjectsaredeallocatedautomaticallysoonaftertheyarenolongeravailable,anddeallocatingthem
explicitlyisnotrequired.
ArkTSisnotmerelyalanguage,butratheracomprehensivesoftwaredevelopmentecosystemthatfacilitatesthecreation
ofsoftwaresolutionsinvariousapplicationdomains.
TheArkTSecosystemincludesthelanguagealongwithitscompiler,accompanyingdocuments,guidelines,tutorials,
thestandardlibrary(seeStandardLibrary),andasetofadditionaltoolsthatperformtransitionfromotherlanguages
(currently,TypeScriptandJava)toArkTSautomaticallyorsemi-automatically.
TheArkTSlanguageasawholeischaracterizedbythefollowing:
1
ArkTSSpecification,Release1.2.0
• Objectorientation
TheArkTSlanguagesupportstheobject-orientedprogramming(OOP)approachbasedonclassesandinterfaces.
Themajornotionsofthisapproachareasfollows:
– Classeswithsingleinheritance,
– Interfacesasabstractionstobeimplementedbyclasses,and
– Methods(classinstanceorinterfacemethods)withoverridinganddynamicdispatchmechanisms.
Objectorientationiscommoninmanyifnotallmodernprogramminglanguages. Itenablespowerful,flexible,
safe,clear,andadequatesoftwaredesign.
• Modularity
TheArkTSlanguagesupportsthecomponentprogrammingapproach. Itpresumesthatsoftwareisdesignedand
implementedasacompositionofmodules.
AmoduleinArkTSisastandalone,independentlycompiledunitthatcombinesvariousprogrammingresources
(types,classes,functions,andsoon). Amodulecancommunicatewithothermodulesbyexportingallorsome
ofitsresourcesto,orimportingfromothermodules.
• Genericity
SomeprogramentitiesinArkTScanbetype-parameterized. Itmeansthatanentitycanrepresentaveryhigh-
level(abstract)concept. Providingmoreconcretetypeinformationconstitutestheinstantiationofanentityfora
particularusecase.
Aclassicalillustrationisthenotionofalistthatrepresentsthe‘idea’ofanabstractdatastructure. Anabstract
notioncanbeturnedintoaconcretelistbyprovidingadditionalinformation(i.e.,typeoflistelements).
Asimilarfeature(genericsortemplates)supportedbymanyprogramminglanguagesenablesmakingprograms
andprogramstructuresmoregenericandreusable,andservesasabasisofthegenericprogrammingparadigm.
• Multitargeting
ArkTSprovidesanefficientapplicationdevelopmentsolutionforawiderangeofdevices. Thedeveloper-friendly
ArkTSecosystemisacross-platformdevelopmentprovidingauniformprogrammingenvironmentformanypop-
ularplatforms. Itcangenerateoptimizedapplicationscapableofoperatingunderthelimitationsoflightweight
devices,orrealizingthefullpotentialofanyspecific-targethardware.
### 1.2 Lexical and Syntactic Notation

Thissectionintroducesthenotationknownascontext-freegrammar. Thenotationisusedthroughoutthisspecification
todefinethelexicalandsyntacticstructureofaprogram.
The ArkTS lexical notation defines a set of rules, or productions that specify the structure of the elementary lan-
guagepartscalledtokens. AlltokensaredefinedinLexicalElements. Thesetoftokens(identifiers,keywords,num-
bers/numericliterals,operatorsigns,delimiters),specialcharacters(whitespacesandlineseparators),andcomments
comprisesthelanguage’salphabet.
Thetokensdefinedbythelexicalgrammarareterminalsymbolsofsyntacticnotation. Syntacticnotationdefinesaset
ofproductionsstartingfromthegoalsymbolmoduleDeclaration(seeModulesandNamespaces). Itisasentencethat
consistsofasingledistinguishednonterminal,anddescribeshowsequencesoftokenscanformsyntacticallycorrect
programs.
2 Chapter1. Introduction
ArkTSSpecification,Release1.2.0
Lexicalandsyntacticgrammarsaredefinedasarangeofproductions,andeachproductioniscomprisedofthefollow-
ing:
• Abstractsymbol(nonterminal)asitsleft-handside,
• Sequenceofoneormorenonterminalandterminalsymbolsasitsright-handside,
• Character‘:’ asaseparatorbetweentheleft-andright-handsides,and
• Character‘;’astheendmarker.
A grammar starts from the goal symbol and specifies the language, i.e., the set of possible sequences of terminal
symbolsthatcanresultfromrepeatedlyreplacinganynonterminalintheleft-hand-sidesequenceforaright-handside
oftheproduction.
Grammarscanusethefollowingadditionalsymbols(sometimescalledmetasymbols)intheright-handsideofagram-
marproductionalongwithterminalandnonterminalsymbols:
• Verticalline‘|’tospecifyalternatives.
• Questionmark‘?’tospecifyanoptionaloccurrence(zero-orone-time)oftheprecedingterminalornonterminal.
• Asterisk‘*’tomarkaterminalornonterminalthatcanoccurzeroormoretimes.
• Parentheses‘(’and‘)’toencloseanysequenceofterminalsand/ornonterminalsmarkedwiththemetasymbols
‘?’or‘*’.
Themetasymbolsspecifythestructuringrulesforterminalandnonterminalsequences. However,theyarenotpartof
terminalsymbolsequencesthatcomprisetheresultantprogramtext.
Theexamplebelowrepresentsaproductionthatspecifiesalistofexpressions:
expressionList:
expression (',' expression)* ','?
;
This production introduces the following structure defined by the nonterminal expressionList. The expression list
mustconsistofasequenceofexpressionsseparatedbytheterminalsymbol‘,’. Thesequencemusthaveatleastone
expression. Thelistisoptionallyterminatedbytheterminalsymbol‘,’.
AllgrammarrulesarepresentedintheGrammarsection(seeGrammarSummary)ofthisSpecification.
### 1.3 Terms and Definitions

This section contains the alphabetical list of important terms found in the Specification, and their ArkTS-specific
definitions. Suchdefinitionsarenotgenericandcandiffersignificantlyfromthedefinitionsofthesametermsasused
inotherlanguages,applicationareas,orindustries.
abstractdeclaration
–anordinaryinterfacemethoddeclarationthatspecifiesthemethod’snameandsignature.
arraylength
–thenumberofelementsinaresizablearray.
arraytype
–atypethatconsistsofmorethanoneelement.
1.3. TermsandDefinitions 3
ArkTSSpecification,Release1.2.0
castingconversion
–aconversionofanoperandofacastexpressiontoanexplicitlyspecifiedtype.
classlevelscope
–a namethatis declaredinsidea class, andis accessibleinsidethe classandsometimes outsidethatclass by
meansofanaccessmodifier,orviaaderivedclass).
comment
– a piece of text, insignificant for the syntactic grammar, that is added to a stream in order to document and
complimentsourcecode.
compile-timeerror
–atextmessagedisplayedbythecompilerifanerrorisidentifiedinaprogramcodethatpreventsthecodetobe
generated.
compile-timewarning
–atextmessagedisplayedbythecompilerifaprogramcodeisfoundtohavesomelogicalinconsistencies,and
itisrecommendedthattheprogrammerreconsidersthedesignandactualcoding.
constant
–seeconstantdeclaration.
constantdeclaration
–declarationthatintroducesanewvariabletowhichanimmutableinitialvaluecanbeassignedonlyonceatthe
timeofinstantiation.
context-freegrammar
–grammarinwhichtheleft-handsideofeachproductionruleconsistsofonlyasinglenonterminalsymbol.
expression
–aformulaforcalculatingvalues. Anexpressionhasthesyntacticformthatisacompositionofoperatorsand
parentheses,whereparenthesesareusedtochangetheorderofcalculation. Thedefaultorderofcalculationis
determinedbyoperatorpreferences.
fitinto(v.)
–belong,orbeimplicitlyconvertibletoanentity(seeWideningNumericConversions).
fixed-sizearraytype
– a built-in type that consists of more than one element, and has its length set only once to achieve a better
performance.
functiondeclaration
–adeclarationthatspecifiesnames,signatures,andbodieswhenintroducinganamedfunction.
functionscope
–sameasmethodscope.
functiontypeparameterscope
–ascopeofatypeparameternameinafunctiondeclaration. Itisidenticaltothatentiredeclaration.
functiontypesconversion
–aconversionofonefunctiontypetoanother.
generic
–seegenerictype.
generictype
–anamedtype(classorinterface)thathastypeparameters.
goalsymbol
–asentencethatconsistsofasingledistinguishednonterminal(moduleDeclaration). Thegoalsymboldescribes
howsequencesoftokenscanformsyntacticallycorrectprograms.
4 Chapter1. Introduction
ArkTSSpecification,Release1.2.0
grammar
–setofrulesthatdescribewhatpossiblesequencesofterminalandnonterminalsymbolsaprogramminglan-
guageinterpretsascorrect.
Grammarisarangeofproductions. Eachproductioncomprisesanabstractsymbol(nonterminal)asitsleft-hand
side,andasequenceofnonterminalandterminalsymbolsasitsright-handside. Eachproductioncontainsthe
characters‘:’ asaseparatorbetweentheleft-andright-handsides,and‘;’astheendmarker.
interfacelevelscope
– a name declared inside an interface is considered to have interface level scope, and is accessible inside and
outsidetheinterface.
keyword
–oneofreservedwordsthathavetheirmeaningspermanentlypredefinedinthelanguage.
linearization
–de-nestingofallnestedtypesinauniontypetopresentthemintheformofaflatlinethatincludesnomore
uniontypes.
literal
–arepresentationofavaluetype.
match(v.)
–correspondtoanentity.
metasymbol
–additionalsymbols‘|’,‘?’,‘*’,‘(’,and‘)’thatcanbeusedalongwithterminalandnonterminalsymbolsin
theright-handsideofagrammarproduction.
method
–anordered3-tupleconsistingoftypeparameters,argumenttypes,andreturntypes.
methodscope
–ascopeofanamedeclaredimmediatelyinsidethebodyofamethod(function)declaration. Methodscopeis
identicaltothebodyofthatmethod(function)declarationfromtheplaceofdeclarationanduptotheendofthe
body.
modulelevelscope
– a name in the module level scope that is applicable to modules only, and is accessible throughout the entire
moduleandinothermodulesifexported.
narrowingconversion
–aconversionthatcancausealossinformationabouttheoverallmagnitudeofanumericvalue,andpotentially
alossofprecisionandrange.
non-generic
–seenon-generictype.
non-generictype
–anamedtype(classorinterface)thathasnotypeparameters.
nonterminal
–seenonterminalsymbol.
nonterminalsymbol
–asyntacticallyvariabletokenthatresultsfromthesuccessiveapplicationofproductionrules.
nullabletype
–avariabledeclaredtohavethevaluenull,ortype T | nullthatcanholdvaluesoftypeTanditsderived
types.
1.3. TermsandDefinitions 5
ArkTSSpecification,Release1.2.0
nullishvalue
–areferencewhichisnullorundefined.
operand
–anargumentofanoperation. Syntactically,operandshavetheformofsimpleorqualifiedidentifiersthatrefer
tovariablesormembersofstructuredobjects. Inturn,operandscanbeoperatorswhosepreferences(‘priorities’)
arehigherthanthepreferenceofagivenoperator.
operation
–aninformalnotionthatsignifiesanactionoraprocessofoperatorevaluation.
operationsign
–alanguagetokenthatsignifiesanoperatorandconventionallydenotesausualmathematicaloperator,e.g.,‘+’
foraddition,‘/’fordivision,etc. However,somelanguagesallowusingidentifierstodenoteoperators,and/or
arbitrarilycombiningcharactersthatarenottokensinthealphabetofthatlanguage(i.e.,operatorsigns).
operator(inprogramminglanguages)
–thetermcanhaveseveralmeaningsasfollows:
(1)atokenthatdenotestheactiontobeperformedonavalue(addition,subtraction,comparison,etc.).
(2) a syntactic construct that denotes an elementary calculation within an expression. An operator normally
consistsofanoperatorsignandoneormoreoperands.
Inunaryoperatorsthathaveasingleoperand,theoperatorsigncanbeplacedeitherinfrontoforafteranoperand
(prefixandpostfixunaryoperatorrespectively).
Ifbothoperandsareavailable,thentheoperatorsigncanbeplacedbetweenthetwo(infix binaryoperator). A
conditionaloperatorwiththreeoperandsiscalledternary.
Someoperatorshavespecialnotations. Forexample,anindexingoperatorhasaconventionalformlikea[i]while
formallybeingabinaryoperator.
Somelanguagestreatoperatorsassyntacticsugar,i.e.,aconventionalversionofamorecommonconstructor
function call. Therefore, an operator like a+b is conceptually handled as the call +(a,b), where the operator
signplaystheroleofafunctionname,andtheoperandsarefunctioncallarguments.
overloading
–alanguagefeaturethatallowsusingasinglenametocallseveralfunctions(inthegeneralsense,i.e.,including
methodsandconstructors)withdifferentsignaturesanddifferentbodies.
own(adj.)
–ofamembertextuallydeclaredinaclass,interface,type,etc.,asopposedtomembersinheritedfrombaseclass
(superclass),baseinterfaces(superinterface),basetype(supertype),etc.
production
–asequenceofterminalandnonterminalsymbolsthataprogramminglanguageinterpretsascorrect.
punctuator
–atokenthatservestoseparate,complete,orotherwiseorganizeprogramelementsandparts: commas,semi-
colons,parentheses,squarebrackets,etc.
qualifiedname
–anamethatconsistsofasequenceofidentifiersseparatedwiththetoken‘.’.
resizablearraytype
–abuilt-intypethatconsistsofmorethanoneelement,andcanhavethenumberofconstituentelementschanged
atruntime.
scopeofaname
–aregionofprogramcodewithinwhichanentity—asdeclaredbythatname—canbeaccessedorreferredto
byitssimplenamewithoutanyqualification.
6 Chapter1. Introduction
ArkTSSpecification,Release1.2.0
simplename
–anamethatconsistsofasingleidentifier.
staticmember
–aclassmemberthatisnotrelatedtoaparticularclassinstance. Astaticmembercanbeusedacrossanentire
programbyusingaqualifiednamenotation(qualificationisthenameofaclass).
subcomponent(derivedcomponent,childcomponent)
–acomponentproducedby,inheritedfrom,anddependentfromanothercomponent.
supercomponent(basecomponent,parentcomponent)
–acomponentfromwhichanothercomponentisderived.
terminal
–seeterminalsymbol.
terminalsymbol
–asyntacticallyinvariabletoken(i.e.,asyntacticnotationdefineddirectlybyaninvariableformofthelexical
grammarthatdefinesasetofproductionsstartingfromthegoalsymbol).
token
–anelementary partofaprogramming language: identifier, keyword, operatorand punctuator, orliteral. To-
kensarelexicalinputelementsthatformthevocabularyofalanguage,andcanactasterminalsymbolsofthe
language’ssyntacticgrammar.
tokenization
–findingthelongestsequenceofcharactersthatformsavalidtoken(i.e.,establishingatoken)intheprocessof
codebasereadingbythemachine.
typeparameterscope
– the scope of a name of a type parameter that is declared in a class or an interface. Type parameter scope is
identicaltotheentiredeclaration(exceptstaticmemberdeclarations).
typereference
–referencesthatrefertonamedtypesbyspecifyingtheirtypenamesandtypearguments,whereapplicable,to
besubstitutedfortypeparametersofthenamedtype.
variable
–seevariabledeclaration.
variabledeclaration
–adeclarationthatintroducesanewnamedvariabletowhichamodifiableinitialvaluecanbeassigned.
whitespace
–lexicalinputelementsthatseparatestokensfromoneanotherinordertoimprovethesourcecodereadability
andavoidambiguities.
wideningconversion
–aconversionthatcausesnolossofinformationabouttheoverallmagnitudeofanumericvalue.
1.3. TermsandDefinitions 7
ArkTSSpecification,Release1.2.0
8 Chapter1. Introduction
CHAPTER
TWO
LEXICAL ELEMENTS
ThischapterdiscussesthelexicalstructureoftheArkTSprogramminglanguage.
### 2.1 Use of Unicode Characters

TheArkTSprogramminglanguageusescharactersoftheUnicodeCharacterset1 asitsterminalsymbols. Itusesthe
UnicodeUTF-16encodingtorepresenttextinsequencesof16-bitcodeunits.
ThetermUnicodecodepointisusedinthisspecificationonlywheresuchrepresentationisrelevanttoreferthereader
toUnicodeCharactersetandUTF-16encoding. Wheresuchrepresentationisirrelevanttothediscussion,thegeneric
termcharacterisused.
### 2.2 Lexical Input Elements

Thelanguagehasthefollowingtypesoflexicalinputelements:
• WhiteSpaces,
• LineSeparators,
• Tokens,and
• Comments.
### 2.3 White Spaces

Whitespacesarelexicalinputelementsthatseparatetokensfromoneanother. Whitespacesincludethefollowing:
• Space(U+0020),
• Horizontaltabulation(U+0009),
1UnicodeStandardVersion15.0.0,https://www.unicode.org/versions/Unicode15.0.0/
9
ArkTSSpecification,Release1.2.0
• Verticaltabulation(U+000B),
• Formfeed(U+000C),
• No-breakspace(U+00A0),and
• Zero-widthno-breakspace(U+FEFF).
Whitespacesimprovesourcecodereadabilityandhelpavoidingambiguities. Whitespacesareignoredbythesyntactic
grammar(seeGrammarSummary). Whitespacesneveroccurwithinasingletoken,butcanoccurwithinacomment.
### 2.4 Line Separators

LineseparatorsarelexicalinputelementsthatseparatetokensfromoneanotheranddividesequencesofUnicodeinput
charactersintolines. Lineseparatorsincludethefollowing:
• Newlinecharacter(U+000AorASCII<LF>),
• Carriagereturncharacter(U+000DorASCII<CR>),
• Lineseparatorcharacter(U+2028orASCII<LS>),and
• Paragraphseparatorcharacter(U+2029orASCII<PS>).
Lineseparatorsimprovesourcecodereadability. Anysequenceoflineseparatorsisconsideredasingleseparator.
Lineseparatorsareoftentreatedaswhitespaces,exceptwherelineseparatorshavespecialmeanings. SeeSemicolons
formoredetails.
### 2.5 Tokens

Tokensformthevocabularyofthelanguage. Therearefourclassesoftokens:
• Identifiers,
• Keywords,
• OperatorsandPunctuators,and
• Literals.
Token is the only lexical input element that can act as a terminal symbol of the syntactic grammar (see Grammar
Summary). In the process of tokenization, the next token is always the longest sequence of characters that form a
validtoken. Tokensareseparatedbywhitespaces(seeWhiteSpaces), operators, orpunctuators(seeOperatorsand
Punctuators). Whitespacesareignoredbythesyntacticgrammar(seeGrammarSummary).
10 Chapter2. LexicalElements
ArkTSSpecification,Release1.2.0
### 2.6 Identifiers

Identifier is a sequence of one or more valid Unicode characters. The Unicode grammar of identifiers is based on
characterpropertiesspecifiedbytheUnicodeStandard.
Thefirstcharacterinanidentifiermustbe‘$’,‘_’,oranyUnicodecodepointwiththeUnicodeproperty‘ID_Start’2.
OthercharactersmustbeUnicodecodepointswiththeUnicodeproperty,oroneofthefollowingcharacters:
• ‘$’(\U+0024),
• ‘Zero-WidthNon-Joiner’(<ZWNJ>,\U+200C),or
• ‘Zero-WidthJoiner’(<ZWJ>,\U+200D).
Identifier:
IdentifierStart IdentifierPart*
;
IdentifierStart:
UnicodeIDStart
| '$'
| '_'
| '\\' EscapeSequence
;
IdentifierPart:
UnicodeIDContinue
| '$'
| ZWNJ
| ZWJ
| '\\' EscapeSequence
;
ZWJ:
'\u200C'
;
ZWNJ:
'\u200D'
;
UnicodeIDStart
: Letter
| ['$']
| '\\' UnicodeEscapeSequence;
UnicodeIDContinue
: UnicodeIDStart
| UnicodeDigit
| '\u200C'
| '\u200D';
UnicodeEscapeSequence:
'u' HexDigit HexDigit HexDigit HexDigit
| 'u' '{' HexDigit HexDigit+ '}'
(continuesonnextpage)
2https://unicode.org/reports/tr31/
2.6. Identifiers 11
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
;
Letter
: UNICODE_CLASS_LU
| UNICODE_CLASS_LL
| UNICODE_CLASS_LT
| UNICODE_CLASS_LM
| UNICODE_CLASS_LO
;
UnicodeDigit
: UNICODE_CLASS_ND
;
SeeGrammarSummaryfortheUnicodecharactercategoriesUNICODE_CLASS_LU,UNICODE_CLASS_LL,UNI-
CODE_CLASS_LT,UNICODE_CLASS_LM,UNICODE_CLASS_LO,andUNICODE_CLASS_ND.
### 2.7 Keywords

KeywordsarereservedwordswithmeaningspermanentlypredefinedinArkTS.Keywordsarecase-sensitive,andtheir
exactspellingispresentedinthefollowingfourtables. Thekindsofkeywordsarediscussedbelow.
1. Thefollowinghardkeywordsarereservedinanycontext,andcannotbeusedasidentifiers:
abstract enum let this
as export native throw
async extends new true
await false null try
break final overload typeof
case for override undefined
class function private while
const if protected
constructor implements public
continue import return
default in static
do instanceof switch
else interface super
2. Namesandaliasesofpredefinedtypesarehardkeywords,andcannotbeusedasidentifiers:
12 Chapter2. LexicalElements
ArkTSSpecification,Release1.2.0
Primaryname Alias
Any
bigint BigInt
boolean Boolean
byte Byte
char Char
double Double
float Float
int Int
long Long
number Number
Object object
short Short
string String
void
3. Thefollowingsoftkeywordshavespecialmeaningincertaincontextsbutarevalididentifierselsewhere:
catch namespace
declare of
finally out
from readonly
get set
keyof type
4. Thefollowingidentifiersarealsotreatedassoftkeywordsreservedforthefutureuse,orcurrentlyusedinTypeScript:
is struct var yield
### 2.8 Operators and Punctuators

Operators are tokens that denote various actions to be performed on values: addition, subtraction, comparison, and
other. Thekeywordsinstanceofandtypeofalsoactasoperators.
Punctuators are tokens that separate, complete, or otherwise organize program elements and parts: commas, semi-
colons,parentheses,squarebrackets,etc.
Thefollowingcharactersequencesrepresentoperatorsandpunctuators:
2.8. OperatorsandPunctuators 13
ArkTSSpecification,Release1.2.0
+ & += |= &= < ?.
- | -= ^= && > !
* ^ *= <<= || === <=
/ >> /= >>= ++ == >=
% << %= >>>= -- = ...
( ) [ ] { } ??
, ; . : != !== **
**=
### 2.9 Literals

Literalsarevaluesofcertaintypes(seePredefinedTypesandLiteralTypes).
Literal:
IntegerLiteral
| FloatLiteral
| BigIntLiteral
| BooleanLiteral
| StringLiteral
| MultilineStringLiteral
| NullLiteral
| UndefinedLiteral
| CharLiteral
;
SeeCharacterLiteralsfortheexperimentalchar literal.
Eachliteralisdescribedindetailbelow.
#### 2.9.1 Numeric Literals

Numericliteralsincludeintegerandfloating-pointliterals.
#### 2.9.2 Integer Literals

Integer literals represent numbers that have neither a decimal point nor an exponential part. Integer literals can be
writtenwithradices16(hexadecimal),10(decimal),8(octal),and2(binary)asfollows:
IntegerLiteral:
DecimalIntegerLiteral
(continuesonnextpage)
14 Chapter2. LexicalElements
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
| HexIntegerLiteral
| OctalIntegerLiteral
| BinaryIntegerLiteral
;
DecimalIntegerLiteral:
'0'
| DecimalDigitNotZero ('_'? DecimalDigit)*
;
DecimalDigit:
[0-9]
;
DecimalDigitNotZero:
[1-9]
;
HexIntegerLiteral:
'0' [xX] ( HexDigit
| HexDigit (HexDigit | '_')* HexDigit
)
;
HexDigit:
[0-9a-fA-F]
;
OctalIntegerLiteral:
'0' [oO] ( OctalDigit
| OctalDigit (OctalDigit | '_')* OctalDigit )
;
OctalDigit:
[0-7]
;
BinaryIntegerLiteral:
'0' [bB] ( BinaryDigit
| BinaryDigit (BinaryDigit | '_')* BinaryDigit )
;
BinaryDigit:
[0-1]
;
Integralliteralswithdifferentradicesarerepresentedbytheexamplesbelow:
153 // decimal literal
1
1_153 // decimal literal
2
0xBAD3 // hex literal
3
0xBAD_3 // hex literal
4
(continuesonnextpage)
2.9. Literals 15
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
0o777 // octal literal
5
0b101 // binary literal
6
Theunderscorecharacter‘_’betweensuccessivedigitscanbeusedtoimprovereadability. Underscorecharactersin
suchpositionsdonotchangethevaluesofliterals. However,theunderscorecharactermustbeneithertheveryfirstnor
theverylastsymbolofanintegerliteral.
TypeofintegerliteralisdeterminedbyusingTypeInferenceforNumericLiteralsifitscontextallowsinferringtype.
Otherwise,thetypeisdetermenedasfollows:
• int if the literal value can be represented by a non-negative 32-bit number, i.e., the value is in the range
0..max(int);or
• longotherwise.
Acompile-timeerroroccursifanintegerliteralvalueistoolargeforthevaluesoftypelong. Theconceptisrepresented
bytheexamplesbelow:
// literals of type int:
1
0
2
1
3
0x7F
4
0x7FFF_FFFF // max(int)
5
6
// literals of type long:
7
0x8000_0000
8
0x7FFF_FFFF_1
9
9223372036854775807 // max(long)
10
11
// compile-time error as value is too large:
12
9223372036854775808 // max(long) + 1
13
0xFFFF_FFFF_FFFF_FFFF_0
14
#### 2.9.3 Floating-Point Literals

Floating-pointliteralsrepresentdecimalnumbersandconsistofawhole-numberpart,adecimalpoint,afractionpart,
anexponent,andafloattypesuffixasfollows:
FloatLiteral:
DecimalIntegerLiteral '.' FractionalPart? ExponentPart? FloatTypeSuffix?
| '.' FractionalPart ExponentPart? FloatTypeSuffix?
| DecimalIntegerLiteral ExponentPart? FloatTypeSuffix
;
ExponentPart:
[eE] [+-]? DecimalIntegerLiteral
;
FractionalPart:
DecimalDigit
(continuesonnextpage)
16 Chapter2. LexicalElements
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
| DecimalDigit (DecimalDigit | '_')* DecimalDigit
;
FloatTypeSuffix:
'f'
;
Theconceptisrepresentedbytheexamplesbelow:
3.14
1
3.14f
2
3.141_592
3
.5
4
1234f
5
1e10
6
1e10f
7
Theunderscorecharacter‘_’betweensuccessivedigitscanbeusedtoimprovereadability. Underscorecharactersin
suchpositionsdonotchangethevaluesofliterals. However,theunderscorecharactermustbeneithertheveryfirstnor
theverylastsymbolofaliteral.
Floating-pointliteralsareoffloating-pointtypesthatmatchliteralsasfollows:
• floatiffloattypesuffixispresent;or
• floatordoublethatisinferredusingTypeInferenceforNumericLiteralsifitscontextallowstoinfertype;or
• doubleotherwise(typenumberisanaliastodouble).
Acompile-timeerroroccursifafloating-pointliteralistoolargeforitstype:
// compile-time error as value is too large for type float:
1
3.4e39f
2
3
// compile-time error as value is too large for type double:
4
1.7e309
5
#### 2.9.4 Bigint Literals

Bigintliteralsrepresentintegernumberswithanunlimitednumberofdigits.
Bigintliteralsarealwaysoftypebigint(seeTypebigint).
Abigintliteralisanintegerliteralfollowedbythesymbol‘n’:
BigIntLiteral:
'0n'
| [1-9] ('_'? [0-9])* 'n'
;
Theconceptisrepresentedbytheexamplesbelow:
2.9. Literals 17
ArkTSSpecification,Release1.2.0
153n // bigint literal
1_153n // bigint literal
-153n // negative bigint literal
Theunderscorecharacter‘_’betweensuccessivedigitscanbeusedtoimprovereadability. Underscorecharactersin
suchpositionsdonotchangethevaluesofliterals. However,theunderscorecharactermustbeneithertheveryfirstnor
theverylastsymbolofabigintliteral.
Stringsthatrepresentnumbersoranyintegervaluecanbeconvertedtobigintbyusingbuilt-infunctionsasfollows:
BigInt(other: string): bigint
BigInt(other: long): bigint
TwomethodsallowtakingbitsCountlowerbitsofabigintnumberandreturnthemasaresult. Signedandunsigned
versionsarebothpossibleasfollows:
asIntN(bitsCount: long, bigIntToCut: bigint): bigint
asUintN(bitsCount: long, bigIntToCut: bigint): bigint
#### 2.9.5 Boolean Literals

Thetwobooleanliteralvaluesarerepresentedbythekeywordstrueandfalse.
BooleanLiteral:
'true' | 'false'
;
Booleanliteralsareofthebooleantype.
#### 2.9.6 String Literals

Stringliteralsconsistofzeroormorecharactersenclosedbetweensingleordoublequotes. Aspecialformofstring
literalsismultilinestringliteral(seeMultilineStringLiteral).
Stringliteralsareoftheliteraltypethatcorrespondstotheliteral. Ifanoperatorisappliedtotheliteral,thentheliteral
typeisreplacedforstring(seeTypestring).
StringLiteral:
'"' DoubleQuoteCharacter* '"'
| '\'' SingleQuoteCharacter* '\''
;
DoubleQuoteCharacter:
~["\\\r\n]
| '\\' EscapeSequence
;
SingleQuoteCharacter:
~['\\\r\n]
| '\\' EscapeSequence
(continuesonnextpage)
18 Chapter2. LexicalElements
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
;
EscapeSequence:
['"bfnrtv0\\]
| 'x' HexDigit HexDigit
| 'u' HexDigit HexDigit HexDigit HexDigit
| 'u' '{' HexDigit+ '}'
| ~[1-9xu\r\n]
;
Charactersinstringliteralsnormallyrepresentthemselves. However,certainnon-graphiccharacterscanberepresented
byexplicitspecificationsorUnicodecodes. Suchconstructsarecalledescapesequences.
Escape sequences can represent graphic characters within a string literal, e.g., single quotes ‘'’, double quotes ‘"’,
backslashes‘\’,andsomeothers. Anescapesequencealwaysstartswiththebackslashcharacter‘\’,followedbyone
ofthefollowingcharacters:
• "(doublequote,U+0022),
• '(neutralsinglequote,U+0027),
• b(backspace,U+0008),
• f(formfeed,U+000c),
• n(linefeed,U+000a),
• r(carriagereturn,U+000d),
• t(horizontaltab,U+0009),
• v(verticaltab,U+000b),
• \(backslash,U+005c),
• xandtwohexadecimaldigits(like7F),
• uandfourhexadecimaldigits(formingafixedUnicodeescapesequencelike\u005c),
• u{andatleastonehexadecimaldigitfollowedby}(formingaboundedUnicodeescapesequencelike\u{5c}),
and
• anysinglecharacterexceptdigitsfrom‘1’to‘9’,andcharacters‘x’,‘u’,‘CR’,and‘LF’.
Theexamplesareprovidedbelow:
let s1 = 'Hello, world!'
1
let s2 = "Hello, world!"
2
let s3 = "\\"
3
let s4 = ""
4
let s5 = "don’t worry, be happy"
5
let s6 = 'don\'t worry, be happy'
6
let s7 = 'don\u0027t worry, be happy'
7
2.9. Literals 19
ArkTSSpecification,Release1.2.0
#### 2.9.7 Multiline String Literal

Multiline strings can contain arbitrary text delimited by backtick characters ‘`’. Multiline strings can contain any
character,excepttheescapecharacter‘\’. Multilinestringscancontainnewlinecharacters:
MultilineStringLiteral:
'(cid:96)' (BacktickCharacter)* '(cid:96)'
;
BacktickCharacter:
~['\\\r\n]
| '\\' EscapeSequence
| LineContinuation
;
LineContinuation:
'\\' [\r\n\u2028\u2029]+
;
ThegrammarofembeddedExpressionisdescribedinStringInterpolationExpressions.
Anexampleofamultilinestringisprovidedbelow:
let sentence = (cid:96)This is an example of
1
a multiline string,
2
which should be enclosed in
3
backticks(cid:96)
4
MultilineStringliteralsareoftheliteraltypethatcorrespondstoaliteral. Ifanoperatorisappliedtoaliteral,thenthe
literaltypeisreplacedforstring(seeTypestring).
#### 2.9.8 Null Literal

Nullliteralistheonlyliteraloftypenull(seeTypenull)todenoteareferencewithoutpointingatanyentity. Thenull
literalisrepresentedbythekeywordnull:
NullLiteral:
'null'
;
ThevalueistypicallyusedfortypeslikeT | null(seeNullishTypes).
#### 2.9.9 Undefined Literal

Undefinedliteralistheonlyliteraloftypeundefined(seeTypeundefined)todenoteareferencewithavaluethatis
notdefined. Theundefinedliteralisrepresentedbythekeywordundefined:
20 Chapter2. LexicalElements
ArkTSSpecification,Release1.2.0
UndefinedLiteral:
'undefined'
;
### 2.10 Comments

Commentisapieceoftextaddedinthestreamtodocumentandcomplimentthesourcecode. Commentsareinsignif-
icantforthesyntacticgrammar(seeGrammarSummary).
Line comments begin with the sequence of characters ‘//’ as in the example below, and end with the line separator
character. Anycharacterorsequenceofcharactersbetweenthemisallowedbutignored.
// This is a line comment
1
Multilinecommentsbeginwiththesequenceofcharacters‘\*’asintheexamplebelow,andendwiththefirstsubsequent
sequenceofcharacters‘*/’. Anycharacterorsequenceofcharactersbetweenthemisallowedbutignored.
/*
1
This is a multiline comment
2
*/
3
Commentscannotbenested.
### 2.11 Semicolons

Declarations and statements are usually terminated by a line separator (see Line Separators). A semicolon must be
usedinsomecasestoseparatesyntaxproductionswritteninonelineortoavoidambiguity.
function foo(x: number): number {
1
x++;
2
x *= x;
3
return x
4
}
5
6
let i = 1
7
i-i++ // one expression
8
i;-i++ // two expressions
9
2.10. Comments 21
ArkTSSpecification,Release1.2.0
22 Chapter2. LexicalElements
CHAPTER
THREE
TYPES
ThischapterintroducesthenotionoftypethatisoneofthefundamentalconceptsofArkTSandotherprogramming
languages. TypeclassificationasacceptedinArkTSisdiscussedbelowalongwithallaspectsofusingtypesinprograms
writteninthelanguage.
Thetypeofanentityisconventionallydefinedasthesetofvaluestheentity(variable)cantake,andthesetofoperators
applicabletotheentityofagiventype.
ArkTSisastaticallytypedlanguage. Itmeansthatthetypeofeverydeclaredentityandeveryexpressionisknownat
compiletime. Thetypeofanentityiseithersetexplicitlybyadeveloper,orinferredimplicitly(seeTypeInference)by
thecompiler.
ThetypesintegraltoArkTSarecalledpredefinedtypes(seePredefinedTypes).
Thetypesintroduced,declared,anddefinedbyadeveloperarecalleduser-definedtypes. Alluser-definedtypesmust
havecompletetypedeclarationspresentedassourcecodeinArkTS.
ArkTStypesaresummarizedinthetablebelow:
PredefinedTypes User-DefinedTypes
byte,short, classtypes,
int,long, interfacetypes,
float,double, arraytypes,
number, fixedarraytypes,
boolean,char, tupletypes,
string, uniontypes,
bigint, literaltypes,
Any,Object, functiontypes,
never,void, typeparameters
undefined,null, enumerationtypes
Array<T>orT[],
FixedArray<T>
Note. Typenumberisanaliastodouble.
MostpredefinedtypeshavealiasestoimproveTypeScriptcompatibilityasfollows:
23
ArkTSSpecification,Release1.2.0
PrimaryName Alias
number Number
byte Byte
short Short
int Int
long Long
float Float
double Double
boolean Boolean
char Char
string String
bigint BigInt
Object object
Usingprimarynamesofpredefinedtypesisrecommendedinallcases.
### 3.1 Predefined Types

Predefinedtypesincludethefollowing:
• ValueTypes;
• TypeAny;
• TypeObject;
• Typenever;
• Typevoid;
• Typeundefined;
• Typenull;
• Typestring;
• Typebigint;
• ArrayTypes(Array<T>orT[]orFixedArray<T>).
### 3.2 User-Defined Types

User-defined typesincludethefollowing:
• Classtypes(seeClasses);
• Interfacetypes(seeInterfaces);
• Enumerationtypes(seeEnumerations);
24 Chapter3. Types
ArkTSSpecification,Release1.2.0
• FunctionTypes;
• TupleTypes;
• UnionTypes;
• TypeParameters;and
• LiteralTypes.
### 3.3 Using Types

Sourcecodecanrefertoatypebyusingthefollowing:
• Typereferencefor:
– NamedTypes,or
– Typealiases(seeTypeAliasDeclaration);
• In-placetypedeclarationfor:
– ArrayTypes,
– TupleTypes,
– FunctionTypes,
– FunctionTypeswithReceiver,
– KeyofTypes,
– UnionTypes,or
– Typeinparentheses.
Thesyntaxoftypeispresentedbelow:
type:
annotationUsage?
( typeReference
| 'readonly'? arrayType
| 'readonly'? tupleType
| functionType
| functionTypeWithReceiver
| unionType
| keyofType
| StringLiteral
)
| '(' type ')'
;
TheusageofannotationsisdiscussedinUsingAnnotations.
TypeswiththeprefixreadonlyarediscussedinReadonlyArrayTypesandReadonlyTupleTypes.
Theusageoftypesisrepresentedbytheexamplebelow:
3.3. UsingTypes 25
ArkTSSpecification,Release1.2.0
let n: number // using identifier as a predefined value type name
1
let o: Object // using identifier as a predefined class type name
2
let a: number[] // using array type
3
let t: [number, number] // using tuple type
4
let f: ()=>number // using function type
5
let u: number|string // using union type
6
let l: "xyz" // using string literal type
7
8
class C { n = 1; s = "aa"}
9
let k: keyof C // using keyof to build union type
10
Parentheses are used to specify the required type structure if the type is a combination of array, function, or union
types. Withoutparentheses,thesymbol‘|’thatconstructsauniontypehasthelowestprecedenceasrepresentedby
theexamplebelow:
// a nullable array with elements of type string:
1
let a: string[] | null
2
let s: string[] = []
3
a = s // ok
4
a = null // ok, a is nullable
5
6
// an array with elements whose types are string or null:
7
let b1: (string | null)[]
8
b1 = null // error, b1 is an array and is not nullable
9
b1 = ["aa", null] // ok
10
11
// string or array of null elements:
12
let b2: string | null[]
13
b2 = null // error, b2 - string or array of nulls - not nullable
14
b2 = [null, null] // ok
15
16
// a function type that returns string or null
17
let c: () => string | null
18
c = null // error, c is not nullable
19
c = (): string | null => { return null } // ok
20
21
// (a function type that returns string) or null
22
let d: (() => string) | null
23
d = null // ok, d is nullable
24
d = (): string => { return "hi" } // ok
25
Ifanannotationisusedinfrontoftypeinparentheses,thentheparenthesesbecomeamandatorypartoftheannotation
topreventambiguity.
let var_name1: @my_annotation() (A|B) // OK
1
let var_name2: @my_annotation (A|B) // Compile-time error
2
26 Chapter3. Types
ArkTSSpecification,Release1.2.0
### 3.4 Named Types

Named types are classes, interfaces, enumerations, aliases, type parameters, and predefined types (see Predefined
Types), exceptbuilt-inarrays. Othertypes(i.e., array, function, anduniontypes)areanonymousunlessaliased. Re-
spectivenamedtypesareintroducedbythefollowing:
• Classdeclarations(seeClasses),
• Interfacedeclarations(seeInterfaces),
• Enumerationdeclarations(seeEnumerations),
• Typealiasdeclarations(seeTypeAliasDeclaration),and
• Typeparameterdeclarations(seeTypeParameters).
Classes,interfacesandtypealiaseswithtypeparametersaregenerictypes(seeGenerics). Namedtypeswithouttype
parametersarenon-generictypes.
Typereferences(seeTypeReferences)refertonamedtypesbyspecifyingtheirtypenamesand(whereapplicable)type
argumentstobesubstitutedforthetypeparametersofanamedtype.
### 3.5 Type References

Typereferencereferstoatypebyoneofthefollowing:
• Simpleorqualified typename(seeNames),
• Typealias(seeTypeAliasDeclaration).
Typereferencethatreferstoagenericclassortoaninterfacetypeisvalidifitisavalidinstantiationofageneric. Its
typeargumentscanbeprovidedexplicitlyorimplicitlybasedondefaults.
Thesyntaxoftypereferenceispresentedbelow:
typeReference:
typeReferencePart ('.' typeReferencePart)*
;
typeReferencePart:
identifier typeArguments?
;
let map: Map<string, number> // Map<string, number> is the type reference
1
2
class A<T> {...}
3
class C<T> {
4
field1: A<T> // A<T> is a class type reference - class type reference
5
field2: A<number> // A<number> is a type reference - class type reference
6
foo (p: T) {} // T is a type reference - type parameter
7
constructor () { /* some body to init fields */ }
8
}
9
10
type MyType<T> = A<T>[]
11
(continuesonnextpage)
3.4. NamedTypes 27
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
let x: MyType<number> = [new A<number>, new A<number>]
12
// MyType<number> is a type reference - alias reference
13
// A<number> is a type reference - class type reference
14
If type reference refers to a type by a type alias (see Type Alias Declaration), then the type alias is replaced for a
non-aliasedtypeinallcaseswhendealingwithtypes. Thereplacementispotentiallyrecursive.
type T1 = Object
1
type T2 = number
2
function foo(t1: T1, t2: T2) {
3
t1 = t2 // Type compatibility test will use Object and number
4
t2 = t2 + t2 // Operator validity test will use type number not T2
5
}
6
### 3.6 Value Types

Valuetypesarepredefinedintegertypes(seeIntegerTypesandOperations),floating-pointtypes(seeFloating-Point
TypesandOperations),thebooleantype(seeTypeboolean),charactertypes(seeTypechar),anduser-definedenumer-
ationtypes(seeEnumerations). Thevaluesofsuchtypesdonotsharestatewithothervalues.
#### 3.6.1 Numeric Types

Numeric types are integer and floating-point types (see Integer Types and Operations and Floating-Point Types and
Operations).
Largertypevaluesincludeallvaluesofsmallertypes:
• double>float>long>int>short>byte
A value of a smaller type can be assigned to a variable of a larger type as a consequence (see Widening Numeric
Conversions).
Intermsofoperationsavailableforthenumerictypes(seeMultiplication,Division,Remainder,AdditiveExpressions)
westatethatnumberordoubleisthelargesttypeandlongislargerthanintandsoonrespectively.
Type bigint does not belong to this hierarchy. No implicit conversion from numeric types (see Numeric Types) to
bigintoccursinanyassignmentcontext(seeAssignment-likeContexts). ThemethodsofclassBigInt(whichisa
partofStandardLibrary)mustbeusedtocreatebigintvaluesfromnumerictypevalues.
28 Chapter3. Types
ArkTSSpecification,Release1.2.0
#### 3.6.2 Integer Types and Operations

Type CorrespondingSetofValues
byte Allsigned8-bitintegers(−27to27−1)
short Allsigned16-bitintegers(−215to215−1)
int Allsigned32-bitintegers(−231to231−1)
long Allsigned64-bitintegers(−263to263−1)
bigint Allintegerswithnolimits
ArkTSprovidesanumberofoperatorstoactonintegervaluesasdiscussedbelow.
• Comparisonoperatorsthatproduceavalueoftypeboolean:
– Numericrelationaloperators‘<’,‘<=’,‘>’,and‘>=’(seeNumericRelationalOperators);
– Numericequalityoperators‘==’and‘!=’(seeNumericEqualityOperators);
• Numericoperatorsthatproducevaluesoftypesint,long,orbigint:
– Unaryplus‘+’andminus‘-’operators(seeUnaryPlusandUnaryMinus);
– Multiplicativeoperators‘*’,‘/’,and‘%’(seeMultiplicativeExpressions);
– Additiveoperators‘+’and‘-’(seeAdditiveExpressions);
– Incrementoperator‘++’usedasprefix(seePrefixIncrement)orpostfix(seePostfixIncrement);
– Decrementoperator‘--’usedasprefix(seePrefixDecrement)orpostfix(seePostfixDecrement);
– Signedandunsignedshiftoperators‘<<’,‘>>’,and‘>>>’(seeShiftExpressions);
– Bitwisecomplementoperator‘~’(seeBitwiseComplement);
– Integerbitwiseoperators‘&’,‘^’,and‘|’(seeIntegerBitwiseOperators);
• Ternaryconditionaloperator‘?: ‘(seeTernaryConditionalExpressions);
• Stringconcatenationoperator‘+’(seeStringConcatenation)that,ifoneoperandisstringandtheotherisof
anintegertype,convertstheintegeroperandtostringwiththedecimalform,andthencreatesaconcatenation
ofthetwostringsasanewstring.
IfeitheroperandofabinaryintegeroperationexceptShiftExpressionsisoftypelongandtheotheroperandisofa
lessertype,thennumericconversion(seeWideningNumericConversions)isusedtowidenthesecondoperandfirstto
typelong. Inthiscase:
• Operationimplementationuses64-bitprecision;and
• Resultofthenumericoperatorisoftypelong.
Ifotherwiseneitheroperandisoftypelongandanyoperandisofatypeotherthanint,thennumericconversionis
usedtowidenthelatterfirsttotypeint. Inthiscase:
• Operationimplementationuses32-bitprecision;and
• Resultofthenumericoperatorisoftypeint.
Conversionsbetweenintegertypesandtypebooleanarenotallowed. However,thevalueofintegertypecanbeused
asalogicalconditioninsomecases(seeExtendedConditionalExpressions)
Theintegeroperatorscannotindicateanoverfloworanunderflow.
AnintegeroperatorcanthrowArithmeticErroriftheright-hand-sideoperandofanintegerdivisionoperator‘/’(see
Division)andanintegerremainderoperator‘%’(seeRemainder)iszero. ThesituationisdiscussedinErrorHandling.
Predefinedconstructors,methods,andconstantsforintegertypesarepartsoftheArkTSStandardLibrary.
3.6. ValueTypes 29
ArkTSSpecification,Release1.2.0
#### 3.6.3 Floating-Point Types and Operations

Type CorrespondingSetofValues
float ThesetofallIEEE754332-bitfloating-pointnumbers
number,double ThesetofallIEEE75464-bitfloating-pointnumbers
ArkTSprovidesanumberofoperatorstoactonfloating-pointtypevaluesasdiscussedbelow.
• Comparisonoperatorsthatproduceavalueoftypeboolean:
– Numericrelationaloperators‘<’,‘<=’,‘>’,and‘>=’(seeNumericRelationalOperators);
– Numericequalityoperators‘==’and‘!=’(seeNumericEqualityOperators);
• Numericoperatorsthatproducevaluesoftypefloatordouble:
– Unaryplus‘+’andminus‘-’operators(seeUnaryPlusandUnaryMinus);
– Multiplicativeoperators‘*’,‘/’,and‘%’(seeMultiplicativeExpressions);
– Additiveoperators‘+’and‘-’(seeAdditiveExpressions);
– Incrementoperator‘++’usedasprefix(seePrefixIncrement)orpostfix(seePostfixIncrement);
– Decrementoperator‘--’usedasprefix(seePrefixDecrement)orpostfix(seePostfixDecrement);
• Numericoperatorsthatproducevaluesoftypeintorlong:
– Signedandunsignedshiftoperators‘<<’,‘>>’,and‘>>>’(seeShiftExpressions);
– Bitwisecomplementoperator‘~’(seeBitwiseComplement);
– Integerbitwiseoperators‘&’,‘^’,and‘|’(seeIntegerBitwiseOperators);
• Ternaryconditionaloperator‘?: ‘(seeTernaryConditionalExpressions);
• Thestringconcatenationoperator‘+’(seeStringConcatenation)that,ifoneoperandisoftypestringandthe
otherisofafloating-pointtype,convertsthefloating-pointtypeoperandtotypestringwithavaluerepresented
inthedecimalform(withoutlossofinformation),andthencreatesaconcatenationofthetwostringsasanew
string.
Anoperationiscalledafloating-pointoperationifatleastoneoftheoperandsinabinaryoperatorisofafloating-point
type(eveniftheotheroperandisinteger),andthatisnotastringconcatenation.
Ifatleastoneoperandofthenumericoperatorisoftypedouble,thentheoperationimplementationusesthe64-bit
floating-pointarithmetic. Theresultofthenumericoperatorisavalueoftypedouble.
Iftheotheroperandisnotoftypedouble,thenthenumericconversion(seeWideningNumericConversions)isused
towidentheoperandfirsttotypedouble.
Ifneitheroperandisoftypedouble,thentheoperationimplementationistousethe32-bitfloating-pointarithmetic.
Theresultofthenumericoperatorisavalueoftypefloat.
Iftheotheroperandisnotoftypefloat,thenthenumericconversionisusedtowidentheoperatorfirsttotypefloat.
Anyfloating-pointtypevaluecanbecasttoorfromanynumerictype(seeNumericTypes).
Conversionsbetweenfloating-pointtypesandtypebooleanarenotallowed. However,thevalueoffloating-pointtype
canbeusedasalogicalconditioninsomecases(seeExtendedConditionalExpressions)
3AnymentionofIEEE754inthisSpecificationreferstothelatestrevisionof“754-2019–IEEEStandardforFloating-PointArithmetic”.
30 Chapter3. Types
ArkTSSpecification,Release1.2.0
Operatorsonfloating-pointnumbers,excepttheremainderoperator(seeRemainder),behaveincompliancewiththe
IEEE754Standard. Forexample,ArkTSrequiresthesupportofIEEE754denormalized floating-pointnumbersand
gradualunderflowwhichfacilitateprovingthedesirablepropertiesofaparticularnumericalgorithm. Floating-point
operationsdonotflushtozeroifthecalculatedresultisadenormalizednumber.
ArkTSrequiresthefloating-pointarithmetictobehaveasifthefloating-pointresultofeveryfloating-pointoperatoris
roundedtotheresultprecision. Aninexact resultisroundedtoarepresentablevaluenearesttotheinfinitelyprecise
result. ArkTSusestheroundtonearestprinciple(thedefaultroundingmodeinIEEE754),andpreferstherepresentable
valuewiththeleastsignificantbitzerooutofanytwoequallynearrepresentablevalues.
ArkTSusesroundtowardzerotoconvertafloating-pointvaluetoanintegervalue(seeNumericCastingConversions).
Inthiscaseitactsasifthenumberistruncated,andthemantissabitsarediscarded. Theresultofroundingtowardzero
isthevalueoftheformatthatisclosesttoandnogreaterinmagnitudethantheinfinitelypreciseresult.
Afloating-pointoperationwithoverflowproducesasignedinfinity.
Afloating-pointoperationwithunderflowproducesadenormalizedvalueorasignedzero.
Afloating-pointoperationwithnomathematicallydefiniteresultproducesNaN.
AllnumericoperationswithaNaNoperandresultinNaN.
Predefinedconstructors,methods,andconstantsforfloating-pointtypesarepartsoftheArkTSStandardLibrary.
#### 3.6.4 Type boolean

Typebooleanrepresentslogicalvaluestrueandfalse.
Thebooleanoperatorsareasfollows:
• Equalityoperators(seeEqualityExpressions);
• Logicalcomplementoperator‘!’(seeLogicalComplement);
• Logicaloperators‘&’,‘^’,and‘|’(seeBooleanLogicalOperators);
• Conditional-and operator ‘&&’ (see Conditional-And Expression) and conditional-or operator ‘||’ (see
Conditional-OrExpression);
• Ternaryconditionaloperator‘?: ‘(seeTernaryConditionalExpressions);
• Stringconcatenationoperator‘+’(seeStringConcatenation)thatconvertsanoperandoftypebooleantotype
string(trueorfalse),andthencreatesaconcatenationofthetwostringsasanewstring.
### 3.7 Reference Types

Referencetypescanbeofthefollowingkinds:
• Classtypes(seeTypeObjectandClasses);
• Interfacetypes(seeInterfaces);
• ArrayTypes;
• Fixed-SizeArrayTypes;
3.7. ReferenceTypes 31
ArkTSSpecification,Release1.2.0
• TupleTypes;
• FunctionTypes;
• UnionTypes;
• LiteralTypes;
• TypeAny;
• Typestring;
• Typebigint;
• Typenever;
• Typenull;
• Typeundefined;
• Typevoid;and
• TypeParameters.
### 3.8 Type Any

TypeAnyisapredefinedtypewhichisthesupertypeofalltypes. TypeAnyisapredefinednullish-type(seeNullish
Types),i.e.,asupertypeofTypevoid andTypenullinparticular.
TypeAnyhasnomethodsorfields.
### 3.9 Type Object

Type Object is a predefined class type which is the supertype (see Subtyping) of all types except Type void, Type
undefined,Typenull,NullishTypes,TypeParameters,andUnionTypesthatcontaintypeparameters. Allsubtypesof
ObjectinheritthemethodsofclassObject(seeInheritance). AllmethodsofclassObjectaredescribedinfullin
StandardLibrary.
ThemethodtoStringusedintheexamplesinthisdocumentreturnsastringrepresentationoftheobject.
ThetermobjectisusedintheSpecificationtorefertoaninstanceofanytype.
Pointerstoobjectsarecalledreferences. Multiplereferencestoanobjectarepossible.
Objectscanhavestates. Astateofanobjectthatisaclassinstanceisstoredinitsfields. Astateofanarrayortuple
objectisstoredinitselements.
If two variables of any type except Value Types contain references to the same object, and the state of that object is
modifiedinthereferenceofeithervariable,thenthestatesomodifiedcanbeseeninthereferenceoftheothervariable.
32 Chapter3. Types
ArkTSSpecification,Release1.2.0
### 3.10 Type never

Typeneverisassignabletoanytype(seeAssignability).
Typeneverhasnoinstance. Typeneverisusedasoneofthefollowing:
• Returntypeforfunctionsormethodsthatneverreturnavalue,butthrowanerrorwhencompletinganoperation.
• Type of variables that never get a value (however, an assignment statement with type never in both left-hand
andright-handsidesisvalid).
• Typeofparametersofafunctionoramethodtopreventthebodyofthatfunctionormethodfrombeingexecuted.
function foo (): never {
1
throw new Error("foo() never returns")
2
}
3
4
let x: never = foo() // x will never get a value
5
6
function bar (p: never) { // body of this
7
// function will never be executed
8
}
9
10
bar (foo()) // neither foo nor bar are executed
11
### 3.11 Type void

Typevoidisusedasareturntypetohighlightthatafunction,amethod,oralambdacancontainreturnStatements
withnoexpression,ornoreturnstatementatall:
function foo (): void {} // no return at all
1
2
class C {
3
bar(): void {
4
return // with no expression
5
}
6
}
7
8
type FunctionWithNoParametersType = () => void
9
10
let funcTypeVariable: FunctionWithNoParametersType = (): void => {}
11
Acompile-timeerroroccursif:
• Typevoidisusedastypeannotation;
• Expressionoftypevoidisusedasavalue.
Typevoidhasnoinstancebyitself. However,thatitisasupertypeoftypeundefined(seeTypeundefined)affects
theAssignabilityasfollows:
3.10. Typenever 33
ArkTSSpecification,Release1.2.0
let x: void = undefined // compile-time error - void used as type annotation
1
2
function foo (): void {}
3
console.log (foo()) // compile-time error - void used as a value
4
5
function bar1 (): void {
6
return void // compile-time error - void used as a value
7
}
8
9
function bar2 (): void {
10
return undefined // OK as undefined is a subtype of void
11
}
12
13
type aType = void | number // compile-time error - void used as type annotation
14
Typevoidcanbeusedasatypeargumentthatinstantiatesagenerictype,function,ormethodasfollows:
class A<T> {
1
f: T
2
m(): T { return this.f }
3
constructor (f: T) { this.f = f }
4
}
5
let a1 = new A<void>(undefined) // ok, as undefined is a subtype of void
6
let a2 = new A<undefined>(undefined) // ok
7
let a3 = new A<void>(void) // compile-time error: void is used as value
8
9
console.log (a1.f, a2.m()) // Output is "undefined" "undefined"
10
11
function foo<T>(p: T): T { return p }
12
13
foo<void>(undefined) // ok, it returns 'undefined' value
foo<void>(void) // compile-time error: void is used as value
14
15
type F1<T> = () => T
16
const f1: F1<void> = (): void => {}
17
const f2: F1<void> = () => {}
18
const f3: F1<void> = (): undefined => { return undefined }
19
20
// Array literals can be assigned to the array of void type in any form
21
type A1<T> = T[]
22
type A2<T> = Array<T>
23
const a1: A1<void> = [undefined]
24
const a2: A2<void> = [undefined, undefined]
25
26
let x: void[] // compile-time error - void used as type annotation
27
34 Chapter3. Types
ArkTSSpecification,Release1.2.0
### 3.12 Type undefined

Theonlyvalueoftypeundefinedistheliteralundefined(seeUndefinedLiteral).
Typeundefinedisasubtypeoftypevoid(seeTypevoid).
Usingtypeundefinedastypeannotationisnotrecommended,exceptinnullishtypes(seeNullishTypes).
Typeundefinedcanbeusedalsoastypeargumenttoinstantiateagenerictypeasfollows:
class A<T> {}
1
let a = new A<undefined>() // ok, type parameter is irrelevant
2
function foo<T>(x: T) {}
3
4
foo<undefined>(undefined) // ok
5
### 3.13 Type null

Theonlyvalueoftypenullistheliteralnull(seeNullLiteral).
Usingtypenullastypeannotationisnotrecommended,exceptinnullishtypes(seeNullishTypes).
### 3.14 Type string

Typestringvaluesareallstringliterals,e.g.,‘abc’. TypestringstoressequencesofcharactersasUnicodeUTF-16
codeunits.
Astringobjectisimmutable,thevalueofastringobjectcannotbechangedaftertheobjectiscreated. Thevalue
ofastringobjectcanbeshared.
Typestringhasdualsemantics,i.e.:
• Typestringbehaveslikeareferencetype(seeReferenceTypes)ifcreated,assigned,orpassedasanargument;
• Typestringishandledasavalue(seeValueTypes)byallstringoperations(seeStringConcatenation,Equal-
ityExpressions,andStringRelationalOperators).
Anumberofoperatorscanactonstringvaluesasfollows:
• Accessingthelengthpropertyreturnsstringlengthasinttypevalue. Stringlengthisanon-negativeinteger
number. Stringlengthissetonceatruntimeandcannotbechangedafterthat.
• Concatenationoperator‘+’(seeStringConcatenation)producesavalueoftype string. Iftheresultisnota
constant expression (see Constant Expressions), then the string concatenation operator can implicitly create a
newstringobject;
• Indexingastringvalue(seeStringIndexingExpression)returnsavalueoftypestring. Anewstringobject
canbecreatedimplicitly.
Astringvaluecancontainanycharacter,i.e.,nocharactercanbeusedtoindicatetheendofastring. Acharacterwith
thevalue‘0’isanordinarycharacterinsideastringasrepresentedbythefollowingexample:
3.12. Typeundefined 35
ArkTSSpecification,Release1.2.0
console.log("a\0b".length) // output: 3
1
Usingstringinallcasesisrecommended,althoughthenameStringalsoreferstotypestring.
### 3.15 Type bigint

ArkTShasthebuilt-inbiginttypethatallowshandlingtheoreticallyarbitrarylargeintegers. Valuesoftypebigint
can hold numbers that are larger than the maximum value of type long. Type bigint uses the arbitrary-precision
arithmetic. Valuesoftypebigintcanbecreatedfromthefollowing:
• Bigintliterals(seeBigintLiterals);or
• Numerictypevalues,byusingacalltothestandardlibraryclassBigIntmethodsorconstructors(seeStandard
Library).
Similarlytostring,biginttypehasdualsemantics:
• Ifcreated,assigned,orpassedasanargument,typebigintbehaveslikeareferencetype(seeReferenceTypes).
• Allapplicableoperationshandletypebigintasavaluetype(seeValueTypes). Theoperationsaredescribed
inIntegerTypesandOperations.
Using bigint is recommended in all cases, although the name BigInt also refers to type bigint. Using BigInt
createsnewobjectsandcallstostaticmethodsinordertoimproveTypeScriptcompatibility.
let b1: bigint = new BigInt(5) // for Typescript compatibility
1
let b2: bigint = 123n
2
### 3.16 Literal Types

LiteraltypesarealignedwithsomeArkTSliterals(seeLiterals). Theirnamesarethesameasthenamesoftheirvalues,
i.e.,literalsproper. ArkTSsupportsonlythefollowingliteraltypes:
• StringLiteralTypes,
• null,and
• undefined.
let a: "string literal" = "string literal"
1
let b: null = null
2
let c: undefined = undefined
3
4
printThem (a, b, c)
5
function printThem (p1: "string literal", p2: null, p3: undefined) {
6
console.log (p1, p2, p3)
7
}
8
Therearenooperationsforliteraltypesnullandundefined.
36 Chapter3. Types
ArkTSSpecification,Release1.2.0
#### 3.16.1 String Literal Types

Operationsonvariablesofstringliteraltypesareidenticaltotheoperationsoftheirsupertypestring(seeTypestring).
Theresultingoperationtypeisthetypespecifiedfortheoperationinthesupertype:
let s0: "string literal" = "string literal"
1
let s1: string = s0 + s0 // + for string returns string
2
### 3.17 Array Types

Arraytypeisadatastructureintendedtocompriseanynumberofsame-typeelements,includingzeroelements. ArkTS
supportsthefollowingtwopredefinedarraytypes:
• ResizableArrayTypes;and
• Fixed-SizeArrayTypesasanexperimentalfeature.
Resizablearraytypesarerecommendedformostcases. Fixed-sizearraytypescanbeusedwhereperformanceisthe
majorrequirement.
Fixed-sizearraysdifferfromresizablearraysasfollows:
• Fixed-sizearrayshavetheirlengthsetonlyoncetoachieveabetterperformance.
• Fixed-Sizearrayshavenomethodsdefined.
Note. ThetermarraytypeasusedinthisSpecificationappliestobothresizablearraytypeandfixed-sizearraytype.
Thesameholdstrueforarrayvalueandarrayinstance. Resizablearraysandfixed-sizearraysarenotassignableto
eachother.
#### 3.17.1 Resizable Array Types

Resizablearraytypeisabuilt-intypecharacterizedbythefollowing:
• Anyobjectofresizablearraytypecontainselements. Thenumberofelementsisknownasarraylength,andcan
beaccessedbyusingthelengthproperty.
• Arraylengthisanon-negativeintegernumber.
• Arraylengthcanbesetandchangedatruntime.
• Arrayelementisaccessedbyitsindex. Theindexisanintegernumberintherangefrom0toarraylengthminus
1.
• Accessinganelementbyitsindexisaconstant-timeoperation.
• Ifpassedtonon-ArkTSenvironment,anarrayisrepresentedasacontiguousmemorylocation.
• Typeofeacharrayelementisassignabletotheelementtypespecifiedinthearraydeclaration(seeAssignability).
3.17. ArrayTypes 37
ArkTSSpecification,Release1.2.0
ResizablearraytypewithelementsoftypeTcanhavethefollowingtwoformsofsyntax:
• T[],and
• Array<T>.
Thefirstformusesthefollowingsyntax:
arrayType:
type '[' ']'
;
Note. T[]andArray<T>specifyidentical,i.e.,indistinguishabletypes(seeTypeIdentity).
Twobasicoperationswitharrayelementstakeelementsoutof, andputelementsintoanarraybyusingtheoperator
‘[]’.
ThesamesyntaxcanbeusedtoworkwithIndexableTypes,someofsuchtypesarepartsofStandardLibrary.
Thenumberofelementsinanarraycanbeobtainedbyaccessingthepropertylength. Thelengthofanarraycanbe
setandchangedinruntimeusingthemethodsdefinedinStandardLibrary.
AnarraycanbecreatedbyusingArrayLiteral,ResizableArrayCreationExpressions,ortheconstructorsdefinedin
StandardLibrary.
ArkTSallowssettinganewvaluetolengthtoshrinkanarrayandprovidebetterTypeScriptcompatibility. Anerror
iscausedbythefollowingsituations:
• Thevalueisoftypenumberorotherfloating-pointtype,andthefractionalpartdiffersfrom0;
• Thevalueislessthenzero;or
• Thevalueisgreaterthenpreviouslength.
Theabovesituationscauseerrorsasfollows:
• Aruntimeerror,ifthesituationisidentifiedatruntime,i.e.,duringprogramexecution;and
• Acompile-timeerror,ifthesituationisdetectedduringcompilation.
Arrayoperationsareillustratedbelow:
let a : number[] = [0, 0, 0, 0, 0]
1
/* allocate array with 5 elements of type number */
2
a[1] = 7 /* put 7 as the 2nd element of the array, index of this element is 1 */
3
4
let y = a[4] /* get the last element of array 'a' */
let count = a.length // get the number of array elements
5
a.length = 3 // shrink array
6
y = a[2] // OK, 2 is the index of the last element now
7
y = a[3] // Will lead to runtime error - attempt to access non-existing array element
8
9
10
let b: Array<number> = a // 'b' points to the same array as 'a'
Atypealiascansetanameforanarraytype(seeTypeAliasDeclaration):
type Matrix = number[][] /* array or array of numbers */
1
AnarrayasanobjectisassignabletoavariableoftypeObject:
let a: number[] = [1, 2, 3]
1
let o: Object = a
2
38 Chapter3. Types
ArkTSSpecification,Release1.2.0
#### 3.17.2 Readonly Array Types

Readonlyarraytypeisimmutable,i.e.:
• Lengthofavariableofareadonlyarraytypecannotbechanged;
• Elementsofareadonlyarraytypecannotbemodifiedaftertheinitialassignmentdirectlynorthroughafunction
ormethodcall.
Otherwise,acompile-timeerroroccurs.
let x: readonly number [] = [1, 2, 3]
1
x[0] = 42 // compile-time error as array itself is readonly
2
ReadonlyarraytypewithelementsoftypeTcanhavethefollowingtwosyntaxforms:
• readonly T[],and
• ReadonlyArray<T>.
Bothformsspecifyidentical(indistinguishable)types(seeTypeIdentity).
Note. Inarraysofarrays,allarraysarereadonly.
### 3.18 Tuple Types

Tupletypeisareferencetypecreatedasafixedsetofothertypes.
Thesyntaxoftupletypeispresentedbelow:
tupleType:
'[' (type (',' type)* ','?)? ']'
;
Thevalueofatupletypeisagroupofvaluesoftypesthatcomprisethetupletype. Thenumberofvaluesinthegroup
equalsthenumberoftypesinatupletypedeclaration. Theorderoftypesinatupletypedeclarationspecifiesthetype
ofthecorrespondingvalueinthegroup.
It implies that each element of a tuple has its own type. The operator ‘[]’ (square brackets) is used to access the
elementsofatupleinamannersimilartoaccessingtheelementsofanarray.
Anindexexpressionmustbeofintegertype. Theindexofthefirsttupleelementis0. Onlyconstantexpressionscan
beusedastheindexprovidingaccesstotupleelements:
let tuple: [number, number, string, boolean, Object] =
1
[ 6, 7, "abc", true, 42]
2
tuple[0] = 42
3
4
console.log (tuple[0], tuple[4]) // `42 42` be printed
AtupledoesnothavelengthpropertysothelegalTypeScriptcodelikebelowissuescompile-timeerrorinArkTS:
3.18. TupleTypes 39
ArkTSSpecification,Release1.2.0
let tuple : [number, string] = [1, "" ]
1
for (let index = 0; index < tuple.length; index++ ) { // compile-time error
2
3
// no 'length' property
let element: Object = tuple[index]
4
// do something with the element
5
}
6
Anytupletypeisassignable(seeAssignability)toclassObject(seeTypeObject).
Anemptytupleisacornercase. ItisonlyaddedtosupportTypeScriptcompatibility:
let empty: [] = [] // empty tuple with no elements in it
1
#### 3.18.1 Readonly Tuple Types

Ifantupletypehastheprefixreadonly,thenitselementscannotbemodifiedaftertheinitialassignmentdirectlyor
throughafunctionormethodcall. Otherwise,acompile-timeerroroccursasfollows:
let x: readonly [number, string] = [1, "abc"]
1
x[0] = 42 // compile-time error as tuple itself is readonly
2
### 3.19 Function Types

Functiontypecanbeusedtoexpresstheexpectedsignatureofafunction. Afunctiontypeconsistsofthefollowing:
• Optionaltypeparameters;
• Listofparameters(whichcanbeempty);
• Optionalreturntype.
Thesyntaxoffunctiontypeisasfollows:
functionType:
'(' ftParameterList? ')' ftReturnType
;
ftParameterList:
ftParameter (',' ftParameter)* (',' ftRestParameter)?
| ftRestParameter
;
ftParameter:
identifier ('?')? ':' type
;
ftRestParameter:
(continuesonnextpage)
40 Chapter3. Types
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
'...' ftParameter
;
ftReturnType:
'=>' type
;
TherestparameterisdescribedinRestParameter.
let binaryOp: (x: number, y: number) => number
1
function evaluate(f: (x: number, y: number) => number) { }
2
Atypealiascansetanameforafunctiontype(seeTypeAliasDeclaration):
type BinaryOp = (x: number, y: number) => number
1
let op: BinaryOp
2
Ifafunctiontypehasthe‘?’markforaparametername,thenthisparameterandallparametersthatfollow(ifany)are
optional. Otherwise, acompile-timeerroroccurs. Theactualtypeoftheparameteristhenaunionoftheparameter
typeandtypeundefined. Thisparameterhasnodefaultvalue.
type FuncTypeWithOptionalParameters = (x?: number, y?: string) => void
1
let foo: FuncTypeWithOptionalParameters
2
= ():void => {} // OK: as arguments are just ignored
3
foo = (p: number):void => {} // CTE as call with zero arguments is invalid
4
foo = (p?: number):void => {} // OK: as call with zero or one argument is valid
5
foo = (p1: number, p2?: string):void => {} // Compile-time error: as call with zero␣
6
arguments is invalid
˓→
foo = (p1?: number, p2?: string):void => {} // OK
7
8
foo()
9
foo(undefined)
10
foo(undefined, undefined)
11
foo(42)
12
foo(42, undefined)
13
foo(42, "a string")
14
15
type IncorrectFuncTypeWithOptionalParameters = (x?: number, y: string) => void
16
// compile-time error: no mandatory parameter can follow an optional parameter
17
18
function bar (
19
p1?: number,
20
p2: number|undefined
21
) {
22
p1 = p2 // OK
23
p2 = p1 // OK
24
// Types of p1 and p2 are identical
25
}
26
MoredetailsonfunctiontypesassignabilityareprovidedinSubtypingforFunctionTypes.
3.19. FunctionTypes 41
ArkTSSpecification,Release1.2.0
#### 3.19.1 Type Function

TypeFunctionisapredefinedtypethatisadirectsuperinterfaceofanyfunctiontype.
A value of type Function cannot be called directly. A developer must use the unsafeCall method instead. This
methodcheckstheargumentsoftype Function, andcallstheunderlyingfunctionvalueifthenumberandtypesof
theargumentsarevalid.
function foo(n: number) {}
1
2
let f: Function = foo
3
4
f(1) // compile-time error: cannot be called
5
6
f.unsafeCall(3.14) // correct call and execution
7
f.unsafeCall() // runtime error: wrong number of arguments
8
AnotherimportantpropertyoftypeFunctionisname. Itisastringthatcontainsthenameassociatedwiththefunction
objectinthefollowingway:
• Ifafunctionoramethodisassignedtoafunctionobject,thentheassociatednameisthatofthefunctionorof
themethod;
• Ifalambdaisassignedtoavariableof Functiontype,thentheassociatednameisthatofthevariable;
• Otherwise,thestringisempty.
function print_name (f: Function) {
1
console.log (f.name)
2
}
3
4
function foo() {}
5
print_name (foo) // output: "foo"
6
7
class A {
8
static sm() {}
9
m() {}
10
}
11
print_name (A.sm) // output: "sm"
12
print_name (new A().m) // output: "m"
13
14
let x: Function = (): void => {}
15
print_name (x) // output: "x"
16
17
let y = x
18
print_name (y) // output: "x"
19
20
print_name (():void=>{}) // output: ""
21
ThedeclarationsoftheunsafeCallmethod,nameproperty,andallothermethodsandpropertiesoftypeFunction
areincludedintheArkTSStandardLibrary.
42 Chapter3. Types
ArkTSSpecification,Release1.2.0
### 3.20 Union Types

Uniontypeisareferencetypecreatedasacombinationofothertypes.
Thesyntaxofuniontypeisasfollows:
unionType:
type ('|' type)*
;
Thevaluesofauniontypearevalidvaluesofalltypestheunioniscreatedfrom.
Acompile-timeerroroccursifthetypeintheright-handsideofauniontypedeclarationleadstoacircularreference.
Typicalusageexamplesofuniontypesarerepresentedbelow:
type OperationResult = "Done" | "Not done"
1
function do_action(): OperationResult {
2
if (someCondition) {
3
return "Done"
4
} else {
5
return "Not done"
6
}
7
}
8
9
class Cat {
10
// ...
11
}
12
class Dog {
13
// ...
14
}
15
class Frog {
16
// ...
17
}
18
type Animal = Cat | Dog | Frog | number
19
// Cat, Dog, and Frog are some types (class type or interface type)
20
21
let animal: Animal = new Cat()
22
animal = new Frog()
23
animal = 42
24
// One may assign the variable of the union type with any valid value
25
26
enum StringEnum {One = "One", Two = "Two"}
27
28
type Union1 = string | StringEnum // OK, will be reduced during normalization
29
Valuesofparticulartypescanbereceivedfromaunionbyusingdifferentmechanismsasfollows:
class Cat { sleep () {}; meow () {} }
1
class Dog { sleep () {}; bark () {} }
2
class Frog { sleep () {}; leap () {} }
3
4
type Animal = Cat | Dog | Frog
5
6
let animal: Animal = new Cat()
7
(continuesonnextpage)
3.20. UnionTypes 43
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
if (animal instanceof Frog) {
8
// animal is of type Frog here, conversion can be used:
9
let frog: Frog = animal as Frog
10
frog.leap()
11
}
12
13
animal.sleep () // Any animal can sleep
14
Predefinedtypesarerepresentedbythefollowingexample:
type Predefined = number | boolean
1
let p: Predefined = 7
2
if (p instanceof number) {
3
4
// type of 'p' is number here
}
5
Literaltypesarerepresentedbythefollowingexample:
type BMW_ModelCode = "325" | "530" | "735"
1
let car_code: BMW_ModelCode = "325"
2
if (car_code == "325"){
3
car_code = "530"
4
} else if (car_code == "530"){
5
car_code = "735"
6
} else {
7
// pension :-)
8
}
9
Note. Acompile-timeerroroccursifanexpressionofauniontypeiscomparedtoaliteralvalueoraconstantthatdoes
notbelongtothevaluesoftheuniontype:
type BMW_ModelCode = "325" | "530" | "735"
1
let car_code: BMW_ModelCode = "325"
2
if (car_code == "234"){ ... }
3
/*
4
compile-time error as "234" does not belong to
5
values of literal type BMW_ModelCode
6
*/
7
8
function model_code_test (code: string) {
9
if (car_code == code) { ... }
10
// This test is to be resolved during program execution
11
}
12
44 Chapter3. Types
ArkTSSpecification,Release1.2.0
#### 3.20.1 Union Types Normalization

Union types normalization allows minimizing the number of types within a union type, while keeping type safety.
Sometypescanalsobereplacedformoregeneraltypes.
UniontypeT1 |... |TN ,whereN>1,canbeformallyreducedtotypeU1 |... |UM ,whereM<=N,oreventoanon-union
typeV.InthislattercaseV canbeapredefinedvaluetypeoraliteraltype.
Thenormalizationprocesspresumesthatthefollowingstepsareperformedoneafteranother:
1. Allnesteduniontypesarelinearized.
2. Alltypealiases(ifanyandexceptrecursiveones)arerecursivelyreplacedfornon-aliastypes.
3. Identicaltypeswithinauniontypearereplacedforasingletypewithaccounttothereadonlytypeflagpriority.
4. IfatleastonetypeinaunionisAny,thenallothertypesareremoved.
5. Ifpositionedamonguniontypes,typeneverisremoved.
6. Ifonetypeinaunionisstring,thenallstringliteraltypes(ifany)areremoved.
Thisprocedureisperformedrecursivelyuntilnoneoftheabovestepscancanbeperformedagain.
Thenormalizationprocessresultsinanormalizeduniontype. Theprocessisrepresentedbytheexamplesbelow:
( T1 | T2) | (T3 | T4) // normalized as T1 | T2 | T3 | T4. Linearization
1
2
type A = A[] | string // No changes. Recursive type alias is kept
3
4
type B = number
5
type C = string
6
type D = B | C // normalized as number | string. Type aliases are unfolded
7
8
number | number // normalized as number. Identical types elimination
9
10
(number[]) | (readonly number[]) // normalized as readonly number[]. Readonly version␣
11
wins
˓→
12
"1" | string | number // normalized as string | number. Literal type value belongs to␣
13
another type values
˓→
14
class Base {}
15
class Derived extends Base {}
16
Base | Derived // normalized as Base | Derived (no change)
17
TheArkTScompilerappliesnormalizationwhileprocessinguniontypesandhandlingtypeinferenceforarrayliterals
(seeArrayTypeInferencefromTypesofElements).
#### 3.20.2 Access to Common Union Members

WhereuisavariableofuniontypeT1 |... |TN ,ArkTSsupportsaccesstoacommonmemberof u.mifthefollowing
conditionsarefulfilled:
• EachTi isaninterfaceorclasstype;
• EachTi hasanon-staticmemberwiththenamem;and
3.20. UnionTypes 45
ArkTSSpecification,Release1.2.0
• ForanyTi ,misoneofthefollowing:
– Methodoraccessorwithanequalsignature;or
– Same-typefield.
Otherwise,acompile-timeerroroccursasfollows:
class A {
1
n = 1
2
s = "aa"
3
foo() {}
4
goo(n: number) {}
5
static foo () {}
6
}
7
class B {
8
n = 2
9
s = 3.14
10
foo() {}
11
goo() {}
12
static foo () {}
13
}
14
15
let u: A | B = new A
16
17
let x = u.n // ok, common field
18
u.foo() // ok, common method
19
20
console.log(u.s) // compile-time error as field types differ
21
u.goo() // compile-time error as signatures differ
22
23
type AB = A | B
24
AB.foo() // compile-time error as foo() is a static method
25
Acompile-timeerroroccursifinsomeTi thenamemisoverloaded(seeOverloading):
class C {
1
overload foo { foo1, foo2 }
2
foo1(a: number): void {}
3
foo2(a: string): void {}
4
}
5
class D {
6
foo(a: number): void {}
7
foo2(a: string): void {}
8
}
9
10
function test(x: C | D) {
11
12
x.foo() // compile-time error, as 'foo' in C is the overload alias
13
x.foo2("aa") // ok, as 'foo2' in both C and D is a method
}
14
46 Chapter3. Types
ArkTSSpecification,Release1.2.0
#### 3.20.3 Keyof Types

Keyoftypeisaspecialformofauniontypethatisbuiltbyusingthekeywordkeyof. Thekeywordkeyofisapplied
toaclassoraninterfacetype(seeClassesandInterfaces). Theresultantnewtypeisaunionofnames(asstringliteral
types)ofallaccessiblemembers(seeAccessible)oftheclassortheinterfacetype.
Thesyntaxof keyoftypeispresentedbelow:
keyofType:
'keyof' typeReference
;
Acompile-timeerroroccursif typeReferenceisneitheraclassnoraninterfacetype. Thesemanticsoftypekeyof
isrepresentedbytheexamplebelow:
class A {
1
field: number
2
method() {}
3
}
4
type KeysOfA = keyof A // "field" | "method"
5
let a_keys: KeysOfA = "field" // OK
6
a_keys = "any string different from field or method"
7
// Compile-time error: invalid value for the type KeysOfA
8
Ifaclassoraninterfaceisempty,thenitstypekeyofisequivalenttotypenever:
class A {} // Empty class
1
type KeysOfA = keyof A // never
2
### 3.21 Nullish Types

ArkTShasnullishtypesthatareinfactaspecificformofuniontypes(seeUnionTypes).
T | nullorT | undefinedorT | undefined | nullcanbeusedasthetypetospecifyanullishversionoftype
T.
AllpredefinedtypesexceptTypeAny,andalluser-definedtypesarenon-nullishtypes. Non-nullishtypescannothave
anullorundefinedvalueatruntime.
AvariabledeclaredtohavetypeT | nullcanholdthevaluesoftypeTanditsderivedtypes,orthevaluenull. Such
atypeiscalledanullabletype.
A variable declared to have type T | undefined can hold the values of type T and its derived types, or the value
undefined.
A variable declared to have type T | null | undefined can hold values of type T and its derived types, and the
valuesundefinedornull.
Nullishtypeisareferencetype(seeUnionTypes). Areferencethatisnullorundefinediscalledanullishvalue.
An operation that is safe with no regard to the presence or absence of nullish values (e.g., re-assigning one nullable
valuetoanother)canbeused‘asis’fornullishtypes.
Thefollowingnullish-safeoptionsexistfordealingwithnullishtypeT:
3.21. NullishTypes 47
ArkTSSpecification,Release1.2.0
• Usingsafeoperations:
– Safemethodcall(seeMethodCallExpressionfordetails);
– Safefieldaccessexpression(seeFieldAccessExpressionfordetails);
– Safeindexingexpression(seeIndexingExpressionsfordetails);
– Safefunctioncall(seeFunctionCallExpressionfordetails);
• ConvertingfromT | nullorT | undefinedtoT:
– CastExpression;
– Ensure-not-nullishexpression(seeEnsure-Not-NullishExpressionfordetails);
• Supplyingavaluetobeusedifanullishvalueispresent:
– Nullish-coalescingexpression(seeNullish-CoalescingExpressionfordetails).
Note. NullishtypesarenotcompatiblewithtypeObject:
function nullish (
1
o: Object, nullish1: null, nullish2: undefined, nullish3: null|undefined,
2
nullish4: AnyClassOrInterfaceType|null|undefined
3
) {
4
5
o = nullish1 /* compile-time error - type 'null' is not compatible with
Object */
6
7
o = nullish2 /* compile-time error - type 'undefined' is not compatible
with Object */
8
9
o = nullish3 /* compile-time error - type 'null|undefined' is not
compatible with Object */
10
o = nullish4 /* compile-time error - type
11
12
'AnyClassOrInterfaceType|null|undefined' is not
compatible with Object */
13
}
14
### 3.22 Default Values for Types

Note. ThisArkTSfeatureisexperimental.
So-calleddefaultvaluesareusedbythefollowingtypesforvariablesthatrequirenoexplicitinitialization(seeVariable
Declarations):
• ValueTypes;
• Typeundefinedandallitssupertypes
Allothertypes,includingreferencetypes,enumerationtypes,andtypeparametershavenodefaultvalues.
Defaultvaluesofvaluetypesareasfollows:
48 Chapter3. Types
ArkTSSpecification,Release1.2.0
DataType DefaultValue
number 0asnumber
byte 0asbyte
short 0asshort
int 0asint
long 0aslong
float +0.0asfloat
double +0.0asdouble
char u0000
boolean false
Valueundefinedisthedefaultvalueofeachtypetowhichthisvaluecanbeassigned.
class A {
1
f1: string|undefined
2
f2?: boolean
3
}
4
let a = new A()
5
console.log (a.f1, a.f2)
6
// Output: undefined, undefined
7
3.22. DefaultValuesforTypes 49
ArkTSSpecification,Release1.2.0
50 Chapter3. Types
CHAPTER
FOUR
NAMES, DECLARATIONS AND SCOPES
Thischapterintroducesthefollowingthreemutually-relatednotions:
• Names,
• Declarations,and
• Scopes.
EachentityinanArkTSprogram—avariable,aconstant,aclass,atype,afunction,amethod,etc.—isintroducedvia
adeclaration. Anentitydeclarationdefinesanameoftheentity. Thenameisusedtorefertotheentityfurtherinthe
programtext. Thedeclarationbindstheentitynamewiththescope(seeScopes). Thescopeaffectstheaccessibilityof
anewentity,andhowitcanbereferredtobyitsqualifiedorsimple(unqualified)name.
### 4.1 Names

Anameisasequenceofoneormoreidentifiers. Anameallowsreferringtoanydeclaredentity. Namescanhavetwo
syntacticalforms:
• Simplenamethatconsistsofasingleidentifier;
• Qualifiednamethatconsistsofasequenceofidentifierswiththetoken‘.’asseparator.
Bothsituationsarecoveredbythebelowsyntaxrule:
qualifiedName:
identifier ('.' identifier )*
;
In a qualified name N.x (where N is a simple name, and x is an identifier that can follow a sequence of identifiers
separatedwith‘.’tokens),N cannamethefollowing:
• Nameofamodule(seeModulesandNamespaces)thatisintroducedasaresultof import * as N(seeBind
AllwithQualifiedAccess)withxtonametheexportedentity;
• Aclassorinterfacetype(seeClasses,Interfaces)withxtonameitsstaticmember;
• Aclassorinterfacetypevariablewithxtonameitsinstancemember.
51
ArkTSSpecification,Release1.2.0
### 4.2 Declarations

Adeclarationintroducesanamedentityinanappropriatedeclarationscope(seeScopes),see
• TypeDeclarations;
• VariableandConstantDeclarations;
• FunctionDeclarations;
• Classes;
• Interfaces;
• Enumerations;
• LocalDeclarations;
• Top-LevelDeclarations;
• OverloadDeclarations;
• Annotations;
• AmbientDeclarations.
Eachdeclarationinthedeclarationscopemustbedistinguishable. Declarationsaredistinguishableiftheyhavedifferent
names.
Distinguishabledeclarationsarerepresentedbytheexamplesbelow:
const PI = 3.14
1
const pi = 3
2
function Pi() {}
3
type IP = number[]
4
class A {
5
static method() {}
6
method() {}
7
field: number = PI
8
static field: number = PI + pi
9
}
10
Acompile-timeerroroccursifadeclarationisnotdistinguishable:
// compile-time error: The constant and the function have the same name.
1
const PI = 3.14
2
function PI() { return 3.14 }
3
4
// compile-time error: The type and the variable have the same name.
5
class Person {}
6
let Person: Person
7
8
// compile-time error: The field and the method have the same name.
9
class C {
10
counter: number
11
counter(): number {
12
return this.counter
13
}
14
}
15
16
(continuesonnextpage)
52 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
/* compile-time error: Name of the declaration clashes with the predefined
17
type or standard library entity name. */
18
let number: number = 1
19
let String = true
20
function Record () {}
21
interface Object {}
22
let Array = 42
23
24
25
/* compile-time error: ambient and non-ambient declarations refer to the
26
same entity in a single module
27
*/
28
declare function foo()
29
function foo() {}
30
### 4.3 Scopes

Differententitydeclarationsintroducenewnamesindifferentscopes. Scopeistheregionofprogramtextwherean
entity is declared, along with other regions it can be used in. The following entities are always referred to by their
qualifiednamesonly:
• Classandinterfacemembers(bothstaticandinstanceones);
• Entitiesimportedviaqualifiedimport;and
• Entitiesdeclaredinnamespaces(seeNamespaceDeclarations).
Otherentitiesarereferredtobytheirsimple(unqualified)names.
Entitieswithinthescopeareaccessible(seeAccessible).
Thescopelevelofanentitydependsonthecontexttheentityisdeclaredin:
• Modulelevelscopeisapplicabletomodulesonly. Constantsandvariablesareaccessible(seeAccessible)from
theirrespectivepointsofdeclarationtotheendofthemodule. Otherentitiesareaccessiblethroughtheentire
scopelevel. Ifexported,anamecanbeaccessedinothermodules.
• Namespacelevelscopeisapplicabletonamespacesonly. Constantsandvariablesareaccessible(seeAccessible)
fromtheirrespectivepointsofdeclarationtotheendofthenamespaceincludingallembeddednamespaces. Other
entitiesareaccessiblethroughtheentirenamespacescopelevelincludingembeddednamespaces. Ifexported,a
namecanbeaccessedoutsidethenamespacewithmandatorynamespacenamequalification.
• A name declared inside a class (class level scope) is accessible (see Accessible) in the class and sometimes,
dependingontheaccessmodifier(seeAccessModifiers),outsidetheclass,orbymeansofaderivedclass.
Accesstonamesinsidetheclassisqualifiedwithoneofthefollowing:
– Keywordsthisorsuper;
– Classinstanceexpressionforthenamesofinstanceentities;or
– Nameoftheclassforstaticentities.
Outsideaccessisqualifiedwithoneofthefollowing:
4.3. Scopes 53
ArkTSSpecification,Release1.2.0
– Theexpressionthevaluestores;
– Areferencetotheclassinstanceforthenamesofinstanceentities;or
– Nameoftheclassforstaticentities.
ArkTSsupportsusingthesameidentifierasnamesofastaticentityandofaninstanceentity. Thetwonamesare
distinguishablebythecontext,whichiseitheranameofaclassforstaticentitiesoranexpressionthatdenotes
aninstance.
• Anamedeclaredinsideaninterface(interfacelevelscope)isaccessible(seeAccessible)insideandoutsidethat
interface(defaultpublic).
• Thescopeofatypeparameternameinaclassorinterfacedeclarationisthatentiredeclaration,excludingstatic
memberdeclarations.
• Thescopeofatypeparameternameinafunctiondeclarationisthatentiredeclaration(functiontypeparameter
scope).
• Thescopeofanamedeclaredinsidethebodyofafunctionoramethoddeclarationisthebodyofthatdeclaration
fromthepointofdeclarationanduptotheendofthebody(methodorfunctionscope). Thisscopeisalsoapplied
tofunctionormethodparameternames.
• Thescopeofanamedeclaredinsideablockisthebodyoftheblockfromthepointofthenamedeclarationand
uptotheendoftheblock(blockscope).
function foo() {
1
let x = y // compile-time error - y is not accessible yet
2
let y = 1
3
}
4
Scopesoftwonamescanoverlap(e.g.,whenstatementsarenested). Ifscopesoftwonamesoverlap,then:
• Theinnermostdeclarationtakesprecedence;and
• Accesstotheouternameisnotpossible.
Class,interface,andenummemberscanonlybeaccessedbyapplyingthedotoperator‘.’toaninstance. Accessing
themotherwiseisnotpossible.
### 4.4 Accessible

Entityisconsideredaccessibleifitbelongstothecurrentscope(seeScopes)andmeansthatitsnamecanbeusedfor
differentpurposesasfollows:
• Typenameisusedtodeclarevariables,constants,parameters,classfields,orinterfaceproperties;
• Functionormethodnameisusedtocallthefunctionormethod;
• Variablenameisusedtoreadorchangethevalueofthevariable;
• Name of a module introduced as a result of import with Bind All with Qualified Access (see Bind All with
QualifiedAccess)isusedtodealwithexportedentities.
54 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
### 4.5 Type Declarations

Aninterfacedeclaration(seeInterfaces),aclassdeclaration(seeClasses),anenumdeclaration(seeEnumerations),or
atypealias(seeTypeAliasDeclaration)aretypedeclarations.
Thesyntaxoftypedeclarationispresentedbelow:
typeDeclaration:
classDeclaration
| interfaceDeclaration
| enumDeclaration
| typeAlias
;
#### 4.5.1 Type Alias Declaration

Typealiasesenableusingmeaningfulandconcisenotationsbyprovidingthefollowing:
• Namesforanonymoustypes(array,function,anduniontypes);or
• Alternativenamesforexistingtypes.
Scopesoftypealiasesaremoduleornamespacelevelscopes. Namesofalltypealiasesmustfollowtheuniqueness
rulesofDeclarationsinthecurrentcontext.
Thesyntaxoftypealiasispresentedbelow:
typeAlias:
'type' identifier typeParameters? '=' type
;
Meaningfulnamescanbeprovidedforanonymoustypesasfollows:
type Matrix = number[][]
1
type Handler = (s: string, no: number) => string
2
type Predicate<T> = (x: T) => boolean
3
type NullableNumber = number | null
4
Iftheexistingtypenameistoolong,thenashorternewnamecanbeintroducedbyusingtypealias(particularlyfora
generictype).
type Dictionary = Map<string, string>
1
type MapOfString<T> = Map<T, string>
2
Atypealiasactsasanewnameonly. Itneitherchangestheoriginaltypemeaningnorintroducesanewtype.
type Vector = number[]
1
function max(x: Vector): number {
2
let m = x[0]
3
for (let v of x)
4
if (v > m) m = v
5
return m
6
(continuesonnextpage)
4.5. TypeDeclarations 55
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
7
8
let x: Vector = [2, 3, 1]
9
console.log(max(x)) // output: 3
10
Typealiasescanberecursivelyreferencedinsidetheright-handsideofatypealiasdeclaration.
Inatypealiasdefinedastype A = something,Acanbeusedrecursivelyifitisoneofthefollowing:
• Arrayelementtype: type A = A[];or
• Typeargumentofagenerictype: type A = C<A>.
type A = A[] // ok, used as element type
1
2
class C<T> { /*body*/}
3
type B = C<B> // ok, used as a type argument
4
5
type D = string | Array<D> // ok
6
Anyotherusecausesacompile-timeerror,becausethecompilerdoesnothaveenoughinformationaboutthedefined
alias:
type E = E // compile-time error
1
type F = string | E // compile-time error
2
Thesamerulesapplytoagenerictypealiasdefinedastype A<T> = something:
type A<T> = Array<A<T>> // ok, A<T> is used as a type argument
1
type A<T> = string | Array<A<T>> // ok
2
3
type A<T> = A<T> // compile-time error
4
Acompile-timeerroroccursifagenerictypealiasisusedwithoutatypeargument:
type A<T> = Array<A> // compile-time error
1
Note. ThereisnorestrictiononusingatypeparameterT intherightsideofatypealiasdeclaration. Thefollowing
codeisvalid:
type NodeValue<T> = T | Array<T> | Array<NodeValue<T>>;
1
### 4.6 Variable and Constant Declarations

#### 4.6.1 Variable Declarations

Anon-ambientvariabledeclarationintroducesanewvariablewhichisinfactanamedstoragelocation. Adeclared
variable must be assigned an initial value before the first usage. The initial value is assigned either as a part of the
declarationorinvariousformsviainitialization.
Thesyntaxofvariabledeclarationsispresentedbelow:
56 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
variableDeclarations:
'let' variableDeclarationList
;
variableDeclarationList:
variableDeclaration (',' variableDeclaration)*
;
variableDeclaration:
identifier ':' type initializer?
| identifier initializer
;
initializer:
'=' expression
;
Whenavariableisintroducedbyavariabledeclaration,typeTofthevariableisdeterminedasfollows:
• Tisthetypespecifiedinatypeannotation(ifany)ofthedeclaration.
– If the declaration also has an initializer, then the initializer expression type must be assignable to T (see
AssignabilitywithInitializer).
• If no type annotation is available, then T is inferred from the initializer expression (see Type Inference from
Initializer).
Anambientvariabledeclarationmusthavetypebuthasnoinitializer. Otherwise,acompile-timeerroroccurs.
let a: number // ok
1
2
let b = 1 // ok, type 'int' is inferred
let c: number = 6, d = 1, e = "hello" // ok
3
4
5
// ok, type of lambda and type of 'f' can be inferred
let f = (p: number) => b + p
6
let x // compile-time error -- either type or initializer
7
Everyvariableinaprogrammusthaveaninitialvaluebeforeitcanbeused:
• Iftheinitializerofavariableisspecifiedexplicitly,thenitsexecutionproducestheinitialvalueforthisvariable.
• Otherwise,thefollowingsituationsarepossible:
– IfthetypeofavariableisT,andThasadefaultvalue(seeDefaultValuesforTypes),thenthevariableis
initializedwiththedefaultvalue.
– Ifavariablehasnodefaultvalue,thenitsvaluemustbesetbytheSimpleAssignmentOperatorbeforeany
useofthevariable.
Invalidinitializationisrepresentedintheexamplebelow:
let a = b // compile-time error: circular dependency
1
let b = a
2
4.6. VariableandConstantDeclarations 57
ArkTSSpecification,Release1.2.0
#### 4.6.2 Constant Declarations

Aconstantdeclarationintroducesanamedvariablewithamandatoryexplicitvalue. Thevalueofaconstantcannot
bechangedbyanassignmentexpression(seeAssignment). Iftheconstantisanobjectorarray, thenobjectfieldsor
arrayelementscanbemodified.
Thesyntaxofconstantdeclarationsispresentedbelow:
constantDeclarations:
'const' constantDeclarationList
;
constantDeclarationList:
constantDeclaration (',' constantDeclaration)*
;
constantDeclaration:
identifier (':' type)? initializer
;
ThetypeTofaconstantdeclarationisdeterminedasfollows:
• If Tisthetypespecifiedinatypeannotation(ifany)ofthedeclaration,thentheinitializerexpressionmustbe
assignabletoT(seeAssignabilitywithInitializer).
• If no type annotation is available, then T is inferred from the initializer expression (see Type Inference from
Initializer).
const a: number = 1 // ok
1
const b = 1 // ok, int type is inferred
2
const c: number = 1, d = 2, e = "hello" // ok
3
const x // compile-time error -- initializer is mandatory
4
const y: number // compile-time error -- initializer is mandatory
5
#### 4.6.3 Assignability with Initializer

IfavariableorconstantdeclarationcontainstypeannotationTandinitializerexpressionE,thenthetypeofEmustbe
assignabletoT(seeAssignability).
#### 4.6.4 Type Inference from Initializer

Thetypeofadeclarationthatcontainsnoexplicittypeannotationisinferredfromtheinitializerexpressionasfollows:
• Inavariabledeclaration(notinaconstantdeclaration,though),iftheinitializerexpressionisofaliteraltype,then
theliteraltypeisreplacedforitssupertype,ifany(seeSubtypingforLiteralTypes). Iftheinitializerexpression
isofauniontypethatcontainsliteraltypes,theneachliteraltypeisreplacedforitssupertype(seeSubtypingfor
LiteralTypes),andthennormalized(seeUnionTypesNormalization).
• Otherwise,thetypeofadeclarationisinferredfromtheinitializerexpression.
58 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
Ifthetypeoftheinitializerexpressioncannotbeinferred,thenacompile-timeerroroccurs(seeObjectLiteral):
1
let a = null // type of 'a' is null
2
let aa = undefined // type of 'aa' is undefined
3
let arr = [null, undefined] // type of 'arr' is (null | undefined)[]
4
let cond: boolean = /*some initialization*/
5
6
7
let b = cond ? 1 : 2 // type of 'b' is int
8
let c = cond ? 3 : 3.14 // type of 'c' is double
9
let d = cond ? "one" : "two" // type of 'd' is string
10
let e = cond ? 1 : "one" // type of 'e' is int | string
11
12
const bb = cond ? 1 : 2 // type of 'bb' is int
13
const cc = cond ? 3 : 3.14 // type of 'cc' is double
14
const dd = cond ? "one" : "two" // type of 'dd' is "one" | "two"
15
const ee = cond ? 1 : "one" // type of 'ee' is int | "one"
16
let f = {name: "aa"} // compile-time error: type unknown
17
18
declare let x1 = 1 // compile-time error: ambient variable cannot have initializer
19
20
declare const x2 = 1 // type of 'x2' is int
21
let x3 = 1 // type of 'x3' is int
22
const x4 = 1 // type of 'x4' is int
23
declare let s1 = "1" // compile-time error: ambient variable cannot have initializer
24
25
declare const s2 = "1" // type of 's2' is "1"
26
let s3 = "1" // type of 's3' is string
27
const s4 = "1" // type of 's4' is "1"
### 4.7 Function Declarations

Functiondeclarationsspecifynames,signatures,andbodieswhenintroducingnamedfunctions. Anoptionalfunction
bodyisablock(seeBlock).
Thesyntaxoffunctiondeclarationsispresentedbelow:
functionDeclaration:
modifiers? 'function' identifier
typeParameters? signature block?
;
modifiers:
'native' | 'async'
;
Functionsmustbedeclaredonthetoplevel(seeTop-LevelStatements).
Ifafunctionisdeclaredgeneric(seeGenerics),thenitstypeparametersmustbespecified.
4.7. FunctionDeclarations 59
ArkTSSpecification,Release1.2.0
Themodifiernativeindicatesthatthefunctionisanativefunction(seeNativeFunctionsinExperimentalFeatures).
Ifanativefunctionhasabody,thenacompile-timeerroroccurs.
FunctionswiththemodifierasyncarediscussedinAsyncFunctions.
#### 4.7.1 Signatures

Asignaturedefinesparametersandthereturntype(seeReturnType)ofafunction,method,orconstructor.
Thesyntaxofsignatureispresentedbelow:
signature:
'(' parameterList? ')' returnType?
;
#### 4.7.2 Parameter List

A signature may contain a parameter list that specifies an identifier of each parameter name, and the type of each
parameter. Thetypeofeachparametermustbedefinedexplicitly. Iftheparameterlistisomitted,thenthefunctionor
themethodhasnoparameters.
Thesyntaxofparameterlistispresentedbelow:
parameterList:
parameter (',' parameter)* (',' restParameter)? ','?
| restParameter ','?
;
parameter:
annotationUsage? (requiredParameter | optionalParameter)
;
requiredParameter:
identifier ':' type
;
Ifaparameterisrequired,theneachfunctionormethodcallmustcontainanargumentcorrespondingtothatparameter.
Thefunctionbelowhasrequiredparameters:
function power(base: number, exponent: number): number {
1
return Math.pow(base, exponent)
2
}
3
power(2, 3) // both arguments are required in the call
4
Severalparameterscanbeoptional,allowingtoomitcorrespondingargumentsinacall(seeOptionalParameters).
Acompile-timeerroroccursifanoptionalparameterprecedesarequiredparameter.
Thelastparameterofafunctionoramethodcanbeasinglerestparameter(seeRestParameter).
60 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
Ifaparametertypeisprefixedwithreadonly,thenthereareadditionalrestrictionsontheparameterasdescribedin
ReadonlyParameters.
#### 4.7.3 Readonly Parameters

Iftheparametertypeisreadonlyarrayortupletype,thennoassignmentandnofunctionormethodcallcanmodify
elementsofthisarrayortuple. Otherwise,acompile-timeerroroccurs:
function foo(array: readonly number[], tuple: readonly [number, string]) {
1
let element = array[0] // OK, one can get array element
2
array[0] = element // compile-time error, array is readonly
3
4
element = tuple[0] // OK, one can get tuple element
5
tuple[0] = element // compile-time error, tuple is readonly
6
}
7
AnyassignmentofreadonlyparametersandvariablesmustfollowthelimitationsstatedinTypeofExpression.
#### 4.7.4 Optional Parameters

Optionalparameterscanbeoftwoformsasfollows:
optionalParameter:
identifier (':' type)? '=' expression
| identifier '?' ':' type
;
Thefirstformcontainsanexpressionthatspecifiesadefaultvalue. Itiscalledaparameterwithdefaultvalue. The
valueoftheparameterissettothedefaultvalueiftheargumentcorrespondingtothatparameterisomittedinafunction
ormethodcall:
function pair(x: number, y: number = 7)
1
{
2
console.log(x, y)
3
}
4
pair(1, 2) // prints: 1 2
5
pair(1) // prints: 1 7
6
Thesecondformisashort-cutnotationand identifier '?' ':' typeeffectivelymeansthat identifierhas
typeT | undefinedwiththedefaultvalueundefined.
Forexample,thefollowingtwofunctionscanbeusedinthesameway:
function hello1(name: string | undefined = undefined) {}
1
function hello2(name?: string) {}
2
3
4
hello1() // 'name' has 'undefined' value
(continuesonnextpage)
4.7. FunctionDeclarations 61
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
5
hello1("John") // 'name' has a string value
6
hello2() // 'name' has 'undefined' value
7
hello2("John") // 'name' has a string value
8
function foo1 (p?: number) {}
9
function foo2 (p: number | undefined = undefined) {}
10
11
12
foo1() // 'p' has 'undefined' value
13
foo1(5) // 'p' has a numeric value
14
foo2() // 'p' has 'undefined' value
15
foo2(5) // 'p' has a numeric value
#### 4.7.5 Rest Parameter

Rest parameters allow functions, methods, constructors, or lambdas to take arbitrary numbers of arguments. Rest
parametershavethespreadoperator‘...’asaprefixbeforetheparametername.
Thesyntaxofrestparameterispresentedbelow:
restParameter:
annotationUsage? '...' identifier ':' type
;
Acompile-timeerroroccursifarestparameter:
• Isnotthelastparameterinaparameterlist;
• Hasatypethatisnotanarraytype,atupletype,noratypeparameterconstrainedbyanarrayoratupletype.
AcallofentitywitharestparameterofarraytypeT[](orFixedArray<T>)canacceptanynumberofargumentsof
typesthatareassignable(seeAssignability)toT:
function sum(...numbers: number[]): number {
1
let res = 0
2
for (let n of numbers)
3
res += n
4
return res
5
}
6
7
sum() // returns 0
8
sum(1) // returns 1
9
sum(1, 2, 3) // returns 6
10
IfanargumentofarraytypeT[]istobepassedtoacallofentitywiththerestparameter,thenthespreadexpression
(seeSpreadExpression)mustbeusedwiththespreadoperator‘...’asaprefixbeforethearrayargument:
function sum(...numbers: number[]): number {
1
let res = 0
2
for (let n of numbers)
3
res += n
4
(continuesonnextpage)
62 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
return res
5
}
6
7
let x: number[] = [1, 2, 3]
8
9
sum(...x) // spread an array 'x'
// returns 6
10
A call of entity with a rest parameter of tuple type [T1 , ..., Tn ] can accept only n arguments of types that are
assignable(seeAssignability)tothecorrespondingTi :
function sum(...numbers: [number, number, number]): number {
1
return numbers[0] + numbers[1] + numbers[2]
2
}
3
4
sum() // compile-time error: wrong number of arguments, 0 instead of 3
5
sum(1) // compile-time error: wrong number of arguments, 1 instead of 3
6
sum(1, 2, "a") // compile-time error: wrong type of the 3rd argument
7
sum(1, 2, 3) // returns 6
8
Itislegalthoughmeaninglesstodeclareafunctionwithanoptionalparameterfollowedbyarestparameterofatuple
type. However,useofsuchfunctionwithoutexplicitlysetoptionalandrestparameterswillcausecompile-timeerror:
// optional tuple + rest tuple
1
function g(opt?: [number, string], ...tail: [number,string]) { // OK
2
// ...
3
}
4
5
g() // CTE - no rest tuple
6
g([1, "str"]) // CTE - no rest tuple
7
g([ 1, "str"], 1, "str") // OK
8
Ifanargumentoftupletype[T1 , ..., Tn ]istobepassedtoacallofentitywiththerestparameter,thenaspread
expression(seeSpreadExpression)musthavethespreadoperator‘...’asaprefixbeforethetupleargument:
function sum(...numbers: [number, number, number]): number {
1
return numbers[0] + numbers[1] + numbers[2]
2
}
3
4
let x: [number, number, number] = [1, 2, 3]
5
6
sum(...x) // spread tuple 'x'
// returns 6
7
Ifanargumentoffixed-sizearraytypeFixedArray<T>istobepassedtoafunctionoramethodwiththerestparameter,
thenthespreadexpression(seeSpreadExpression)mustbeusedwiththespreadoperator‘...’asaprefixbeforethe
fixed-sizearrayargument:
function sum(...numbers: Array<number>): number {
1
let res = 0
2
for (let n of numbers)
3
res += n
4
return res
5
}
6
7
(continuesonnextpage)
4.7. FunctionDeclarations 63
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
let x: FixedArray<number> = [1, 2, 3]
8
9
sum(...x) // spread an fixed-size array 'x'
// returns 6
10
Ifconstrainedbyanarrayoratupletype,atypeparametercanbeusedwithgenericsasarestparameter.
function sum<T extends Array<number>>(...numbers: T): number {
1
let res = 0
2
for (let n of numbers)
3
res += n
4
return res
5
}
6
Note. Anycalltoafunction,method,constructor,orlambdawitharestparameterimpliesthatanewarrayortupleis
createdfromtheargumentsprovided.
function foo(...array_parameter: number[], ...tuple_parameter: [number, string]) {
1
// array_parameter is a new array created from the arguments passed
2
// tuple_parameter is a new tuple created from the arguments passed
3
array_parameter[0] = 1234
4
tuple_parameter[0] = 1234
5
console.log (array_parameter[0], tuple_parameter[0]) // 1234 1234 is the output
6
}
7
8
const array_argument: number[] = [1,2,3,4]
9
const tuple_argument: [number, string] = [1,"234"]
10
11
console.log (array_argument[0], tuple_argument[0]) // 1 1 is the output
12
13
foo (...array_argument, ...tuple_argument)
14
// array_argument is spread into a sequence of its elements
15
// tuple_argument is spread into a sequence of its elements
16
17
console.log (array_argument[0], tuple_argument[0]) // 1 1 is the output
18
#### 4.7.6 Shadowing by Parameter

Ifthenameofaparameterisidenticaltothenameofatop-levelvariableaccessible(seeAccessible)withinthebodyof
afunctionoramethodwiththatparameter,thenthenameoftheparametershadowsthenameofthetop-levelvariable
withinthebodyofthatfunctionormethod:
let x: number = 1
1
function foo (x: string) {
2
3
// 'x' refers to the parameter and has type string
}
4
class SomeClass {
5
method (x: boolean) {
6
7
// 'x' refers to the method parameter and has type boolean
(continuesonnextpage)
64 Chapter4. Names,DeclarationsandScopes
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
8
}
9
10
x++ // 'x' refers to the global variable
#### 4.7.7 Return Type

Function,method,orlambdareturntypedefinestheresultanttypeofthefunction,method,orlambdaexecution(see
Function Call Expression, Method Call Expression, and Lambda Expressions). During the execution, the function,
method,orlambdacanproduceavalueofatypethatisassignabletothereturntype(seeAssignability).
Thesyntaxofreturntypeispresentedbelow:
returnType:
':' (type | 'this')
;
Iffunctionormethodreturntypeisnotvoid(seeTypevoid),andtheexecutionpathofthefunctionormethodbody
hasnoreturnstatement(seereturnStatements),thenacompile-timeerroroccurs.
Acompile-timeerroroccursiflambdareturntypeisnotnever(seeTypenever),andtheexecutionpathofafunction,
method,orlambdabodyhasnoreturnstatement(seereturnStatements).
Aspecialformofreturntypewiththekeyword thisastypeannotationcanbeusedinclassinstancemethodsonly
(seeMethodsReturningthis).
Iffunction,method,orlambdareturntypeisnotspecified,thenitisinferredfromitsbody(seeReturnTypeInference).
Ifthereisnobody,thenthefunction,method,orlambdareturntypeisvoid(seeTypevoid).
#### 4.7.8 Return Type Inference

A missing function, method, or lambda return type can be inferred from the function, method, or lambda body. A
compile-timeerroroccursifreturntypeismissingfromanativefunction(seeNativeFunctions).
ThecurrentversionofArkTSallowsinferringreturntypesatleastunderthefollowingconditions:
• Ifthereisnoreturnstatement,orifallreturnstatementshavenoexpressions,thenthereturntypeisvoid(see
Typevoid).
• Iftherearekreturnstatements(wherekis1ormore)withthesametypeexpressionR,thenRisthereturntype.
• Iftherearekreturnstatements(wherekis2ormore)withexpressionsoftypesT1 ,...,Tk ,thenRistheunion
type(seeUnionTypes)ofthesetypes(T1 |... |Tk ),anditsnormalizedversion(seeUnionTypesNormalization)
isthereturntype. Ifatleastoneofreturnstatementshasnoexpression, thentype undefinedisaddedtothe
returntypeunion.
• Ifalambdabodycontainsnoreturnstatementbutatleastonethrowstatement(seethrowStatements),thenthe
lambdareturntypeisnever(seeTypenever).
• Ifafunction,amethod,oralambdaisasync(seeAsynchronousAPI),areturntypeisinferredbyapplyingthe
aboverules,andthereturntypeTisnotPromise,thenthereturntypeisassumedtobePromise<T>.
4.7. FunctionDeclarations 65
ArkTSSpecification,Release1.2.0
Futurecompilerimplementationsaretoinferthereturntypeinmorecases. Typeinferenceisrepresentedintheexample
below:
// Explicit return type
function foo(): string { return "foo" }
// Implicit return type inferred as string
function goo() { return "goo" }
class Base {}
class Derived1 extends Base {}
class Derived2 extends Base {}
function bar (condition: boolean) {
if (condition)
return new Derived1()
else
return new Derived2()
}
// Return type of bar will be Derived1|Derived2 union type
function boo (condition: boolean) {
if (condition) return 1
}
// That is a compile-time error as there is an execution path with no return
Ifthecompilerfailstorecognizeaparticulartypeinferencecase,thenacorrespondingcompile-timeerroroccurs.
66 Chapter4. Names,DeclarationsandScopes
CHAPTER
FIVE
GENERICS
Class,interface,typealias,method,andfunctionareprogramentitiesthatcanbeparameterizedinArkTSbyoneor
severaltypes. Anentitysoparameterizedintroducesagenericdeclaration(calledagenericforbrevity).
Typesusedasgenericparametersinagenericarecalledtypeparameters(seeTypeParameters).
Agenericmustbeinstantiatedinordertobeused. Genericinstantiationistheactionthattransformsagenericintoareal
programentity(non-genericclass,interface,union,array,method,orfunction),orintoanothergenericinstantiation.
Instantiation(seeGenericInstantiations)canbeperformedeitherexplicitlyorimplicitly.
ArkTShas specialtypes thatlook similarto genericssyntax-wise, andallow creatingnew typesduring compilation
(seeUtilityTypes).
### 5.1 Type Parameters

Typeparameterisdeclaredinthetypeparametersection. Itcanbeusedasanordinarytypeinsideageneric.
Syntax-wise, a type parameter is an unqualified identifier with a proper scope (see Scopes for the scope of type pa-
rameters). Eachtypeparametercanhaveaconstraint (seeTypeParameterConstraint). Atypeparametercanhavea
defaulttype(seeTypeParameterDefault),andcanspecifyitsin-orout-variance(seeTypeParameterVariance).
Thesyntaxoftypeparameterispresentedbelow:
typeParameters:
'<' typeParameterList '>'
;
typeParameterList:
typeParameter (',' typeParameter)*
;
typeParameter:
('in' | 'out')? identifier constraint? typeParameterDefault?
;
constraint:
'extends' type
;
(continuesonnextpage)
67
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
typeParameterDefault:
'=' typeReference ('[]')?
;
A generic class, interface, type alias, method, or function defines a set of parameterized classes, interfaces, unions,
arrays,methods,orfunctionsrespectively(seeGenericInstantiations). Asingletypeargumentcandefineonlyoneset
foreachpossibleparameterizationofthetypeparametersection.
#### 5.1.1 Type Parameter Constraint

Ifpossibleinstantiationsneedtobeconstrained,thenanindividualconstraintcanbesetforeachtypeparameterafter
thekeywordextends. Aconstraintcanhavetheformofanytype.
If no constraint is specified, then the constraint is Type Any, i.e., the lacking explicit constraint effectively means
extends Any. Asaconsequence,thetypeparameterisnotcompatiblewithTypeObject,andhasneithermethodsnor
fieldsavailableforuse.
IftypeparameterT hastypeconstraintS,thentheactualtypeofthegenericinstantiationmustbeasubtypeofS(see
Subtyping). IftheconstraintSisanon-nullishtype(seeNullishTypes),thenT isalsonon-nullish.
class Base {}
1
class Derived extends Base { }
2
class SomeType { }
3
4
class G<T extends Base> { }
5
6
let x = new G<Base> // OK
7
let y = new G<Derived> // OK
8
let z = new G<SomeType> // Compile-time : SomeType is not compatible with Base
9
10
class H<T extends Base|SomeType> {}
11
let h1 = new H<Base> // OK
12
let h2 = new H<Derived> // OK
13
let h3 = new H<SomeType> // OK
14
let h4 = new H<Object> // Compile-time : Object is not compatible with Base|SomeType
15
16
class Exotic<T extends "aa"| "bb"> {}
17
let e1 = new Exotic<"aa"> // OK
18
let e2 = new Exotic<"cc"> // Compile-time : "cc" is not compatible with "aa"| "bb"
19
20
class A {
21
f1: number = 0
22
f2: string = ""
23
f3: boolean = false
24
}
25
class B <T extends keyof A> {}
26
let b1 = new B<'f1'> // OK
27
28
let b2 = new B<'f0'> // Compile-time error as 'f0' does not fit the constraint
let b3 = new B<keyof A> // OK
29
68 Chapter5. Generics
ArkTSSpecification,Release1.2.0
Atypeparameterofagenericcandepend onanothertypeparameterofthesamegeneric.
IfSconstrainsT,thenthetypeparameterT directlydependsonthetypeparameterS,whileT directlydependsonthe
following:
• S;or
• TypeparameterU thatdependsonS.
Acompile-timeerroroccursifatypeparameterinthetypeparametersectiondependsonitself.
class Base {}
1
class Derived extends Base { }
2
class SomeType { }
3
4
class G<T, S extends T> {}
5
6
let x: G<Base, Derived> // correct: the second argument directly
7
// depends on the first one
8
let y: G<Base, SomeType> // error: SomeType does not depend on Base
9
10
class A0<T> {
11
data: T
12
constructor (p: T) { this.data = p }
13
foo () {
14
let o: Object = this.data // error: T not compatible with Object
15
console.log (this.data.toString()) // error: T has no methods or fields
16
}
17
}
18
19
class A1<T extends Object> extends A0<T> {
20
constructor (p: T) { super(p); this.data = p }
21
override foo () {
22
let o: Object = this.data // OK!
23
console.log (this.data.toString()) // OK!
24
}
25
}
26
#### 5.1.2 Type Parameter Default

Typeparametersofgenerictypescanhavedefaults. Thissituationallowsdroppingatypeargumentwhenaparticular
typeofinstantiationisused. However,acompile-timeerroroccursif:
• A type parameter without a default type follows a type parameter with a default type in the declaration of a
generictype;
• Typeparameterdefaultreferstoatypeparameterdefinedafterthecurrenttypeparameter.
Theapplicationofthisconcepttobothclassesandfunctionsispresentedintheexamplesbelow:
class SomeType {}
1
interface Interface <T1 = SomeType> { }
2
class Base <T2 = SomeType> { }
3
(continuesonnextpage)
5.1. TypeParameters 69
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
class Derived1 extends Base implements Interface { }
4
// Derived1 is semantically equivalent to Derived2
5
class Derived2 extends Base<SomeType> implements Interface<SomeType> { }
6
7
function foo<T = number>(input: T): T { return input}
8
foo(1) // this call is semantically equivalent to next one
9
foo<number>(1)
10
11
class C1 <T1, T2 = number, T3> {}
12
// That is a compile-time error, as T2 has default but T3 does not
13
14
class C2 <T1, T2 = number, T3 = string> {}
15
let c1 = new C2<number> // equal to C2<number, number, string>
16
let c2 = new C2<number, string> // equal to C2<number, string, string>
17
let c3 = new C2<number, Object, number> // all 3 type arguments provided
18
19
function foo <T1 = T2, T2 = T1> () {}
20
// That is a compile-time error,
21
22
// as T1's default refers to T2, which is defined after the T1
23
// T2's default is valid as it refers to already defined type parameter T1
#### 5.1.3 Type Parameter Variance

Normally, two different instantiations of the same generic class or interface (like Array<number> and
Array<string>)are handledas differentand unrelatedtypes. ArkTS supportstypeparameter variancethat allows
subtypingrelationshipbetweensuchinstantiations(SeeSubtyping),dependingonthesubtypingrelationshipbetween
argumenttypes.
Whendeclaringtypeparametersofagenerictype,specialkeywordsinorout(calledvariancemodifiers)areusedto
specifythevarianceofthetypeparameter(seeInvariance,CovarianceandContravariance).
Typeparameterswiththekeywordoutarecovariant. Covarianttypeparameterscanbeusedintheout-positiononly
asfollows:
• Constructorscanhaveouttypeparametersasparameters;
• Methodscanhaveouttypeparametersasreturntypes;
• Fieldsthathaveouttypeparametersastypemustbereadonly.
• Otherwise,acompile-timeerroroccurs.
Typeparameterswiththekeywordinarecontravariant. Contravarianttypeparameterscanbeusedinthein-position
onlyasfollows:
• Methodscanhaveintypeparametersasparametertypes.
• Otherwise,acompile-timeerroroccurs.
Typeparameterswithnovariancemodifierareimplicitlyinvariant,andcanoccurinanyposition.
class X<in T1, out T2, T3> {
1
2
(continuesonnextpage)
70 Chapter5. Generics
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
// T1 can be used in in-position only
3
foo (p: T1) {} // OK
4
foo1(p: T1): T1 { return p } // error: T1 in out-position
5
fldT1: T1 // error: T1 in invariant position
6
7
constructor (x: T2) { this.fldT2 = x } // OK
8
bar(x: T2) : T2 { return x } // CTE (x in in-position)
9
readonly fldT2: T2 // OK
10
bar1() : T2 { return this.fldT2 } // OK
11
12
// T3 can be used in any position (in-out, write-read)
13
fldT3: T3
14
method (p: T3): T3 { this.fldT3 = p; return p} // OK
15
}
16
Incaseoffunctiontypes(seeFunctionTypes),varianceinterleavingoccurs.
class X<in T1, out T2> {
1
foo (p: T1): T2 {...} // in - out
2
foo (p: (p: T2)=> T1) {...} // out - in
3
foo (p: (p: (p: T1)=>T2)=> T1) {...} // in - out - in
4
foo (p: (p: (p: (p: T2)=> T1)=>T2)=> T1) {...} // out - in - out - in
5
// and further more
6
}
7
Acompile-timeerroroccursiffunctionormethodtypeparametershaveavariancemodifierspecified.
### 5.2 Generic Instantiations

Asmentionedbefore,agenericdeclarationdefinesasetofcorrespondinggenericornon-genericentities. Theprocess
ofinstantiationisdesignedtodothefollowing:
• Allowproducingnewgenericornon-genericentities;
• Provide every type parameter with a type argument that can be any kind of type, including the type argument
itself.
Asaresultoftheinstantiationprocess,anewclass,interface,union,array,method,orfunctioniscreated.
class A <T> {}
1
class B <U, V> extends A<U> { // Here A<U> is a new generic type
2
field: A<V> // Here A<V> is a new generic type
3
method (p: A<Object>) {} // Here A<Object> is a new non-generic type
4
}
5
5.2. GenericInstantiations 71
ArkTSSpecification,Release1.2.0
#### 5.2.1 Type Arguments

Typeargumentsarenon-emptylistsoftypesthatareusedforinstantiation.
Thesyntaxoftypeargumentsispresentedbelow:
typeArguments:
'<' type (',' type)* '>'
;
Theexamplebelowrepresentsinstantiationswithdifferentformsoftypearguments:
Array<number> // instantiated with type number
1
Array<number|string> // instantiated with union type
2
Array<number[]> // instantiated with array type
3
Array<[number, string, boolean]> // instantiated with tuple type
4
Array<()=>void> // instantiated with function type
5
Acompile-timeerroroccursifagenericinstantiationleadstoinstantiationofthetypeFixedArraywiththepredefined
valuetype(seeValueTypes).
class A <T> {
1
foo (p: FixedArray<T>) {}
2
}
3
A<int> // compile-time error as such instantiation leads to method foo()
4
// of class A to have type FixedArray<int> in it.
5
6
// The actual code could be like code below - all these fragments result in a compile-
7
time error
˓→
new A<int>
8
let a: A<int>|undefined
9
function foo (p: A<int>) {}
10
#### 5.2.2 Explicit Generic Instantiations

Anexplicitgenericinstantiationisalanguageconstruct,whichprovidesalistoftypearguments(seeTypeArguments)
thatspecifyrealtypesortypeparameterstosubstitutecorrespondingtypeparametersofageneric:
class G<T> {} // Generic class declaration
1
let x: G<number> // Explicit class instantiation, type argument provided
2
3
class A {
4
method <T> () {} // Generic method declaration
5
}
6
let a = new A()
7
a.method<string> () // Explicit method instantiation, type argument provided
8
9
function foo <T> () {} // Generic function declaration
10
foo <string> () // Explicit function instantiation, type argument provided
11
12
type MyArray<T> = T[] // Generic type declaration
13
(continuesonnextpage)
72 Chapter5. Generics
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
let array: MyArray<boolean> = [true, false] // Explicit array instantiation, type␣
14
argument provided
˓→
15
class X <T1, T2> {}
16
// Different forms of explicit instantiations of class X producing new generic entities
17
class Y<T> extends X<number, T> { // class Y extends X instantiated with number and T
18
f1: X<Object, T> // X instantiated with Object and T
19
f2: X<T, string> // X instantiated with T and string
20
constructor() {
21
this.f1 = new X<Object,T>
22
this.f2 = new X<T,string>
23
}
24
}
25
A compile-time error occurs if type arguments are provided for non-generic class, interface, type alias, method, or
function.
IntheexplicitgenericinstantiationG <T1 ,...,Tn >,G isthegenericdeclaration,and<T1 ,...,Tn >isthelistofits
typearguments.
If type parameters T 1 , ..., T n of a generic declaration are constrained by the corresponding C1 , ..., Cn , then T i is
assignabletoeachconstrainttypeC (seeAssignability). Allsubtypesofthetypelistedinthecorrespondingconstraint
i
haveeachtypeargumentT oftheparameterizeddeclarationrangingoverthem.
i
AgenericinstantiationG<T1 ,...,Tn >iswell-formed if allofthefollowingistrue:
• ThegenericdeclarationnameisG;
• ThenumberoftypeargumentsequalsthenumberoftypeparametersofG;and
• Alltypeargumentsareassignabletothecorrespondingtypeparameterconstraint(seeAssignability).
Acompile-timeerroroccursifaninstantiationisnotwell-formed.
Unless explicitly stated otherwise in appropriate sections, this specification discusses generic versions of class type,
interfacetype,orfunction.
Anytwogenericinstantiationsareconsideredprovablydistinctif:
• Bothareparameterizationsofdistinctgenericdeclarations;or
• Anyoftheirtypeargumentsisprovablydistinct.
#### 5.2.3 Implicit Generic Instantiations

In an implicit instantiation, type arguments are not specified explicitly. Such type arguments are inferred (see Type
Inference)fromthecontextinwhichagenericisreferred. Itisrepresentedintheexamplebelow:
function foo <G> (x: G, y: G) {} // Generic function declaration
1
foo (new Object, new Object) // Implicit generic function instantiation
2
// based on argument types: the type argument is inferred
3
4
5
function process <P, R> (arg: P, cb?: (p: P) => R): P | R {
6
(continuesonnextpage)
5.2. GenericInstantiations 73
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
// return the data itself or if the processing function provided the
7
// result of processing
8
return cb != undefined ? cb (arg): arg
9
}
10
11
process (123, () => {}) // P is inferred as 'int', while R is 'void'
Implicitinstantiationisonlypossibleforgenericfunctionsandmethods.
### 5.3 Utility Types

ArkTSsupportsseveralembeddedtypes,calledutilitytypes. Utilitytypesallowconstructingnewtypesbyadjusting
propertiesofinitialtypes, forwhichpurposenotationsidenticaltogenericsareused. Iftheinitialtypesareclassor
interface,thentheresultantutilitytypesarealsohandledasclassorinterfacetypes. Allutilitytypenamesareaccessible
assimplenames(seeAccessible)inanymoduleacrossallitsscopes. Usingthesenamesasuser-definedentitiescauses
acompile-timeerrorinaccordancewithDeclarations. Analphabeticallysortedlistofutilitytypesisprovidedbelow.
#### 5.3.1 Awaited Utility Type

TypeAwaited<T>constructsatypewhichincludesnotypePromise. Itissimilartoawaitinasyncfunctions,orto
themethod.then()inPromises. AnyoccurrenceoftypePromiseisrecursivelyremoveduntilageneric,afunction,
anarray,oratupletypeisdetected. IftypePromiseisnotapartofatypeTdeclaration,thenAwaited<T>leavesT
intact.
If T in Awaited<T> is a type parameter, then subtyping for Awaited<T> is based on the subtyping for T. In other
words,Awaited<T>isasubtypeof Awaited<U>if Tisasubtypeof U.TheuseoftypeAwaited<T>isrepresented
intheexamplebelow:
type A = Awaited<Promise<string>> // type A is string
1
2
type B = Awaited<Promise<Promise<number>>> // type B is number
3
4
type C = Awaited<boolean | Promise<number>> // type C is boolean | number
5
6
type D = Awaited <Object> // type D is Object
7
8
type E = Awaited<Promise<Promise<number>|Promise<string>|Promise<boolean>>>
9
// type E is number|string|boolean
10
11
type F = Awaited<Promise<(p: Promise<string>) => Promise<number>>>
12
// type F is (p: Promise<string>) => Promise
13
<number>>
˓→
14
type G = Awaited<Promise<Array<Promise<number>>>>
15
// type F is Array<Promise<number>>
16
(continuesonnextpage)
74 Chapter5. Generics
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
17
function foo <T extends SuperType> (p: Awaited<T>) {}
18
function bar <T extends SubType> (p: Awaited<T>) {
19
foo (p) // is a valid call as Awaited<T extends SubType> <: Awaited<T extends␣
20
SuperType>
˓→
}
21
#### 5.3.2 NonNullable Utility Type

TypeNonNullable<T>constructsatypebyexcludingnullandundefinedtypes. IftypeTcontainsneithernullnor
undefined,thenNonNullable<T>leavesTintact. TheuseoftypeNonNullable<T>isrepresentedintheexample
below:
type X = Object | null | undefined
1
2
type Y = NonNullable<X> // type of 'Y' is Object
3
class A <T> {
4
field: NonNullable<T> // This is a non-nullable version of the type parameter
5
constructor (field: NonNullable<T>) {
6
this.field = field
7
}
8
}
9
10
const a = new A<Object|null> (new Object)
11
a.field // type of field is Object
12
#### 5.3.3 Partial Utility Type

Type Partial<T> constructs a type with all properties of T set to optional. T must be a class or an interface type.
Otherwise,acompile-timeerroroccurs. Nomethod(notevenanygetterorsetter)of TisapartofthePartial<T>
type. Theuseisrepresentedintheexamplebelow:
interface Issue {
1
title: string
2
description: string
3
}
4
5
function process(issue: Partial<Issue>) {
6
if (issue.title != undefined) {
7
/* process title */
8
}
9
}
10
11
process({title: "aa"}) // description is undefined
12
5.3. UtilityTypes 75
ArkTSSpecification,Release1.2.0
Intheexampleabove,typePartial<Issue>istransformedtoadistinctbutanalogoustypeasfollows:
interface /*some name*/ {
1
title?: string
2
description?: string
3
}
4
TypeTisnotassignabletoPartial<T>(seeAssignability), andvariablesof Partial<T>aretobeinitializedwith
validobjectliterals.
Note. IfclassThasauser-definedgetter,setter,orboth,thennoneofthoseiscalledwhenobjectliteralisusedwith
Partial<T>variables. Objectliteralhasitsownbuilt-ingettersandsetterstomodifyitsvariables. Itisrepresented
intheexamplebelow:
interface I {
1
property: number
2
}
3
class A implements I {
4
_property: number
5
set property(property: number) {
6
console.log ("Setter called")
7
this._property = property
8
}
9
get property(): number {
10
console.log ("Getter called");
11
return this._property
12
}
13
}
14
15
function foo (partial: Partial<A>) {
16
partial.property = 42 // setter to be called
17
console.log(partial.property) // getter to be called
18
}
19
20
foo ({property: 1}) // No getter or setter from class A is called
21
// 42 is printed as object literal has its own setter and getter
22
#### 5.3.4 Required Utility Type

TypeRequired<T>isoppositetoPartial<T>,andconstructsatypewithallpropertiesof Tsettorequired(i.e.,not
optional). T must be a class or an interface type, otherwise a compile-time error occurs. No method (not even any
getterorsetter)of TispartoftheRequired<T>type. Itsusageisrepresentedintheexamplebelow:
interface Issue {
1
title?: string
2
description?: string
3
}
4
5
6
let c: Required<Issue> = { // CTE: 'description' should be defined
(continuesonnextpage)
76 Chapter5. Generics
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
title: "aa"
7
}
8
Intheexampleabove,typeRequired<Issue>istransformedtoadistinctbutanalogoustypeasfollows:
interface /*some name*/ {
1
title: string
2
description: string
3
}
4
TypeTisnotassignable(seeAssignability)toRequired<T>,andvariablesof Required<T>aretobeinitializedwith
validobjectliterals.
#### 5.3.5 Readonly Utility Type

Type Readonly<T> constructs a type with all properties of T set to readonly. It means that the properties of the
constructedvaluecannotbereassigned. Tmustbeaclassoraninterfacetype,otherwiseacompile-timeerroroccurs.
Nomethod(notevenanygetterorsetter)ofTispartoftheReadonly<T>type. Itsusageisrepresentedintheexample
below:
interface Issue {
1
title: string
2
}
3
4
const myIssue: Readonly<Issue> = {
5
title: "One"
6
};
7
8
myIssue.title = "Two" // compile-time error: readonly property
9
TypeTisassignable(seeAssignability)toReadonly<T>,andallowsassignmentsasaconsequence:
class A {
1
f1: string = ""
2
f2: number = 1
3
f3: boolean = true
4
}
5
let x = new A
6
let y: Readonly<A> = x // OK
7
#### 5.3.6 Record Utility Type

TypeRecord<K, V>constructsacontainerthatmapskeys(oftypeK)tovaluesoftypeV.
TypeKisrestrictedtonumerictypes(seeNumericTypes),typestring,stringliteraltypesanduniontypesconstructed
fromthesetypes.
5.3. UtilityTypes 77
ArkTSSpecification,Release1.2.0
Acompile-timeerroroccursifanyothertype,orliteralofanyothertypeisusedinplaceofthistype.
Itsusageisrepresentedintheexamplebelow:
type R1 = Record<number, Object> // ok
1
type R2 = Record<boolean, Object> // compile-time error
2
type R3 = Record<"salary" | "bonus", Object> // ok
3
type R4 = Record<"salary" | boolean, Object> // compile-time error
4
type R5 = Record<"salary" | number, Object> // ok
5
type R6 = Record<string | number, Object> // ok
6
TypeVhasnorestrictions.
AspecialformofobjectliteralsissupportedforinstancesoftypeRecord(seeObjectLiteralofRecordType).
AccesstoRecord<K, V>valuesisperformedbyanindexingexpressionliker[index],wherer isaninstanceoftype
Record,andindexistheexpressionoftypeK(seeRecordIndexingExpressionfordetail).
Variables of type Record<K, V> can be initialized by a valid object literal of Record type (see Object Literal of
RecordType)wheretheliteralisvalidifthetypeofkeyexpressioniscompatiblewithkeytypeK,andthetypeofvalue
expressioniscompatiblewiththevaluetypeV.
type Keys = 'key1' | 'key2' | 'key3'
1
2
let x: Record<Keys, number> = {
3
'key1': 1,
4
'key2': 2,
5
'key3': 4,
6
}
7
console.log(x['key2']) // prints 2
8
x['key2'] = 8
9
console.log(x['key2']) // prints 8
10
Intheexampleabove,KisaunionofliteraltypesandthustheresultofanindexingexpressionisoftypeV.Inthiscase
itisnumber.
#### 5.3.7 Utility Type Private Fields

Utility types are built on top of other types. Private fields of the initial type stay in the utility type but they are not
accessible(seeAccessible)andcannotbeaccessedinanyway. Itisrepresentedintheexamplebelow:
function foo(): string { // Potentially some side effect
1
return "private field value"
2
}
3
4
class A {
5
public_field = 444
6
private private_field = foo()
7
}
8
9
function bar (part_a: Readonly<A>) {
10
console.log (part_a)
11
(continuesonnextpage)
78 Chapter5. Generics
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
12
13
14
bar ({public_field: 777}) // OK, object literal has no field `private_field`
bar ({public_field: 777, private_field: ""}) // compile-time error, incorrect field name
15
16
17
bar (new A) // OK, object of type Readonly<A> has field `private_field`
5.3. UtilityTypes 79
ArkTSSpecification,Release1.2.0
80 Chapter5. Generics
CHAPTER
SIX
CONTEXTS AND CONVERSIONS
ThisChapterdefinesexpressioncontextsandconversionsthatcanbeappliedtoexpressionsindifferentcontexts.
Contextscanbeofthefollowingkinds:
• Assignment-likeContexts;
• StringOperatorContextswithstringconcatenation(operator‘+’);
• NumericOperatorContextswithallnumericoperators(’+’,‘-’,etc.).
### 6.1 Assignment-like Contexts

Assignment-likecontextsincludethefollowing:
• Declarationcontextsthatallowsettinganinitialvaluetoavariable(seeVariableDeclarations),aconstant(see
ConstantDeclarations),orafield(seeFieldDeclarations)withanexplicittypeannotation;
• Assignmentcontextsthatallowassigning(seeAssignment)anexpressionvaluetoavariable;
• Callcontextsthatallowassigninganargumentvaluetoacorrespondingformalparameterofafunction,method,
constructororlambdacall(seeFunctionCallExpression, MethodCallExpression, ExplicitConstructorCall,
andNewExpressions);
• Returncontexts(seereturnStatements)theallowspecifyingaresultantvalueofafunction,methodorlambda
call;
• Composite literal contexts that allow setting an expression value to an array element (see Array Literal Type
InferencefromContext),aclass,oraninterfacefield(seeObjectLiteral);
Theexamplesarepresentedbelow:
// declaration contexts:
1
let x: number = 1
2
const str: string = "done"
3
class C {
4
f: string = "aa"
5
}
6
7
// assignment contexts:
8
x = str.length
9
new C().f = "bb"
10
(continuesonnextpage)
81
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
function foo<T1, T2> (p1: T1, p2: T2) {
11
let t1: T1 = p1
12
let t2: T2 = p2
13
}
14
15
// call contexts:
16
function foo(s: string) {}
17
foo("hello")
18
19
// composite literal contexts:
20
let a: number[] = [str.length, 11]
21
Inallthesecases, theexpressiontypemustbeassignabletothetargettype(seeAssignability). Assignability allows
usingofoneofImplicitConversions. Ifthereisnoapplicableconversion,thenacompile-timeerroroccurs.
### 6.2 String Operator Contexts

Stringcontextappliesonlytoanon-stringoperandofthebinaryoperator‘+’iftheotheroperandisstring.
Stringconversionforanon-stringoperandisevaluatedasfollows:
• Anoperandofanintegertype(seeIntegerTypesandOperations)isconvertedtotypestringwithavaluethat
representstheoperandinthedecimalform.
• Anoperandofafloating-pointtype(seeFloating-PointTypesandOperations)isconvertedtotypestringwith
avaluethatrepresentstheoperandinthedecimalformwithoutthelossofinformation.
• Anoperandoftypebooleanisconvertedtotypestringwiththevaluestrueorfalse.
• Anoperandofenumerationtype(seeEnumerations)isconvertedtotype stringwiththevalueofthecorre-
spondingenumerationconstantifvaluesofenumerationareoftypestring.
• Theoperandofanullishtypethathasanullishvalueisconvertedasfollows:
– Operandnullisconvertedtostringnull.
– Operandundefinedisconvertedtostringundefined.
• Anoperandofareferencetypeoranenumtypewithnon-stringvaluesisconvertedbyapplyingthemethodcall
toString().
Ifthereisnoapplicableconversion,thenacompile-timeerroroccurs.
Thetargettypeinthiscontextisalwaysstring:
console.log("" + null) // prints "null"
1
console.log("value is " + 123) // prints "value is 123"
2
console.log("BigInt is " + 123n) // prints "BigInt is 123"
3
console.log(15 + " steps") // prints "15 steps"
4
let x: string | null = null
5
console.log("string is " + x) // prints "string is null"
6
82 Chapter6. ContextsandConversions
ArkTSSpecification,Release1.2.0
### 6.3 Numeric Operator Contexts

Numeric contexts apply to the operands of an arithmetic operator. Numeric contexts use numeric types conversions
(seeWideningNumericConversions),andensurethateachargumentexpressioncanbeconvertedtotargettypeTwhile
thearithmeticoperationforthevaluesoftypeTisbeingdefined.
Anoperandofenumerationtype(seeEnumerations)canbeusedinanumericcontextifenumerationbasetypeisa
numerictype. Thetypeofthisoperandisassumedtobethesameastheenumerationbasetype.
Numericcontextstakethefollowingforms:
• UnaryExpressions;
• MultiplicativeExpressions;
• AdditiveExpressions;
• ShiftExpressions;
• RelationalExpressions;
• EqualityExpressions;
• BitwiseandLogicalExpressions;
• Conditional-AndExpression;
• Conditional-OrExpression.
#### 6.3.1 Numeric Conversions for Relational and Equality Operands

Relationalandequialityoperators(seeRelationalExpressionsandEqualityExpressions)allowthefollowing:
• Implicit conversion, where operands are of numeric types but have different sizes (see Widening Numeric
Conversions),withtheirspecificdetailsstatedinSpecificsofNumericOperatorContexts;and
• ConversionofoperandswithBigInt()function,whereoneoperandtypeisbigintandtheotherisnumeric.
Thesituationfortherelationaloperator‘<’isrepresentedintheexamplebelow:
let a: int = 1
1
let b: long = 0
2
let c: bigint = -1n
3
4
5
if (b<a) { // `a`` converted to `long` prior to comparison
;
6
}
7
8
9
if (c<b) { // `b` converted to `bigint` prior to comparison
;
10
}
11
6.3. NumericOperatorContexts 83
ArkTSSpecification,Release1.2.0
### 6.4 Implicit Conversions

This section describes all implicit conversions that are allowed. Each conversion is allowed in a particular context
(e.g., if an expression that initializes a local variable is subject to Assignment-like Contexts, then the rules of this
contextdefinewhatspecificconversionisimplicitlychosenfortheexpression).
#### 6.4.1 Widening Numeric Conversions

Wideningnumericconversionsconvertthefollowing:
• Valuesofasmallernumerictypetoalargertype(seeNumericTypes);
• Valuesofenumerationtype(ifenumerationconstantsofthistypeareofanumerictype)tothesameoralarger
numerictype.
From To
byte short,int,long,float,double
short int,long,float,double
int long,float,ordouble
long floatordouble
float double
enumerationwithnumericconstants largernumerictype
The above conversions cause no loss of information about the overall magnitude of a numeric value. Some least
significantbitsofthevaluecanbelostonlyinconversionsfromanintegertypetoafloating-pointtypeiftheIEEE754
round-to-nearestmodeisusedcorrectly. Theresultantfloating-pointvalueisproperlyroundedtotheintegervalue.
Wideningnumericconversionsnevercauseruntimeerrors.
#### 6.4.2 Enumeration to Constants Type Conversions

Thefollowingconversionsnevercausearuntimeerror:
• Valueofenumerationtypewithoutexplicitbasetypeisconvertedtothecorrespondingintegertype(seeEnu-
merations).
enum IntegerEnum {a, b, c}
1
let int_enum: IntegerEnum = IntegerEnum.a
2
let int_value: int = int_enum // int_value will get the value of 0
3
let number_value: number = int_enum
4
/* number_value will get the value of 0 as a result of conversion
5
sequence: enumeration -> int - > number */
6
A value of enumeration type with string constants is converted to type string. This conversion never causes a
runtimeerror.
84 Chapter6. ContextsandConversions
ArkTSSpecification,Release1.2.0
enum StringEnum {a = "a", b = "b", c = "c"}
1
let string_enum: StringEnum = StringEnum.a
2
let a_string: string = string_enum // a_string will get the value of "a"
3
A value of enumeration type with an explicitly declared type of constants is converted to the declared type. This
conversionnevercausesaruntimeerror.
enum DoubleEnum: double {a = 1.0, b = 2.0, c = 3.141592653589}
1
let dbl_enum: DoubleEnum = DoubleEnum.a
2
let dbl_value: double = dbl_enum // dbl_value will get the value of 1.0
3
### 6.5 Numeric Casting Conversions

A numeric casting conversion occurs if the target type and the expression type are both numeric. The context for
anumericcastingconversioniswhereconversionmethodsareusedasdefinedinthestandardlibrary(seeStandard
Library).
Theexplicituseofmethodsfornumericcastconversionsisrepresentedinthefollowingexample:
function process_int(an_int: int) { /* ... */ }
1
2
let pi = 3.14
3
process_int(pi.toInt())
4
Anumericcastingconversionnevercausesaruntimeerror.
Numericcastingconversionofanoperandoftypedoubletotargettypefloatisperformedincompliancewiththe
IEEE754roundingrules. Thisconversioncanloseprecisionorrange,resultinginthefollowing:
• Floatzerofromanonzerodouble;and
• Floatinfinityfromafinitedouble.
DoubleNaNisconvertedtofloatNaN.
Doubleinfinityisconvertedtothesame-signedfloating-pointinfinity.
Anumericconversionofafloating-pointtypeoperandtotargettypeslongorintisperformedbythefollowingrules:
• IftheoperandisNaN,thentheresultis0(zero).
• Iftheoperandispositiveinfinity, oriftheoperandistoolargeforthetargettype, thentheresultisthelargest
representablevalueofthetargettype.
• Iftheoperandisnegativeinfinity,oriftheoperandistoosmallforthetargettype,thentheresultisthesmallest
representablevalueofthetargettype.
• Otherwise,theresultisthevaluethatroundstowardzerobyusingIEEE754round-toward-zeromode.
A numeric casting conversion of a floating-point type operand to types byte or short is performed in two steps as
follows:
• Thecastingconversiontointisperformedfirst(seeabove);
• Then,theintoperandiscasttothetargettype.
6.5. NumericCastingConversions 85
ArkTSSpecification,Release1.2.0
AnumericcastingconversionfromanintegertypetoasmallerintegertypeIdiscardsallbitsexcepttheNlowestones,
whereN isthenumberofbitsusedtorepresenttypeI.Thisconversioncanlosetheinformationonthemagnitudeof
thenumericvalue. Thesignoftheresultingvaluecandifferfromthatoftheoriginalvalue.
86 Chapter6. ContextsandConversions
CHAPTER
SEVEN
EXPRESSIONS
ThisChapterdescribesthemeaningsofexpressionsandtherulesfortheevaluationofexpressions,excepttheexpres-
sions related to coroutines (see Coroutines (Experimental)) and expressions described as experimental (see Lambda
ExpressionswithReceiver).
Thesyntaxofexpressionispresentedbelow:
expression:
primaryExpression
| instanceOfExpression
| castExpression
| typeOfExpression
| nullishCoalescingExpression
| spreadExpression
| unaryExpression
| binaryExpression
| assignmentExpression
| ternaryConditionalExpression
| stringInterpolation
| lambdaExpression
| lambdaExpressionWithReceiver
| awaitExpression
;
primaryExpression:
literal
| namedReference
| arrayLiteral
| objectLiteral
| recordLiteral
| thisExpression
| parenthesizedExpression
| methodCallExpression
| fieldAccessExpression
| indexingExpression
| functionCallExpression
| newExpression
| ensureNotNullishExpression
;
binaryExpression:
multiplicativeExpression
| additiveExpression
| shiftExpression
(continuesonnextpage)
87
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
| relationalExpression
| equalityExpression
| bitwiseAndLogicalExpression
| conditionalAndExpression
| conditionalOrExpression
;
Thesyntaxbelowintroducesseveralproductionstobeusedbyotherexpressionsyntaxrules:
objectReference:
typeReference
| 'super'
| primaryExpression
;
objectReferencereferstooneofthefollowingthreeoptions:
• Classthatistohandlestaticmembers;
• superthatistoaccessconstructorsdeclaredinthesuperclass,ortheoverriddenmethodversionofthesuperclass;
• primaryExpressionthatistorefertoavariableafterevaluation,unlessthemanneroftheevaluationisalteredby
thechainingoperator‘?.’(seeChainingOperator).
IftheformofprimaryExpressionisthisExpression,thenthepattern“this?.”ishandledasacompile-timeerror.
IftheformofprimaryExpressionissuper,thenthepattern“super?.”ishandledasacompile-timeerror.
Thesyntaxofargumentsispresentedbelow:
arguments:
'(' argumentSequence? ')'
;
argumentSequence:
restArgument
| expression (',' expression)* (',' restArgument)? ','?
;
restArgument:
'...'? expression
;
Theargumentsgrammarrulereferstothelistofcallarguments. Onlythelastargumentcanhavetheformofaspread
expression(seeSpreadExpression).
### 7.1 Evaluation of Expressions

Theresultofaprogramexpressionevaluationdenotesthefollowing:
• Variable(thetermvariableisusedhereinthegeneral,non-terminologicalsensetodenoteamodifiablelvalue
intheleft-handsideofanassignment);or
88 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• Value(resultsfoundelsewhere).
Avariableoravalueareequallyconsideredthevalueoftheexpressionifsuchavalueisrequiredforfurtherevaluation.
Thetypeofanexpressionisdeterminedatcompiletime(seeTypeofExpression).
Expressionscancontainassignments,incrementoperators,decrementoperators,methodcalls,andfunctioncalls. The
evaluationofanexpressioncanproducesideeffectsasaresult.
Constant expressions (see Constant Expressions) are the expressions with values that can be determined at compile
time.
#### 7.1.1 Type of Expression

EveryexpressionintheArkTSprogramminglanguagehasatype. Thetypeofanexpressionisdeterminedatcompile
time.
Inmostcontexts,anexpressionmustbecompatiblewiththetypeexpectedinacontext. Thistypeiscalledtargettype.
Ifnotargettypeisavailableinacontext,thentheexpressioniscalledastandaloneexpression:
let a = expr // no target type is available
1
2
function foo() {
3
expr // no target type is available
4
}
5
Otherwise,theexpressionisnon-standalone:
1
let a: number = expr // target type of 'expr' is number
2
function foo(s: string) {}
3
4
foo(expr) // target type of 'expr' is string
Insomecases,thetypeofanexpressioncannotbeinferred(seeTypeInference)fromtheexpressionitself(seeObject
Literalasanexample). Ifsuchanexpressionisusedasastandaloneexpression,thenacompile-timeerroroccurs:
class P { x: number, y: number }
1
2
let x = { x: 10, y: 10 } // standalone object literal - compile time error
3
let y: P = { x: 10, y: 10 } // OK, type of object literal is inferred
4
Theevaluationofanexpressiontyperequirescompletingthefollowingsteps:
1. Collectinformationfortypeinference(typeannotation,genericconstraints,etc);
2. PerformTypeInference;
3. Iftheexpressiontypeisnotyetinferredatapreviousstep, andtheexpressionisaliteralinthegeneralsense,
includingArrayLiteral,thenanattemptismadetoevaluatethetypefromtheexpressionitself.
Acompile-timeerroroccursifnoneofthesestepsproducesanappropriateexpressiontype.
If the expression type is readonly, then the target type must also be readonly. Otherwise, a compile-time error
occurs:
7.1. EvaluationofExpressions 89
ArkTSSpecification,Release1.2.0
let readonly_array: readonly number[] = [1, 2, 3]
1
2
foo1(readonly_array) // OK
3
foo2(readonly_array) // compile-time error
4
5
function foo1 (p: readonly number[]) {}
6
function foo2 (p: number[]) {}
7
8
let writable_array: number [] = [1, 2, 3]
9
foo1 (writable_array) // OK, as always safe
10
#### 7.1.2 Normal and Abrupt Completion of Expression Evaluation

Eachexpressioninanormalmodeofevaluationrequirescertaincomputationalsteps. Normalmodesofevaluationfor
eachkindofexpressionaredescribedinthefollowingsections.
Anexpressionevaluationcompletesnormallyifallcomputationalstepsareperformedwithoutthrowinganerror.
Onthecontrary,anexpressionevaluationcompletesabruptlyifanerroristhrownintheprocess. Theinformationon
thecauseofanabruptcompletionisprovidedinthevalueattachedtotheerrorobject.
Runtimeerrorscanoccurasaresultofexpressionoroperatorevaluationasfollows:
• Ifthevalueofanarrayindexexpressionisnegative,orgreaterthan,orequaltothelengthofthearray,thenan
arrayindexingexpression(seeArrayIndexingExpression)throwsRangeError.
• Ifthetypeofavaluebeingassignedtoafixed-sizearrayelementisnotasubtypeofanarrayelementtype,then
anAssignmentthrowsArrayStoreError.
• IfaCastExpressionconversioncannotbeperformedatruntime,thenitthrowsClassCastError.
• If a right-hand expression has the zero value, then the integer division or integer remainder (see Division and
Remainder)operatorthrowsArithmeticError.
Anerrorduringtheevaluationofanexpressioncanbecausedbyapossiblehard-to-predictandhard-to-handlelinkage
andvirtualmachineerror.
Abruptcompletionoftheevaluationofasubexpressionresultsinthefollowing:
• Immediateabruptcompletionofanexpressionthatcontainsthesubexpression(iftheevaluationofthecontained
subexpressionisrequiredfortheevaluationoftheentireexpression);and
• Cancellationofallsubsequentstepsofthenormalmodeofevaluation.
Thetermscompletenormallyandcompleteabruptlycanalsodenotenormalandabruptcompletionoftheexecution
ofastatement(seeNormalandAbruptStatementExecution). Astatementcancompleteabruptlyformanyreasonsin
additiontoanerrorbeingthrown.
90 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
#### 7.1.3 Order of Expression Evaluation

Theoperandsofanoperatorareevaluatedfromlefttorightinaccordancewiththefollowingrules:
• Theorderofevaluationdependsontheassignmentoperator(seeAssignment).
• Anyright-handexpressionisevaluatedonlyaftertheleft-handexpressionofabinaryoperatorisfullyevaluated.
• Anypartoftheoperationcanbeexecutedonlyaftereveryoperandofanoperator(exceptconditionaloperators
‘&&’,‘||’,and‘?: ‘)isfullyevaluated.
The execution of a binary operator that is an integer division ‘/’ (see Division), or integer remainder ‘%’ (see
Remainder)canthrowArithmeticErroronlyaftertheevaluationsofbothoperandscompletenormally.
• TheArkTSprogramminglanguagefollowstheorderofevaluationasindicatedexplicitlybyparentheses,andim-
plicitlybytheprecedenceofoperators. ThisruleparticularlyappliesforinfinityandNaNvaluesoffloating-point
calculations. ArkTS considers integer addition and multiplication as provably associative. However, floating-
pointcalculationsmustnotbenaivelyreorderedbecausetheyareunlikelytobecomputationallyassociative(even
thoughtheyappearmathematicallyassociative).
#### 7.1.4 Operator Precedence

Thetablebelowsummarizestheentireinformationontheprecedenceandassociativityofoperators. Eachsectionon
aparticularoperatoralsocontainsdetailedinformation.
Operator Precedence Associativity
grouping () n/a
memberaccessandchaining .?. left-to-right
accessandcall [].()new n/a
postfixincrementanddecrement ++-- n/a
prefixincrementanddecrement,unary ++ -- + - ! ~ typeof await n/a
operators,typeof,await
exponentiation ** right-to-left
multiplicative * / % left-to-right
additive + - left-to-right
cast as left-to-right
shift << >> >>> left-to-right
relational < > <= >= instanceof left-to-right
equality == != left-to-right
bitwiseAND & left-to-right
bitwiseexclusiveOR ^ left-to-right
bitwiseinclusiveOR | left-to-right
logicalAND && left-to-right
logicalOR || left-to-right
null-coalescing ?? left-to-right
ternary condition?whenTrue:whenFalse right-to-left
assignment = += -= %= *= /= &= ^= |= <<= >>= >>>= right-to-left
7.1. EvaluationofExpressions 91
ArkTSSpecification,Release1.2.0
#### 7.1.5 Evaluation of Arguments

Anevaluationofargumentsalwaysprogressesfromlefttorightuptothefirsterror,orthroughtheendoftheexpression;
i.e.,anyargumentexpressionisevaluatedaftertheevaluationofeachargumentexpressiontoitsleftcompletesnormally
(includingcomma-separatedargumentexpressionsthatappearwithinparenthesesinmethodcalls, constructorcalls,
classinstancecreationexpressions,orfunctioncallexpressions).
Iftheleft-handargumentexpressioncompletesabruptly,thennopartoftheright-handargumentexpressionisevalu-
ated.
#### 7.1.6 Evaluation of Other Expressions

These general rules cannot cover the order of evaluation of certain expressions when they from time to time cause
exceptionalconditions. Theorderofevaluationofthefollowingexpressionsrequiresspecificexplanation:
• Classinstancecreationexpressions(seeNewExpressions);
• ResizableArrayCreationExpressions;
• IndexingExpressions;
• Methodcallexpressions(seeMethodCallExpression);
• Assignmentsinvolvingindexing(seeAssignment);
• LambdaExpressions.
### 7.2 Literal

Literals(seeLiterals)denotefixedandunchangingvalues. Typeofaliteralisthetypeofanexpression.
### 7.3 Named Reference

Anexpressioncanhavetheformofanamedreferenceasdescribedbythesyntaxruleasfollows:
namedReference:
qualifiedName typeArguments?
;
Typeofanamedreferenceexpressionisthetypeoftheentitytowhichanamedreferencerefers.
QualifiedName(seeNames)isanexpressionthatconsistsofdot-separatednames. IfqualifiedNameconsistsofasingle
identifier,thenitiscalledasimplename.
Simplenamereferstothefollowing:
• Entitydeclaredinthecurrentmodule;
92 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• Localvariableorparameterofthesurroundingfunctionormethod.
Ifnotasimplename,qualifiedNamereferstothefollowing:
• Entityimportedfromamodule,
• Entityexportedfromanamespace,or
• Memberofsomeclassorinterface,or
• SpecialsyntaxformofRecordIndexingExpression.
IftypeArgumentsareprovided,thenqualifiedNameisavalidinstantiationofthegenericmethodorfunction. Otherwise,
acompile-timeerroroccurs.
Acompile-timeerroralsooccursifanamereferredbyqualifiedNameisoneofthefollowing:
• Undefinedorinaccessible;
• Namedconstructor(seeConstructorNames).
Typeofanamedreferenceisthetypeofanexpression.
Ifanamedreferencereferstoafunctionname,itiscalledFunctionReference. Ifanamedreferencereferstoamethod
name,itiscalledMethodReference.
#### 7.3.1 Function Reference

Afunctionreferencereferstoadeclaredorimportedfunction. Typeofafunctionreferenceisderivedfromthefunction
signature:
function foo(n: number): string { return n.toString() }
1
2
let func = foo // type of func is '(n: number) => string'
let x = func(1) // foo() called via reference
3
AfunctionreferencecanrefertoagenericfunctionbutonlyifExplicitGenericInstantiationsispresent,otherwisea
compile-timeerroroccurs:
function gen<T> (x: T) {}
1
2
let a = gen<string> // ok
3
let b = gen // compile-time error: no explicit type arguments
4
Acompile-timeerroroccursifanoverloadaliasisusedinanamedreference:
function foo1(n: number) {}
1
function foo2(s: string) {}
2
overload foo { foo1, foo2 }
3
4
foo(1) // OK, overload call
5
let x = foo // Error: ref to overload
6
let y = foo2 // ok, ref to foo2
7
7.3. NamedReference 93
ArkTSSpecification,Release1.2.0
#### 7.3.2 Method Reference

Amethodreferencereferstoastaticorinstancemethodofaclassoraninterface. Typeofamethodreferenceisderived
fromthemethodsignature:
class C {
1
static foo(n: number) {}
2
bar (s: string): boolean { return true }
3
}
4
5
// Method reference to a static method
6
7
const m1 = C.foo // type of 'm1' is (n: number) => void
8
// Method reference to an instance method
9
10
const m2 = new C().bar // type of 'm1' is (s: string) => boolean
Ifmethodreferencereferstoaninstancemethod, thatthenamedreferenceisboundedwiththeusedinstanceofthat
classorinterface.
class C {
1
field = 123
2
method(): number { return this.field }
3
}
4
let c1 = new C
5
let c2 = new C
6
7
let m1 = c1.method // 'c1' is bounded
8
let m2 = c2.method // 'c2' is bounded
c1.field = 42
9
console.log (m1(), m2()) // Outputs: 42 123
10
Amethodreferencecanrefertoagenericmethodonlyifagenericinstantiationisexplicitlypresent(seeExplicitGeneric
Instantiations). Otherwise,acompile-timeerroroccurs:
class C {
1
gen<T> (x: T) {}
2
}
3
4
let a = new C().gen<string> // ok
5
let b = new C().gen // compile-time error: no explicit type arguments
6
Acompile-timeerroroccursifamethodoverloadaliasisusedinanamedreference:
class C {
1
foo1(n: number) {}
2
foo2(s: string) {}
3
overload foo { foo1, foo2 }
4
}
5
6
let f = new C().foo // compile-time error
7
94 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
### 7.4 Array Literal

Array literal is an expression that can be used to create an array or tuple in some cases, and to provide some initial
values.
Thesyntaxofarrayliteralispresentedbelow:
arrayLiteral:
'[' expressionSequence? ']'
;
expressionSequence:
expression (',' expression)* ','?
;
Anarrayliteralisacomma-separatedlistofinitializerexpressionsenclosedinsquarebrackets‘[’and‘]’. Atrailing
commaafterthelastexpressioninanarrayliteralisignored:
let x = [1, 2, 3] // ok
1
let y = [1, 2, 3,] // ok, trailing comma is ignored
2
Thenumberofinitializerexpressionsenclosedinsquarebracketsofthearrayinitializerdeterminesthelengthofthe
arraytobeconstructed.
Ifmemoryisallocatedasrequiredforanarrayliteral,thenanarrayofthespecifiedlengthiscreated,andallelements
ofthearrayareinitializedtothevaluesspecifiedbyinitializerexpressions.
Onthecontrary,theevaluationofanarrayliteralexpressioncompletesabruptlyif:
• Notenoughmemoryisavailableforanewarray,andOutOfMemoryErroristhrown;or
• Someinitializationexpressioncompletesabruptly.
Initializerexpressionsareexecutedfromlefttoright. Then’thexpressionspecifiesthevalueofthen-1’thelementof
thearray.
Arrayliteralscanbenested(i.e.,theinitializerexpressionthatspecifiesanarrayelementcanbeanarrayliteralifthat
elementisofarraytype).
Typeofanarrayliteralexpressionisinferredbythefollowingrules:
• Ifacontextisavailable,thentypeisinferredfromthecontext. Ifsuccessful,thentypeofanarrayliteralisthe
inferredtypeT[],Array<T>,ortuple.
• Otherwise,typeisinferredfromthetypesofarrayliteralelements.
Moredetailsofbothcasesarepresentedbelow.
#### 7.4.1 Array Literal Type Inference from Context

Typeofanarrayliteralcanbeinferredfromthecontext,includingexplicittypeannotationofavariabledeclaration,
left-handparttypeofanassignment,callparametertype,ortypeofacastexpression:
let a: number[] = [1, 2, 3] // ok, variable type is used
1
a = [4, 5] // ok, variable type is used
2
(continuesonnextpage)
7.4. ArrayLiteral 95
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
3
function min(x: number[]): number {
4
let m = x[0]
5
for (let v of x)
6
if (v < m)
7
m = v
8
return m
9
}
10
min([1., 3.14, 0.99]); // ok, parameter type is used
11
12
// Array of array initialization
13
type Matrix = number[][]
14
let m: Matrix = [[1, 2], [3, 4], [5, 6]]
15
16
class aClass {}
17
let b1: Array <aClass> = [new aClass, new aClass]
18
let b2: Array <number> = [1, 2, 3]
19
let b3: FixedArray<number> = [1, 2]
20
/* Type of literal is inferred from the context
21
taken from b1, b2 and b3 declarations */
22
Possiblekindsofcontextarerepresentedinthefollowingexample:
let array: number[] = [1, 2, 3] // assignment context
1
function foo (array: number[]) {}
2
foo ([1, 2, 3]) // call context
3
let b = [1, 2, 3] as number[] // casting conversion
4
Allvalidconversionsareappliedtotheinitializerexpression,i.e.,eachinitializerexpressiontypemustbeassignable
(seeAssignability)tothearrayelementtype. Otherwise,acompile-timeerroroccurs.
let value: number = 2
1
let list: Object[] = [1, value, "hello", new Error()] // ok
2
Ifthetypeusedinthecontextisatupletype(seeTupleTypes),andtypesofallliteralexpressionsarecompatiblewith
tupletypeelementsatrespectivepositions,thenanarrayliteralisoftupletype.
let tuple: [number, string] = [1, "hello"] // ok
1
2
let incorrect: [number, string] = ["hello", 1] // compile-time error
3
Ifthetypeusedinthecontextisauniontype(seeUnionTypes),thenitisnecessarytotryinferringthetypeofthearray
literal from its elements (see Array Type Inference from Types of Elements). If successful, then the type so inferred
mustbecompatiblewithoneofthetypesthatformtheuniontype. Otherwise,acompile-timeerroroccurs:
let union_of_arrays_int: int[] | string[] = [1, 2] // OK, literal is int[]
1
// Compatible with union
2
let union_of_arrays: number[] | string[] = [1, 2] // Error, literal is int[]
3
// incompatible with union
4
let incorrect_union_of_arrays: number[] | string[] = [1, 2, "string"]
5
/* Error: (number|string)[] (type of the literal) is not compatible with
6
number[] | string[] (type of the variable)
7
*/
8
96 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
Ifthetypeusedinthecontextisafixed-sizearraytype(seeFixed-SizeArrayTypes), andeachinitializerexpression
typeiscompatiblewiththearrayelementtype,thenanarrayliteralisoffixed-sizearraytype.
let array: FixedArray<number> = [1, 2]
1
Ifthetypeusedinthecontextisareadonlyarray,thenanarrayliteralisofreadonlyarraytype.
#### 7.4.2 Array Type Inference from Types of Elements

Wherenocontextisset,andthusthetypeofanarrayliteralcannotbeinferredfromthecontext(seeTypeofExpression),
the type of array literal [ expr1 , ... , exprN ] is inferred from the initialization expression instead by using the
followingalgorithm:
1. Ifarrayliteral(N==0)includesnoelement,thenthetypeofthearrayliteralcannotbeinferred,andacompile-
timeerroroccurs.
2. Ifatleastoneelementofanexpressiontypecannotbedetermined,thenthetypeofthearrayliteralcannotbe
inferred,andacompile-timeerroroccurs.
3. Ifeachinitializationexpressionisofanumerictype(seeNumericTypes),thenthearrayliteraltypeisnumber[].
4. IfallinitializationexpressionsareofthesametypeT,thenthearrayliteraltypeisT[].
5. Otherwise,thearrayliteraltypeisconstructedastheuniontypeT:sub:1| ... | TN ,whereTi isthetypeof
expr,andthen:
i
• If Ti isaliteraltype,thenitisreplacedforitssupertype;
• IfTi isauniontypecomprisedofliteraltypes,theneachconstituentliteraltypeisreplacedforitssupertype.
• UnionTypesNormalizationisappliedtotheresultantuniontypeaftertheabovereplacements.
type A = number
1
let u : "A" | "B" = "A"
2
3
let a = [] // compile-time error, type cannot be inferred
4
let b = ["a"] // type is string[]
5
let c = [1, 2, 3] // type is number[]
6
let d = ["a" + "b", 1, 3.14] // type is (string | number)[]
7
let e = [u] // type is string[]
8
let f = [(): void => {}, new A()] // type is (() => void | A)[]
9
### 7.5 Object Literal

Objectliteral isanexpressionthatcanbeusedtocreateaclassinstancewithmethodsandfieldswithinitialvalues.
Insomecasesitismoreconvenienttouseanobjectliteral inplaceofaclassinstancecreationexpression(seeNew
Expressions).
Thesyntaxofobjectliteralispresentedbelow:
7.5. ObjectLiteral 97
ArkTSSpecification,Release1.2.0
objectLiteral:
'{' objectLiteralMembers? '}'
;
objectLiteralMembers:
objectLiteralMember (',' objectLiteralMember)* ','?
;
objectLiteralMember:
objectLiteralField
;
objectLiteralField:
identifier ':' expression
;
Anobjectliteralfield consistsofanidentifierandanexpressionasfollows:
class Person {
1
name: string = ""
2
age: number = 0
3
}
4
let b: Person = {name: "Bob", age: 25}
5
let a: Person = {name: "Alice", age: 18, } //ok, trailing comma is ignored
6
let c: Person | number = {name: "Mary", age: 17} // literal will be of type Person
7
Anobjectliteralmethod isacompletedeclarationofapublicmethod. Examplesofobjectliteralswithmethodsare
providedinObjectLiteralofInterfaceType.
TypeofanobjectliteralexpressionisalwayssomeclassCthatisinferredfromthecontext. Atypeinferredfromthe
contextcanbeeitheraclass(seeObjectLiteralofClassType),orananonymousclasscreatedfortheinferredinterface
type(seeObjectLiteralofInterfaceType).
Acompile-timeerroroccursif:
• Typeofanobjectliteralcannotbeinferredfromthecontext(seeTypeofExpressionforanexample);
• Inferredtypeisnotaclassorinterfacetype,orisanabstractclasstype(seeAbstractClasses);
• Inferredtypeisnotaninterfacetype,andanobjectliteralcontainsmethods;
• Contextisauniontype,andanobjectliteralcanbetreatedasthevalueofseveralunioncomponenttypes.
let p = {name: "Bob", age: 25}
1
// compile-time error, type cannot be inferred
2
3
class A { field = 1 }
4
class B { field = 2 }
5
6
let q: A | B = {field: 6}
7
// compile-time error, type cannot be inferred as the literal
8
// fits both A and B
9
98 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
#### 7.5.1 Object Literal of Class Type

IfclasstypeCisinferredfromthecontext,thentypeofanobjectliteralisC:
class Person {
1
name: string = ""
2
age: number = 0
3
}
4
function foo(p: Person) { /*some code*/ }
5
// ...
6
let p: Person = {name: "Bob", age: 25} /* ok, variable type is
7
used */
8
foo({name: "Alice", age: 18}) // ok, parameter type is used
9
Anidentifierineachname-valuepairmustnameafieldofclassC,orafieldofanysuperclassofclassC.
Acompile-timeerroroccursiftheidentifierdoesnotnameanaccessiblememberfield (seeAccessible)intypeC:
class Friend {
1
name: string = ""
2
private nick: string = ""
3
age: number
4
sex?: "male"|"female"
5
}
6
// compile-time error, nick is private:
7
let f: Friend = {name: "Alexander", age: 55, nick: "Alex"}
8
Acompile-timeerroroccursiftypeofanexpressioninaname-valuepair isnotassignable(seeAssignability)tothe
fieldtype:
let f: Friend = {name: 123} /* compile-time error - type of right hand-side
1
is not assignable to the type of the left hand-side */
2
Ifsomeclassfieldshavedefaultvalues(seeDefaultValuesforTypes)orexplicitinitializers(seeVariableandConstant
Declarations),thensuchfieldscanbeskippedintheobjectliteral.
let f: Friend = {} /* OK, as name, nick, age, and sex have either default
1
value or explicit initializer */
2
If an object literal is to use class C, then class C must have a parameterless constructor (explicit or default) that is
accessible(seeAccessible)intheclass-compositecontext.
Acompile-timeerroroccursif:
• Ccontainsnoparameterlessconstructor;or
• Noconstructorisaccessible(seeAccessible).
Thesesituationsarepresentedintheexamplesbelow:
class C {
1
constructor (x: number) {}
2
}
3
// ...
4
let c: C = {} /* compile-time error - no parameterless
5
constructor */
6
7.5. ObjectLiteral 99
ArkTSSpecification,Release1.2.0
class C {
1
private constructor () {}
2
}
3
// ...
4
let c: C = {} /* compile-time error - constructor is not
5
accessible */
6
Ifaclasshasaccessors(seeClassAccessorDeclarations)foraproperty,anditssetterisprovided,thenthisproperty
canbeusedasapartofanobjectliteral. Otherwise,acompile-timeerroroccurs:
class OK {
1
set attr (attr: number) {}
2
}
3
const a: OK = {attr: 42} // OK, as the setter be called
4
5
class Err {
6
get attr (): number { return 42 }
7
}
8
9
const b: Err = {attr: 42} // compile-time error - no setter for 'attr'
#### 7.5.2 Object Literal of Interface Type

IfaninterfacetypeIisinferredfromthecontext,thentypeofanobjectliteralisananonymousclassimplicitlycreated
forinterfaceI:
interface Person {
1
name: string
2
age: number
3
}
4
let b: Person = {name: "Bob", age: 25}
5
Intheexampleabove,typeofbisananonymousclassthatcontainsthesamefieldsastheinterfaceIproperties.
Anypropertiesthatareoptionalcanbeskippedinanobjectliteral. Thevaluesofsuchoptionalpropertiesaresetto
undefinedasfollows:
interface Person {
1
name: string
2
age: number
3
sex?: "male"|"female"
4
}
5
let b: Person = {name: "Bob", age: 25}
6
7
// 'sex' field will have 'undefined' value
Properties that are non-optional cannot be skipped in an object literal, despite some property types having default
values (see Default Values for Types). If a non-optional property (e.g., age in the example above) is skipped, then a
compile-timeerroroccurs.
Acompile-timeerroroccursifanobjectliteralofinterfacetypeintroducesanewmethod:
100 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
interface I {}
1
const i: I = { foo(): void {} } // compile-time error
2
Ifaninterfacehasaccessors(seeInterfaceProperties)forsomeproperty,andthepropertyisusedinanobjectliteral,
thenacompile-timeerroroccurs:
interface I1 {
1
set attr (attr: number)
2
}
3
4
const a: I1 = {attr: 42} /* compile-time error - 'attr' cannot be used
in object literal */
5
6
interface I2 {
7
get attr (): number
8
}
9
10
const b: I2 = {attr: 42} /* compile-time error - 'attr' cannot be used
in object literal */
11
#### 7.5.3 Object Literal of Record Type

GenerictypeRecord<Key, Value>(seeRecordUtilityType)isusedtomappropertiesofatype(typeKey)toanother
type(typeValue). Aspecialformofobjectliteralisusedtoinitializethevalueofsuchtype:
Thesyntaxofrecordliteralispresentedbelow:
recordLiteral:
'{' keyValueSequence? '}'
;
keyValueSequence:
keyValue (',' keyValue)* ','?
;
keyValue:
expression ':' expression
;
ThefirstexpressioninkeyValuedenotesakeyandmustbeoftypeKey. Thesecondexpressiondenotesavalueand
mustbeoftypeValue:
let map: Record<string, number> = {
"John": 25,
"Mary": 21,
}
console.log(map["John"]) // prints 25
interface PersonInfo {
age: number
(continuesonnextpage)
7.5. ObjectLiteral 101
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
salary: number
}
let map: Record<string, PersonInfo> = {
"John": { age: 25, salary: 10},
"Mary": { age: 21, salary: 20}
}
Ifakeyisaunionofliteraltypes,thenallvariantsmustbelistedintheobjectliteral. Otherwise,acompile-timeerror
occurs:
let map: Record<"aa" | "bb", number> = {
"aa": 1,
} // compile-time error: "bb" key is missing
#### 7.5.4 Object Literal Evaluation

TheevaluationofanobjectliteraloftypeC(whereCiseitheranamedclasstypeorananonymousclasstypecreated
fortheinterface)istobeperformedbythefollowingsteps:
• AparameterlessconstructorisexecutedtoproduceaninstancexofclassC.Theexecutionoftheobjectliteral
completesabruptlyifsodoestheexecutionoftheconstructor.
• Name-valuepairsoftheobjectliteralarethenexecutedfromlefttorightinthetextualordertheyoccurinthe
sourcecode. Theexecutionofaname-valuepairincludesthefollowing:
– Evaluationoftheexpression;and
– Assignment of the value of expression to the corresponding field of x as its initial value. This rule also
appliestoreadonlyfields.
Theexecutionofanobjectliteralcompletesabruptlyifsodoestheexecutionofaname-valuepair.
Anobjectliteralcompletesnormallywiththevalueofanewlyinitializedclassinstanceifsodoallname-valuepairs.
### 7.6 Spread Expression

Spread expression can be used only within an array literal (see Array Literal) or argument passing. The expression
mustbeofarraytype(seeArrayTypes)ortupletype(seeTupleTypes). Otherwise,acompile-timeerroroccurs.
Thesyntaxofspreadexpressionispresentedbelow:
spreadExpression:
'...' expression
;
Aspreadexpressionforarraysortuplescanbeevaluatedasfollows:
• Bythecompileratcompiletimeifexpressionisconstant(seeConstantExpressions);
102 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• Atruntimeotherwise.
Anarrayortupleobjectreferredbytheexpressionisbrokenbytheevaluationintoasequenceofvalues. Thissequence
is used where a spread expression is used. It can be an assignment, a call of a function, method, or constructor. A
sequenceoftypesofthesevaluesisthetypeofthespreadexpression.
Aspreadexpressionforarraysisrepresentedintheexamplebelow:
let array1 = [1, 2, 3]
1
let array2 = [4, 5]
2
let array3 = [...array1, ...array2] // spread array1 and array2 elements
3
// while building new array literal at compile time
4
console.log(array3) // prints [1, 2, 3, 4, 5]
5
6
function foo (...array: number[]) {
7
console.log (array)
8
}
9
foo (...array2) // spread array2 elements into arguments of the foo() call
10
11
function run_time_spread_application1 (a1: number[], a2: number[]) {
12
console.log ([...a1, 42, ...a2])
13
// array literal will be built at runtime
14
}
15
run_time_spread_application1 (array1, array2) // prints [1, 2, 3, 42, 4, 5]
16
Aspreadexpressionfortuplesisrepresentedintheexamplebelow:
let tuple1: [number, string, boolean] = [1, "2", true]
1
let tuple2: [number, string] = [4, "5"]
2
// spread tuple1 and tuple2 elements
3
let tuple3: [number, string, boolean, number, string] = [...tuple1, ...tuple2]
4
// while building new tuple object at compile time
5
console.log(tuple3) // prints [1, 2, true, 4, 5]
6
7
function bar (...tuple: [number, string]) {
8
console.log (tuple)
9
}
10
bar (...tuple2) // spread tuple2 elements into arguments of the foo() call
11
12
function run_time_spread_application2 (a1: [number, string, boolean], a2: [number,␣
13
string]) {
˓→
console.log ([...a1, 42, ...a2])
14
// such array literal will be built at runtime
15
}
16
run_time_spread_application2 (tuple1, tuple2) // prints [1, 2, true, 42, 4, "5"]
17
Note. Ifanargumentisspreadatthecallsite,thenanappropriateparametermustbeoftherestkind(seeRestParam-
eter). A compile-time error occurs if an argument is spread into a sequence of ordinary non-optional parameters as
follows:
function foo1 (n1: number, n2: number) // non-rest parameters
1
{ ... }
2
let an_array = [1, 2]
3
foo1 (...an_array) // compile-time error
4
5
(continuesonnextpage)
7.6. SpreadExpression 103
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
function foo2 (n1: number, n2: string) // non-rest parameters
6
{ ... }
7
let a_tuple: [number, string] = [1, "2"]
8
foo2 (...a_tuple) // compile-time error
9
### 7.7 Parenthesized Expression

Thesyntaxofparenthesizedexpressionispresentedbelow:
parenthesizedExpression:
'(' expression ')'
;
Typeandvalueofaparenthesizedexpressionarethesameasthoseofthecontainedexpression.
### 7.8 this Expression

Thesyntaxofthisexpressionispresentedbelow:
thisExpression:
'this'
;
Thekeyword thiscanbeusedasanexpressioninthebodyofaninstancemethodofaclass(seeMethodBody)or
aninterface(seeDefaultInterfaceMethodDeclarations). Acorrespondingclassorinterfacetypeisthetypeofthis
expression. Ifamethodisdeclaredinanobjectliteral(seeObjectLiteral),thenthetypeoftheobjectliteralisthetype
of this.
Thekeywordthiscanbeusedinalambdaexpressiononlyifitisallowedinthecontextinwhichthelambdaexpression
occurs. Thetypeofthisisthetypeofaclassoraninterfaceinwhichitisdeclared,butnotthetypeofthesurrounding
objectliteraltype,ifany.
The keyword this in a direct call expression this( arguments ) can only be used in an explicit constructor call
statement(seeExplicitConstructorCall).
Thekeywordthiscanalsobeusedinthebodyofafunctionwithreceiver(seeFunctionswithReceiver). Thetypeof
thisexpressionisthedeclaredtypeoftheparameterthisinafunction.
Acompile-timeerroroccursifthekeywordthisappearselsewhere.
Thekeywordthisusedasaprimaryexpressiondenotesavaluethatisareferencetothefollowing:
• Objectforwhichtheinstancemethodiscalled;or
• Objectbeingconstructed.
Theparameterthisinalambdabodyandinthesurroundingcontextdenotethesamevalue.
104 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
TheclassoftheactualobjectreferredtoatruntimecanbeTif Tisaclasstype,orasubclassof T(seeSubtyping).
Thesemanticsof thisindifferentcontextsisrepresentedintheexamplebelow:
interface anInterface {
1
method() {
2
3
this // type of 'this' is anInterface
}
4
}
5
class aClass implements anInterface {
6
method() {
7
8
this // type of 'this' is aClass
}
9
field = (): void => {
10
11
this // type of 'this' is aClass
}
12
}
13
class AnotherClass {
14
anotherMethod() {
15
const obj: aClass = { // Object literal
16
method () {
17
18
this // type of 'this' is aClass
},
19
field: (): void => {
20
21
this // type of 'this' is AnotherClass
}
22
}
23
}
24
}
25
### 7.9 Field Access Expression

Fieldaccessexpressioncanaccessafieldofanobjecttowhichanobjectreferencerefers. Theobjectreferencecan
havedifferentformsasdescribedindetailinAccessingCurrentObjectFieldsandinAccessingSuperClassProperties.
Thesyntaxoffieldaccessexpressionispresentedbelow:
fieldAccessExpression:
objectReference ('.' | '?.') identifier
;
A field access expression that contains ‘?.’ (see Chaining Operator) is called safe field access because it handles
nullishobjectreferencessafely.
Ifobjectreferenceevaluationcompletesabruptly,thensodoestheentirefieldaccessexpression.
An object reference used to access a field must be a non-nullish reference type T. Otherwise, a compile-time error
occurs.
A field access expression is valid if the identifier refers to an accessible member field (see Accessible) in type T. A
compile-timeerroroccursotherwise.
7.9. FieldAccessExpression 105
ArkTSSpecification,Release1.2.0
Typeofafieldaccessexpressionisthetypeofamemberfield.
#### 7.9.1 Accessing Current Object Fields

Theresultofafieldaccessexpressioniscomputedatruntimeasdescribedbelow.
a. Staticfieldaccess(objectReferenceisevaluatedintheformtypeReference)
TheevaluationoftypeReferenceisperformed. Theresultofafieldaccessexpressionofastaticfieldinaclassisas
follows:
• variableifthefieldisnotreadonly. Theresultantvaluecanbechangedlater.
• valueifthefieldisreadonly,exceptwherefieldaccessoccursinainitializerblock(seeStaticInitialization).
b. Instancefieldaccess(objectReferenceisevaluatedintheformprimaryExpression)
TheevaluationofprimaryExpressionisperformed. Theresultoffieldaccessexpressionofaninstancefieldinaclass
orinterfaceisasfollows:
• variableifthefieldisnotreadonly. Theresultantvaluecanbechangedlater.
• valueifthefieldisreadonly,exceptwherefieldaccessoccursinaconstructor(seeConstructorDeclaration).
OnlytheprimaryExpressiontype(notclasstypeofanactualobjectreferredatruntime)isusedtodeterminethefield
tobeaccessed.
#### 7.9.2 Accessing SuperClass Properties

Theformsuper.identifierisvalidwhenaccessingthesuperclasspropertyviaaccessor(seeClassAccessorDec-
larations). Acompile-timeerroroccursifidentifierin‘super.identifier’denotesafield.
class Base {
1
get property(): number { return 1 }
2
set property(p: number) { }
3
field = 1234
4
}
5
class Derived extends Base {
6
get property(): number { return super.property } // OK
7
set property(p: number) { super.property = 42 } // OK
8
foo () {
9
super.field = 42 // compile-time error
10
console.log (super.field) // compile-time error
11
}
12
}
13
106 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
### 7.10 Method Call Expression

Amethodcallexpressioncallsastaticorinstancemethodofaclassoraninterface. Dynamicdispatch(seeDispatch)
isusedduringprogramexecutiontoperformacallincaseofaninstancemethod.
Thesyntaxofmethodcallexpressionispresentedbelow:
methodCallExpression:
objectReference ('.' | '?.') identifier typeArguments? arguments block?
;
The syntax form that has a block associated with the method call is a special form called trailing lambda call (see
TrailingLambdasfordetails).
Amethodcallwith‘?.’(seeChainingOperator)iscalledasafemethodcallbecauseithandlesnullishvaluessafely.
Thereareseveralstepsthatdetermineandcheckthemethodtobecalledatcompiletime(seeStep1: SelectionofType
toUse,Step2: SelectionofMethod,andStep3: CheckingMethodModifiers).
#### 7.10.1 Step 1: Selection of Type to Use

Theobjectreferenceisusedtodeterminethetypeinwhichtosearchforthemethod. Threeformsofobjectreference
arepossible:
FormofObjectReference TypetoUse
typeReference TypedenotedbytypeReference.
expressionoftypeT Tif Tisaclass,interface,orunion;T’sconstraint(TypeParameterConstraint)
if Tisatypeparameter. Acompile-timeerroroccursotherwise.
super Thesuperclassoftheclassthatcontainsthemethodcall.
#### 7.10.2 Step 2: Selection of Method

Afterthetypetouseisknown,themethodtocallmustbedetermined. Ifamethodnameinthecallrefersanoverload
declaration(seeOverloadDeclarations),thenOverloadResolutionisusedtoselectthemethodtocall. Acompile-time
erroroccursifnomethodisavailabletocall.
#### 7.10.3 Step 3: Checking Method Modifiers

Inthisstep,thesinglemethodtocallisknown,andthefollowingsetofsemanticchecksmustbeperformed:
• IfthemethodcallhastheformtypeReference.identifier,thentypeReferencereferstoaclass,andthe
methodmustbedeclaredstatic. Otherwise,acompile-timeerroroccurs.
7.10. MethodCallExpression 107
ArkTSSpecification,Release1.2.0
• If the method call has the form expression.identifier, then the method must not be declared static.
Otherwise,acompile-timeerroroccurs.
• Ifthemethodcallhastheformsuper.identifier,thenthemethodmustnotbedeclaredabstractorstatic.
Otherwise,acompile-timeerroroccurs.
Acompile-timeerroroccursifamethodhasatleastoneparameterorreturntypeofthetypeFixedArrayparameterized
with a type parameter and method call expression leads to instantiation of the type FixedArray with the predefined
valuetype(seeValueTypes).
#### 7.10.4 Type of Method Call Expression

Typeofamethodcallexpressionisthereturntypeofthemethod.
class A {
1
static method() { console.log ("Static method() is called") }
2
method() { console.log ("Instance method() is called") }
3
}
4
5
6
let x = A.method() // compile-time error as void cannot be used as type annotation
7
A.method () // OK
8
let y = new A().method() // compile-time error as void cannot be used as type annotation
9
new A().method() // OK
10
### 7.11 Function Call Expression

Functioncallexpressionisusedtocallafunction(seeFunctionDeclarations),avariableofafunctiontype(Function
Types),oralambdaexpression(seeLambdaExpressions).
Thesyntaxoffunctioncallexpressionispresentedbelow:
functionCallExpression:
expression ('?.' | typeArguments)? arguments block?
;
A special syntactic form that contains a block associated with the function call is called trailing lambda call (see
TrailingLambdasfordetails).
Acompile-timeerroroccursiftheexpressiontypeisoneofthefollowing:
• Differentthanthefunctiontype;
• Nullishtypewithout‘?.’(seeChainingOperator).
Iftheoperator‘?.’(seeChainingOperator)ispresent,andtheexpressionevaluatestoanullishvalue,then:
• Argumentsarenotevaluated;
• Callisnotperformed;and
108 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• ResultoffunctionCallExpressionisnotproducedasaconsequence.
Thefunctioncallissafebecauseithandlesnullishvaluesproperly.
If the form of expression in the call is qualifiedName, and qualifiedName refers an overload declaration (Overload
Declarations),thenOverloadResolutionisusedtoselectthefunctiontocall.
Acompile-timeerroroccursifnofunctionisavailabletocall.
Acompile-timeerroroccursifafunctionhasatleastoneparameterorreturntypeofthetypeFixedArrayparameterized
with a type parameter and function call expression leads to instantiation of the type FixedArray with the predefined
valuetype(seeValueTypes).
SemanticcheckforcallisperformedinaccordancewithCompatibilityofCallArguments.
Variousformsoffunctioncallsarerepresentedintheexamplebelow:
function foo() { console.log ("Function foo() is called") }
1
foo() // function call uses function name to call it
2
3
call (foo) // top-level function passed
4
call ((): void => { console.log ("Lambda is called") }) // lambda is passed
5
call (A.method) // static method
6
call ((new A).method) // instance method is passed
7
8
class A {
9
static method() { console.log ("Static method() is called") }
10
method() { console.log ("Instance method() is called") }
11
}
12
13
function call (callee: () => void) {
14
callee() // function call uses parameter name to call any functional object passed␣
15
as an argument
˓→
}
16
17
((): void => { console.log ("Lambda is called") }) () // function call uses lambda␣
18
expression to call it
˓→
19
let x = foo() // compile-time error as void cannot be used as type annotation
20
Typeofafunctioncallexpressionisthereturntypeofthefunction.
### 7.12 Indexing Expressions

Indexing expressions are used to access elements of arrays (see Array Types), strings (see Type string), and Record
instances (see Record Utility Type). Indexing expressions can also be applied to instances of indexable types (see
IndexableTypes).
Thesyntaxofindexingexpressionispresentedbelow:
indexingExpression:
expression ('?.')? '[' expression ']'
;
7.12. IndexingExpressions 109
ArkTSSpecification,Release1.2.0
Anyindexingexpressionhastwosubexpressionsasfollows:
• Objectreferenceexpressionbeforetheleftbracket;and
• Indexexpressioninsidethebrackets.
Iftheoperator‘?.’(seeChainingOperator)ispresentinanindexingexpression,then:
• Ifanobjectreferenceexpressionisnotofanullishtype,thenthechainingoperatorhasnoeffect.
• Otherwise,objectreferenceexpressionmustbecheckedtonullishvalue. Ifthevalueisundefinedornull,then
theevaluationoftheentiresurroundingprimaryexpressionstops. Theresultoftheentireprimaryexpressionis
thenundefined.
Ifno‘?.’ispresentinanindexingexpression,thenobjectreferenceexpressionmustbeofarraytypeorRecordtype.
Otherwise,acompile-timeerroroccurs.
#### 7.12.1 Array Indexing Expression

Indexexpressionforarrayindexingmustbeoneofintegertypes,namelybyte,short,orint. Otherwise,acompile-
timeerroroccurs.
Theconversionof byteand shorttypes(seeWideningNumericConversions)isperformedonanindexexpression
toensurethattheresultanttypeisint. Otherwise,acompile-timeerroroccurs.
Othernumerictypes(long,float,anddouble/number)mustbeconvertedexplicitlybyapplyingthemethodsdefined
intheclassesoftheStandardLibrary.
const a = ["Alice", "Bob", "Carol"]
1
function demo (l: long, f: float, d: double, n: number) {
2
console.log (
3
a[l.toInt()], a[f.toInt()],
4
a[d.toInt()], a[n.toInt()]
5
) // OK to access array using index expression conversion methods
6
}
7
Ifthechainingoperator‘?.’(seeChainingOperator)ispresent,andafteritsapplicationthetypeofobjectreferenceex-
pressionisanarraytype,thenitmakesavalidarrayreferenceexpression,andthetypeofthearrayindexingexpression
isT.
TheresultofanarrayindexingexpressionisavariableoftypeT(i.e.,anelementofthearrayselectedbythevalueof
thatindexexpression).
It is essential that, if type T is a reference type, then the fields of array elements can be modified by changing the
resultantvariablefields:
let names: string[] = ["Alice", "Bob", "Carol"]
1
console.log(names[1]) // prints Bob
2
names[1] = "Martin"
3
console.log(names[1]) // prints Martin
4
5
console.log (names["1"]) // compile-time error as index of non-numeric type
6
7
class RefType {
8
field: number = 42
9
(continuesonnextpage)
110 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
10
const objects: RefType[] = [new RefType(), new RefType()]
11
const obj = objects [1]
12
obj.field = 777 // change the field in the array element
13
console.log(objects[0].field) // prints 42
14
console.log(objects[1].field) // prints 777
15
16
let an_array = [1, 2, 3]
17
let element = an_array [3.5] // compile-time error as index is not integer
18
function foo (index: number) {
19
let element = an_array [index] // compile-time error as index is not integer
20
}
21
Anarrayindexingexpressionevaluatedatruntimebehavesasfollows:
• Objectreferenceexpressionisevaluatedfirst.
• Iftheevaluationcompletesabruptly,thensodoestheindexingexpression,andtheindexexpressionisnoteval-
uated.
• Iftheevaluationcompletesnormally, thentheindexexpressionisevaluated. Theresultantvalueoftheobject
referenceexpressionreferstoanarray.
• If the index expression value of an array is less than zero, greater than or equal to that array’s length, then
RangeErroristhrown.
• Otherwise,theresultofthearrayaccessisatypeTvariablewithinthearrayselectedbythevalueoftheindex
expression.
function setElement(names: string[], i: int, name: string) {
1
2
names[i] = name // runtime error, if 'i' is out of bounds
}
3
#### 7.12.2 String Indexing Expression

Index expression for string indexing must be of one of integer types, namely byte, short, or int. The same rules
applyasinArrayIndexingExpression.
Iftheindexexpressionvalueofastringislessthanzero,greaterthanorequaltothatstring’slength,thenRangeError
isthrown.
console.log("abc"[1]]) // prints: b
1
console.log("abc"[3]]) // runtime exception
2
Theresultofastringindexingexpressionisavalueof stringtype.
Note. Stringvalueisimmutable,andisnotallowedtochangeavalueofastringelementbyindexing.
let x = "abc"
1
x[1] = "d" // compile-time error, string value is immutable
2
7.12. IndexingExpressions 111
ArkTSSpecification,Release1.2.0
#### 7.12.3 Record Indexing Expression

Indexing expression for a type Record<Key, Value> (see Record Utility Type) allows getting or setting a value of
typeValueatanindexspecifiedbytheexpressionoftypeKey.
Thefollowingtwocasesaretobeconsideredseparately:
1. TypeKeyisaunionthatcontainsliteraltypesonly;
2. Othercases.
Case1. IftypeKeyisaunionthatcontainsliteraltypesonly,thenanindexexpressioncanonlybeoneoftheliterals
listedinthetype. TheresultoftheindexingexpressionisoftypeValue.
type Keys = 'key1' | 'key2' | 'key3'
1
2
let x: Record<Keys, number> = {
3
'key1': 1,
4
'key2': 2,
5
'key3': 4,
6
}
7
let y = x['key2'] // y value is 2
8
Acompile-timeerroroccursifanindexexpressionisnotavalidliteral:
console.log(x['key4']) // compile-time error
1
x['another key'] = 5 // compile-time error
2
Thecompilerguaranteesthatanobjectof Record<Key, Value>forthistypeKeycontainsvaluesforallKeykeys.
Case2. Anindexexpressionhasnorestriction. TheresultofanindexingexpressionisoftypeValue | undefined.
let x: Record<number, string> = {
1
1: "hello",
2
2: "buy",
3
}
4
5
function foo(n: number): string | undefined {
6
return x[n]
7
}
8
9
function bar(n: number): string {
10
let s = x[n]
11
if (s == undefined) { return "no" }
12
return s!
13
}
14
15
foo(3) // prints "undefined"
16
bar(3) // prints "no"
17
18
let y = x[3]
19
Typeofyinthecodeaboveisstring | undefined. Thevalueofyisundefined.
Anindexingexpressionevaluatedatruntimebehavesasfollows:
112 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• Objectreferenceexpressionisevaluatedfirst.
• Iftheevaluationcompletesabruptly,thensodoestheindexingexpression,andtheindexexpressionisnoteval-
uated.
• Iftheevaluationcompletesnormally, thentheindexexpressionisevaluated. Theresultantvalueoftheobject
referenceexpressionreferstoarecordinstance.
• Iftherecordinstancecontainsakeydefinedbytheindexexpression,thentheresultisthevaluemappedtothe
key.
• Otherwise,theresultistheliteralundefined.
### 7.13 Chaining Operator

Thechainingoperator‘?.’isusedtoeffectivelyaccessvaluesofnullishtypes. Itcanbeusedinthefollowingcontexts:
• FieldAccessExpression,
• MethodCallExpression,
• FunctionCallExpression,
• IndexingExpressions.
Ifthevalueoftheexpressiontotheleftof‘?.’isundefinedor null,thentheevaluationoftheentiresurrounding
primaryexpressionstops. Theresultoftheentireprimaryexpressionisthenundefined. Thusthetypeoftheentire
primaryexpressionistheunionundefined|non-nullishtypeoftheentireprimaryexpression:
class Person {
1
name: string
2
spouse?: Person = undefined
3
constructor(name: string) {
4
this.name = name
5
}
6
}
7
8
let bob = new Person("Bob")
9
console.log(bob.spouse?.name) // prints "undefined"
10
// type of bob.spouse?.name is undefined|string
11
12
bob.spouse = new Person("Alice")
13
console.log(bob.spouse?.name) // prints "Alice"
14
// type of bob.spouse?.name is undefined|string
15
Ifanexpressionisnotofanullishtype,thenthechainingoperatorhasnoeffect.
A compile-time error occurs if a chaining operator is placed in the context where a variable is expected, e.g., in the
left-hand-sideexpressionofanassignment(seeAssignment)orexpression(seePostfixIncrement,PostfixDecrement,
PrefixIncrementorPrefixDecrement).
7.13. ChainingOperator 113
ArkTSSpecification,Release1.2.0
### 7.14 New Expressions

Therearetwosyntacticalformsofthenewexpression:
newExpression:
newClassInstance
| newArrayInstance
;
Typeofanewexpressionisetherclassorarray.
Anewclassinstanceexpressioncreatesanewobjectthatisaninstanceofthespecifiedclassanditisdescribedinfull
detailsbelow.
ThecreationofarrayinstancesisanexperimentalfeaturediscussedinResizableArrayCreationExpressions.
Thesyntaxofnewclassinstanceexpressionispresentedbelow:
newClassInstance:
'new' typeArguments? typeReference arguments?
;
Class instance creation expression specifies a class to be instantiated. It optionally lists all actual arguments for the
constructor.
class A {
1
constructor(p: number) {}
2
}
3
4
new A(5) // create an instance and call constructor
5
const a = new A(6) /* create an instance, call constructor and store
6
7
created and initialized instance in 'a' */
Classinstancecreationexpressioncanthrowanerror(seeErrorHandling,ConstructorDeclaration).
WhenaclassinstancecreationexpressionreferstoclassesFixedArray,Array,orderivedclassesofArrayinstantiated
withanarrayelementtypeofsomeclasstypethenitturnsouttobeaspecialformofarraycreationexpression. Andin
casewhensucharraycreationexpressiondefinesanumberofelementsofthecreatedarrayitleadstoacompile-time
errorifthetypeofanarrayelement:
• referstoaclassthatcontainsneitheranaccessible(seeAccessible)parameterlessconstructornoraconstructor
withallparametersofthesecondformofoptionalparameters(seeOptionalParameters);or
• hasnodefaultvalue.
Thesamerestrictionappliestoref:ResizableArrayCreationExpressions.
class A<T> {
1
foo () {
2
const a1 = new Array<T> (5) // Array with 5 elements of type T cannot be created
3
const a1 = new FixedArray<T> (5) // Array with 5 elements of type T cannot be␣
4
created
˓→
}
5
}
6
Theexecutionofaclassinstancecreationexpressionisperformedasfollows:
• Newinstanceofclassiscreated;
114 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• Constructorofclassiscalledtofullyinitializethecreatedinstance.
The validity of the constructor call is similar to the validity of the method call as discussed in Step 2: Selection of
Method,exceptthecasesdiscussedinConstructorBody.
Acompile-timeerroroccursif typeReferenceisatypeparameter.
Note. Ifaclassinstancecreationexpressionwithnoargumentisusedasobjectreferenceinamethodcallexpression,
thenemptyparentheses‘()’aretobeused.
class A { method() {} }
1
2
new A.method() // compile-time error
3
new A().method() // OK
4
(new A).method() // OK
5
let a = new A // OK
6
### 7.15 InstanceOf Expression

Thesyntaxofinstanceofexpressionispresentedbelow:
instanceOfExpression:
expression 'instanceof' type
;
Anyinstanceofexpressionintheformexpr instanceof Tisoftypeboolean.
TheresultofaninstanceofexpressionistrueiftheactualtypeofevaluatedexprisasubtypeofT(seeSubtyping).
Otherwise,theresultisfalse.
Acompile-timeerroroccursiftypeTisnotretainedbyTypeErasure.
Generictype(seeGenerics)intheformoftypename(seeTypeReferences)canbeusedasToperandofaninstanceof
expression. Inthiscase,thecheckisperformedagainstthetypename,andtypeparametersareignored. Instantiated
generictypes(seeExplicitGenericInstantiations)cannotbeusedbecausetheToperandofaninstanceofmustbe
retainedbyTypeErasure.
class C<T> {
1
foo() {
2
console.log(this instanceof C) // true
3
console.log(this instanceof C<T>) // compile-time error
4
}
5
}
6
7
let c = new C<number>
8
c.foo()
9
Thetypeofaninstanceofexpressionisusedforsmartcast(seeSmartTypes)ifapplicable.
7.15. InstanceOf Expression 115
ArkTSSpecification,Release1.2.0
### 7.16 Cast Expression

Thesyntaxofcastexpressionisasfollows:
castExpression:
expression 'as' type
;
Castexpressionintheformexpr as targetappliesthecastoperatorastoexprbyissuingthevalueofaspecified
targettype. Thus,thetypeofacastexpressionisalwaysthetargettype.
class X {}
1
2
let x1 : X = new X()
3
let ob : Object = x1 as Object // Object is the target type
4
let x2 : X = ob as X // X is the target type
5
Acompile-timeerroroccursifthetargettypeistypenever:
1 as never // compile-time error
1
Acompile-timeerroroccursif targettypeisnotpreservedbyTypeErasure.
Twospecificcasesofacastexpressionaredescribedinthesectionsbelow:
• Type Inference in Cast Expression if expr is a numeric literal (see Numeric Literals), an Array Literal, or an
ObjectLiteral;
• RuntimeCheckinginCastExpressionotherwise.
Ifnoneofconditionsstatedinthesesectionsaresatisfied,thenacompile-timeerroroccurs.
#### 7.16.1 Type Inference in Cast Expression

Thefollowingcombinationsof exprandtargetareconsideredfortheexpr as targetexpression:
• exprisanumericliteral,seeTypeInferenceforNumericLiteralsfordetail;
• expr is an Array Literal, and target is an array type or a tuple type (see Array Literal Type Inference from
Contextfordetail);
• exprisanObjectLiteral,andtargetisclasstype,interfacetype,orRecordUtilityType(seethesubsections
ofObjectLiteralfordetail).
This kind of a cast expression results in inferring the target type for expr. A compile-time error can occur when
processingacastexpression(seecorrespondingsectionsfordetail),butthisexpressionnevercausesaruntimeerror
byitself. However,theevaluationofarrayliteralelementsorobjectliteralpropertiescancausearuntimeerror.
Castingfornumericliteralsisrepresentedintheexamplebelow:
let x = 1 as byte // ok
1
let y = 128 as byte // compile-time error
2
Castingforarrayliteralsisrepresentedintheexamplebelow:
116 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
let a = [1, 2] as double[] // ok, [1.0, 2.0]
1
let b = [1, 2] as double // compile-time error, wrong target type
2
let c = [1, "cc"] as double[] // compile-time error, wrong element type
3
let d = [1, "cc"] as [double, string] // ok, cast to the tuple type
4
let e = [1.0, "cc"] as [int, string] // compile-time error, wrong element type
5
Note. Assignabilitycheckisappliedtotheelementsofanarrayliteral.
ExampleswithobjectliteralsareprovidedinObjectLiteral.
#### 7.16.2 Runtime Checking in Cast Expression

Ifnoneofthepreviouskindsofcastexpressioncanbeapplied,thenexpr as targetchecksifthetypeof exprisa
subtypeof target(seeSubtyping).
Iftheactualtypeof exprisasubtypeof target(seeSubtyping),thentheresultofanasexpressionistheresultof
theevaluatedexpr. Otherwise,ClassCastErroristhrown.
If targettypeisnotpreservedbyTypeErasure,thenthecheckisperformedagainstaneffectivetypeofthetarget
type. Astheeffectivetypeislessspecificthantargetinthecasedescribed,theusageoftheresultingvaluecancause
typeviolation,andClassCastErroristhrownasaconsequence(seeTypeErasurefordetail).
Semantically,acastexpressionofthiskindiscoupledtightlywithInstanceOfExpressionasfollows:
• Iftheresultof x instanceof Tistrue,thenx as Tnevercausesaruntimeerror;
• Ifx instanceof Tcausesacompile-timeerrorasaresultofTypeErasure,thenx as Talsocausesacompile-
timeerror.
• Ifotherwisetheresultofx instanceof Tisfalse,thenx as TcausesClassCastErrorthrownatruntime.
Thissituationisrepresentedinthefollowingexample:
function foo (x: Object) {
1
x as string
2
}
3
4
foo("aa") // OK
5
6
foo(1) // runtime error is thrown in foo by 'as' operator application
InstanceOfExpressioncanbeusedtopreventruntimeerrors. Moreover, theInstanceOfExpressionmakescastcon-
versionunnecessaryinmanycasesassmartcastisapplied(seeSmartTypes):
class Person {
1
name: string
2
constructor (name: string) { this.name = name }
3
}
4
5
function printName(x: Object) {
6
if (x instanceof Person) {
7
8
// no need to cast, type of 'x' is 'Person' here
console.log(x.name)
9
} else {
10
(continuesonnextpage)
7.16. CastExpression 117
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
console.log("not a Person")
11
}
12
}
13
14
printName(new Person("Bob")) // output: Bob
15
printName(1) // output: not a Person
16
### 7.17 TypeOf Expression

Thesyntaxoftypeofexpressionispresentedbelow:
typeOfExpression:
'typeof' expression
;
Anytypeofexpressionisoftypestring.
Iftypeofexpressionreferstoanameofanoverloadedfunctionormethod,thenacompile-timeerroroccurs.
Theevaluationofatypeofexpressionstartswiththeexpressionevaluation. Ifthisevaluationcausesanerror,then
thetypeofexpressionevaluationterminatesabruptly. Otherwise,thevalueofa typeof expressionisdefinedas
follows:
1. ThevalueofaTypeOfexpressionisknownatcompiletime
118 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
ExpressionType TypeOfResult CodeExample
string “string”
let s: string = ...
typeof s
boolean “boolean”
let b: boolean = ...
typeof b
bigint “bigint”
let b: bigint = ...
typeof b
anyclassorinterface “object”
let a: Object = ...
typeof a
anyfunctiontype “function”
let f: () => void = ...
typeof f
undefined “undefined”
typeof undefined
null “object”
typeof null
T|null, when T is a class (but not “object”
Object-seenexttable),interfaceor
class C {}
array
let x: C | null = ...
typeof x
enumerationtype nameofenumerationbasetype
enum C {R, G, B}
let c: C = ...
typeof c // "int"
number,double “number”
let n: number = ...
typeof n
Othernumerictypes: “byte”, “short”, “int”, “long” or
byte,short,int,long,float “float”,dependingontypeofexpres-
let x: byte = ...
sion
typeof x // "byte"
char “char”
let x: char = ...
typeof x
2. ThevalueofaTypeOfexpressionisdeterminedatruntime
Theresultisthenameofanactualtypeusedatruntimeforthefollowingexpressiontypes:
7.17. TypeOf Expression 119
ArkTSSpecification,Release1.2.0
ExpressionType CodeExample
Object
function f(o: Object) {
typeof o
}
uniontype
function f(p:A|B) {
typeof p
}
typeparameter
class A<T|null|undefined> {
f: T
m() {
typeof this.f
}
constructor(p:T) {
this.f = p
}
}
### 7.18 Ensure-Not-Nullish Expression

Ensure-not-nullish expression is a postfix expression with the operator ‘!’. An ensure-not-nullish expression in the
expressione! checkswhethereofanullishtype(seeNullishTypes)evaluatestoanullishvalue.
Thesyntaxofensure-not-nullishexpressionispresentedbelow:
ensureNotNullishExpression:
expression '!'
;
Iftheexpressioneisnotofanullishtype,thentheoperator‘!’hasnoeffect.
If the result of the evaluation of e is not equal to null or undefined, then the result of e! is the outcome of the
evaluationofe.
Iftheresultoftheevaluationofeisequaltonullorundefined,thenNullPointerErroristhrown.
Typeofensure-not-nullishexpressionisthenon-nullishvariantoftypeofe.
120 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
### 7.19 Nullish-Coalescing Expression

Nullish-coalescingexpressionisabinaryexpressionthatusestheoperator‘??’.
Thesyntaxofnullish-coalescingexpressionispresentedbelow:
nullishCoalescingExpression:
expression '??' expression
;
Anullish-coalescingexpressioncheckswhethertheevaluationoftheleft-hand-sideexpressionequalsthenullishvalue:
• Ifso,thentheright-hand-sideexpressionevaluationistheresultofanullish-coalescingexpression.
• Ifnotso,thentheresultoftheleft-hand-sideexpressionevaluationistheresultofanullish-coalescingexpression,
andtheright-hand-sideexpressionisnotevaluated(theoperator‘??’isthuslazy).
Thetypeofanullish-coalescingexpressionisanormalizeduniontype(seeUnionTypes)formedfromthefollowing:
• Non-nullishvariantofthetypeoftheleft-hand-sideexpression;and
• Typeoftheright-hand-sideexpression.
Thesemanticsofanullish-coalescingexpressionisrepresentedinthefollowingexample:
let x = lhs_expression ?? rhs_expression
1
2
let x$ = lhs_expression
3
if (x$ == null) {x = rhs_expression} else x = x$!
4
5
// Type of x is NonNullishType(lhs_expression)|Type(rhs_expression)
6
Acompile-timeerroroccursifthenullish-coalescingoperatorismixedwithconditional-andorconditional-oroperators
withoutparentheses.
### 7.20 Unary Expressions

Thesyntaxofunaryexpressionispresentedbelow:
unaryExpression:
expression '++'
| expression '--'
| '++' expression
| '--' expression
| '+' expression
| '-' expression
| '~' expression
| '!' expression
;
Allexpressionswithunaryoperators(exceptpostfixincrementandpostfixdecrementoperators)groupright-to-leftfor
‘~+x’tohavethesamemeaningas‘~(+x)’.
7.19. Nullish-CoalescingExpression 121
ArkTSSpecification,Release1.2.0
ThetypeofunaryExpressionisnotnecessarilythesameasthetypeoftheexpressionprovided. Furtherinthetext,the
typeofunaryExpressionisstatedexplicitlyforeachunaryoperator.
#### 7.20.1 Postfix Increment

Postfixincrementexpressionisanexpressionfollowedbytheincrementoperator‘++’.
Theexpressionmustbeleft-hand-sideexpression(seeLeft-Hand-SideExpressions),soitdenotesavariable.
A compile-time error occurs if type of the the expression is not convertible (see Implicit Conversions) to a numeric
type(seeNumericTypes).
Typeofapostfixincrementexpressionisthetypeofthevariable. Theresultofapostfixincrementexpressionisavalue,
notavariable.
Iftheevaluationoftheoperandexpressioncompletesnormallyatruntime,then:
• Thevalue1isaddedtothevalueofthevariablebyusingnecessaryconversions(seeNumericCastingConver-
sions);and
• Thesumisstoredbackintothevariable.
Otherwise,thepostfixincrementexpressioncompletesabruptly,andnoincrementationoccurs.
Thevalueofthepostfixincrementexpressionisthevalueofthevariablebeforeanewvalueisstored.
#### 7.20.2 Postfix Decrement

Postfixdecrementexpressionisanexpressionfollowedbythedecrementoperator‘--’. Theexpressionmustbeleft-
hand-sideexpression(seeLeft-Hand-SideExpressions).
Acompile-timeerroroccursiftypeoftheexpressionisnotconvertible(seeImplicitConversions)toanumerictype
(seeNumericTypes).
Type ofa postfixdecrement expressionis thetype ofthe variable. The resultof apostfix decrement expressionis a
value,notavariable.
Ifevaluationoftheoperandexpressioncompletesatruntime,then:
• Thevalue1issubtractedfromthevalueofthevariablebyusingnecessaryconversions(seeNumericCasting
Conversions);and
• Thesumisstoredbackintothevariable.
Otherwise,thepostfixdecrementexpressioncompletesabruptly,andnodecrementationoccurs.
Thevalueofthepostfixdecrementexpressionisthevalueofthevariablebeforeanewvalueisstored.
122 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
#### 7.20.3 Prefix Increment

Prefix increment expression is an expression preceded by the operator ‘++’. The expression must be left-hand-side
expression(seeLeft-Hand-SideExpressions).
A compile-time error occurs if the type of the expression is not convertible (see Implicit Conversions) to a numeric
type(seeNumericTypes).
Typeofaprefixincrementexpressionisthetypeofthevariable. Theresultofaprefixincrementexpressionisavalue,
notavariable.
Ifevaluationoftheoperandexpressioncompletesnormallyatruntime,then:
• Thevalue1isaddedtothevalueofthevariablebyusingnecessaryconversions(seeNumericCastingConver-
sions);and
• Thesumisstoredbackintothevariable.
Otherwise,theprefixincrementexpressioncompletesabruptly,andnoincrementationoccurs.
Thevalueoftheprefixincrementexpressionisthevalueofthevariableafteranewvalueisstored.
#### 7.20.4 Prefix Decrement

Prefix decrement expression is an expression preceded by the operator ‘--’. The expression must be left-hand-side
expression(seeLeft-Hand-SideExpressions).
Acompile-timeerroroccursiftypeoftheexpressionisnotconvertible(seeImplicitConversions)toanumerictype
(seeNumericTypes).
Typeofaprefixdecrementexpressionisthetypeofthevariable. Theresultofaprefixdecrementexpressionisavalue,
notavariable.
Ifevaluationoftheoperandexpressioncompletesnormallyatruntime,then:
• Thevalue1issubtractedfromthevalueofthevariablebyusingnecessaryconversions(seeNumericCasting
Conversions);and
• Thesumisstoredbackintothevariable.
Otherwise,theprefixdecrementexpressioncompletesabruptly,andnodecrementationoccurs. Thevalueoftheprefix
decrementexpressionremainsthevalueofthevariableafteranewvalueisstored.
#### 7.20.5 Unary Plus

Unaryplusexpressionisanexpressionprecededbytheoperator‘+’. Typeoftheoperandexpressionwiththeunary
operator ‘+’ must be convertible (see Implicit Conversions) to a numeric type (see Numeric Types). Otherwise, a
compile-timeerroroccurs.
A numeric types conversion is performed on the operand to ensure that the resultant type is that of the unary plus
expression. The result of a unary plus expression is always a value, not a variable (even if the result of the operand
expressionisavariable).
7.20. UnaryExpressions 123
ArkTSSpecification,Release1.2.0
Numeric widening occurs on the expression before a unary plus operator is applied. The type of the unary plus is
determinedasfollows:
• Typeofresultisintforbyte,short,andint;
• Typeofresultisthesameasthatoftheinitialexpressionforlong,float,anddouble.
#### 7.20.6 Unary Minus

Unaryminusexpressionisanexpressionprecededbytheoperator‘-‘. Typeoftheoperandexpressionwiththeunary
operator‘-’mustbeconvertible(seeWideningNumericConversions)toanumerictype(seeNumericTypes). Other-
wise,acompile-timeerroroccurs.
Numericwideningoccursontheexpressionbeforeaunaryminusoperatorisapplied. Thetypeoftheunaryminusis
determinedasfollows:
• Typeofresultisintforbyte,short,andint;
• Typeofresultisthesameasthatoftheinitialexpressionforlong,float,anddouble.
The result of a unary minus expression is a value, not a variable (even if the result of the operand expression is a
variable).
Theunarynegationoperationisalwaysperformedon,andtheresultisdrawnfromthesamevaluesetasthepromoted
operandvalue.
Furthervaluesetconversionsarethenperformedonthesameresult.
Thevalueofaunaryminusexpressionatruntimeisthearithmeticnegationofthepromotedvalueoftheoperand.
Thenegationofintegervaluesisthesameassubtractionfromzero. TheArkTSprogramminglanguageusestwo’s-
complementrepresentationforintegers. Therangeoftwo’s-complementvalueisnotsymmetric. Thesamemaximum
negativenumberresultsfromthenegationofthemaximumnegativeint orlong. Inthatcase,anoverflowoccursbut
throwsnoerror. Foranyintegervaluex,-xisequalto(~x)+1.
Thenegationoffloating-pointvaluesisnotthesameassubtractionfromzero(ifxis+0.0,then0.0-xis+0.0,however
-xis-0.0).
Aunaryminusmerelyinvertsthesignofafloating-pointnumber. Specialcasestoconsiderareasfollows:
• OperandNaNresultsinNaN(NaNhasnosign).
• Operandinfinityresultsintheinfinityoftheoppositesign.
• Operandzeroresultsinzerooftheoppositesign.
#### 7.20.7 Bitwise Complement

Bitwisecomplementoperator‘~’isappliedtoanoperandofanumerictypeortypebigint.
Ifthetypeoftheoperandisdoubleorfloat,thenitistruncatedfirsttolongorint,respectively. Ifthetypeofthe
operandisbyteorshort,thentheoperandiswidenedtoint. Ifthetypeoftheoperandisbigint,thennoconversion
isrequired. Typeofresultisdeterminedasfollows:
• intforbyte,short,int,andfloat.
124 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• longforlonganddouble.
Theresultofaunarybitwisecomplementexpressionisavalue,notavariable(eveniftheresultoftheoperandexpres-
sionisavariable).
Thevalueofaunarybitwisecomplementexpressionatruntimeisthebitwisecomplementofthevalueoftheoperand.
Inallcases,~xequals(-x)-1.
#### 7.20.8 Logical Complement

Logicalcomplementexpressionisanexpressionprecededbytheoperator‘!’. Typeoftheoperandexpressionwiththe
unary‘!’operatormustbebooleanortypementionedinExtendedConditionalExpressions. Otherwise,acompile-
timeerroroccurs.
Theunarylogicalcomplementexpressiontypeisboolean.
Thevalueofaunarylogicalcomplementexpressionistrueifthe(possiblyconverted)operandvalueisfalse,and
falseiftheoperandvalue(possiblyconverted)istrue.
### 7.21 Multiplicative Expressions

Multiplicativeexpressionsusemultiplicativeoperators‘*’,‘/’,and‘%’.
Thesyntaxofmultiplicativeexpressionispresentedbelow:
multiplicativeExpression:
expression '*' expression
| expression '/' expression
| expression '%' expression
| expression '**' expression
;
Multiplicativeoperatorsgroupleft-to-right.
Typeofeachoperandinamultiplicativeoperatormustbeconvertible(seeNumericOperatorContexts)toanumeric
type(seeNumericTypes). Otherwise,acompile-timeerroroccurs.
A numeric types conversion (see Widening Numeric Conversions) is performed on both operands to ensure that the
resultanttypeisthetypeofthemultiplicativeexpression.
Theresultanttypeofanexpressionisinferredbythelargesttypeafterpromotingbyteandshortoperandstoint:
• doubleifanyoperandisdouble;
• floatifanyoperandisfloat,andnooperandisdouble;
• longifanyoperandislong,andnooperandisdoubleorfloat;
• intifalloperandsareoftypebyte,short,orint.
Thissituationisrepresentedinthefollowingexample:
7.21. MultiplicativeExpressions 125
ArkTSSpecification,Release1.2.0
// Code below prints true 4 times
1
let byte1: byte = 1
2
let byte2: byte = 1
3
let long1: long = 1
4
let float1: float = 1
5
let double1: double = 1
6
7
let res_byte = byte1 * byte2 // int
8
console.log(res_byte instanceof int)
9
10
let res_long = byte1 * long1 // long
11
console.log(res_long instanceof long)
12
13
let res_float = byte1 * float1 // float
14
console.log(res_float instanceof float)
15
16
let res_double = byte1 * double1 // double
17
console.log(res_double instanceof double)
18
The result of a unary bitwise complement expression is a value, not a variable (even if the operand expression is a
variable).
#### 7.21.1 Multiplication

Thebinaryoperator‘*’performsmultiplication,andreturnstheproductofitsoperands.
Multiplicationisacommutativeoperationifoperandexpressionshavenosideeffects.
Integermultiplicationisassociativewhenalloperandsareofthesametype.
Floating-pointmultiplicationisnotassociative.
Typeofamultiplicationexpressionisthe‘largest’(seeNumericTypes)typeofitsoperands.
Ifoverflowoccursduringintegermultiplication,then:
• The result is the low-order bits of the mathematical product as represented in some sufficiently large two’s-
complementformat.
• Thesignoftheresultcanbeotherthanthesignofthemathematicalproductofthetwooperandvalues.
Afloating-pointmultiplicationresultisdeterminedincompliancewiththeIEEE754arithmetic:
• TheresultisNaNif:
– EitheroperandisNaN;
– Infinityismultipliedbyzero.
• IftheresultisnotNaN,thenthesignoftheresultisasfollows:
– Positive,wherebothoperandshavethesamesign;and
– Negative,wheretheoperandshavedifferentsigns.
• Ifinfinityismultipliedbyafinitevalue,thenthemultiplicationresultsinasignedinfinity(thesignisdetermined
bytheruleabove).
126 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• IfneitherNaNnorinfinityisinvolved,thentheexactmathematicalproductiscomputed.
TheproductisroundedtothenearestvalueinthechosenvaluesetbyusingtheIEEE754round-to-nearestmode.
TheArkTSprogramminglanguagerequiresgradualunderflowsupportasdefinedbyIEEE754(seeFloating-
PointTypesandOperations).
Ifthemagnitudeoftheproductistoolargetorepresent,thentheoperationoverflows,andtheresultisanappro-
priatelysignedinfinity.
Theevaluationofamultiplicationoperator‘*’neverthrowsanerrordespitepossibleoverflow,underflow,orlossof
information.
#### 7.21.2 Division

Thebinaryoperator‘/’performsdivisionandreturnsthequotientofitsleft-hand-sideandright-hand-sideexpressions
(dividendanddivisorrespectively).
Integer division rounds toward 0, i.e., the quotient of integer operands n and d, after a numeric types conversion on
both (see Widening Numeric Conversions for details), is the integer value q with the largest possible magnitude that
satisfies|𝑑·𝑞|≤|𝑛|.
Note. Theintegervalueqis:
• Positive,where|n|≥ |d|,andnandd havethesamesign;but
• Negative,where|n|≥ |d|,andnandd haveoppositesigns.
Theonlyonespecialcasethatdoesnotcomplywiththisruleiswhereintegeroverflowoccurs. Theresultequalsthe
dividendifthedividendisanegativeintegerofthelargestpossiblemagnitudeforitstype,whilethedivisoris-1. No
erroristhrowninthiscasedespitetheoverflow.
However, if the divisor value of integer division is detected to be 0 during compilation, then a compile-time error
occurs. Otherwise,anArithmeticErroristhrownduringexecution.
Theresultofafloating-pointdivisionisdeterminedincompliancewiththeIEEE754arithmetic:
• TheresultisNaNif:
– EitheroperandisNaN;
– Bothoperandsareinfinity;or
– Bothoperandsarezero.
• IftheresultisnotNaN,thenthesignoftheresultis:
– Positive,wherebothoperandshavethesamesign;or
– Negative,wheretheoperandshavedifferentsigns.
• Divisionproducesasignedinfinity(thesignisdeterminedbytheruleabove)if:
– Infinityisdividedbyafinitevalue;and
– Anonzerofinitevalueisdividedbyzero.
• Divisionproducesasignedzero(thesignisdeterminedbytheruleabove)if:
– Afinitevalueisdividedbyinfinity;and
– Zeroisdividedbyanyotherfinitevalue.
7.21. MultiplicativeExpressions 127
ArkTSSpecification,Release1.2.0
• IfneitherNaNnorinfinityisinvolved,thentheexactmathematicalquotientiscomputed.
Ifthemagnitudeoftheproductistoolargetorepresent,thentheoperationoverflows,andtheresultisanappro-
priatelysignedinfinity.
ThequotientisroundedtothenearestvalueinthechosenvaluesetbyusingtheIEEE754round-to-nearestmode. The
ArkTSprogramminglanguagerequiresgradualunderflowsupportasdefinedbyIEEE754(seeFloating-PointTypes
andOperations).
The evaluation of a floating-point division operator ‘/’ never throws an error despite possible overflow, underflow,
divisionbyzero,orlossofinformation.
Thetypeofthedivisionexpressionisthe‘largest’numerictype(seeNumericTypes)ofitsoperands.
#### 7.21.3 Remainder

The binary operator ‘%’ yields the remainder of its operands (dividend as the left-hand-side, and divisor as the
right-hand-sideoperand)fromanimplieddivision.
TheremainderoperatorinArkTSacceptsfloating-pointoperands(unlikeinCandC++).
Theremainderoperationonintegeroperandsproducesaresultvalue,i.e.,(𝑎/𝑏)*𝑏+(𝑎%𝑏)equalsa. Numerictype
conversiononremainderoperationisdiscussedinWideningNumericConversions.
Thisequalityholdseveninthespecialcasewherethedividendisanegativeintegerofthelargestpossiblemagnitude
ofitstype,andthedivisoris-1(theremainderisthen0). Accordingtothisrule,theresultoftheremainderoperation
canonlybeoneofthefollowing:
• Negativeifthedividendisnegative;or
• Positiveifthedividendispositive.
Themagnitudeoftheresultisalwayslessthanthatofthedivisor.
If the divisor value of integer remainder operator is detected to be 0 during compilation, then a compile-time error
occurs. Otherwise,anArithmeticErroristhrownduringexecution.
Theresultofafloating-pointremainderoperationascomputedbytheoperator‘%’isdifferentthanthatproducedbythe
remainderoperationdefinedbyIEEE754. TheIEEE754remainderoperationcomputestheremainderfromarounding
division(notatruncatingdivision),anditsbehaviorisdifferentfromthatoftheusualintegerremainderoperator. On
the contrary, ArkTS presumes that the operator ‘%’ behaves on floating-point operations in the same manner as the
integerremainderoperator(comparabletotheClibraryfunctionfmod). Thestandardlibrary(seeStandardLibrary)
routineMath.IEEEremaindercancomputetheIEEE754remainderoperation.
Theresultofafloating-pointremainderoperationisdeterminedincompliancewiththeIEEE754arithmetic:
• TheresultisNaNif:
– EitheroperandisNaN;
– Thedividendisinfinity;
– Thedivisoriszero;or
– Thedividendisinfinity,andthedivisoriszero.
• IftheresultisnotNaN,thenthesignoftheresultisthesameasthesignofthedividend.
• Theresultequalsthedividendif:
– Thedividendisfinite,andthedivisorisinfinity;or
128 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
– Ifthedividendiszero,andthedivisorisfinite.
• Ifinfinity,zero,orNaNarenotinvolved,thenthefloating-pointremainderr fromthedivisionofthedividendn
bythedivisord isdeterminedbythemathematicalrelation𝑟 =𝑛−(𝑑·𝑞),whereqisanintegerthatisonly:
– Negativeif𝑛/𝑑isnegative,or
– Positiveif𝑛/𝑑ispositive.
• Themagnitudeofqisthelargestpossiblewithoutexceedingthemagnitudeofthetruemathematicalquotientof
nandd.
The evaluation of the floating-point remainder operator ‘%’ never throws an error, even if the right-hand operand is
zero. Overflow,underflow,orlossofprecisioncannotoccur.
Thetypeoftheremainderexpressionisthe‘largest’numerictype(seeNumericTypes)ofitsoperands.
#### 7.21.4 Exponentiation

Thebinaryoperator‘**’yieldstheresultofraisingthefirstoperand(base)tothepowerofthesecondoperand(expo-
nent). TheoperationreturnsNaNinthefollowingcases:
• ExponentisNaN;
• BaseisNaN,andexponentisnot0;
• Baseis±1,andexponentis±Infinity;or
• Baseislessthan0,andexponentisnotaninteger.
Thebinaryoperator‘**’isequivalenttoMath.pow(),exceptitalsoacceptsbiginttypesasoperands.
### 7.22 Additive Expressions

Additiveexpressionsuseadditiveoperators‘+’and‘-‘.
Thesyntaxofadditiveexpressionispresentedbelow:
additiveExpression:
expression '+' expression
| expression '-' expression
;
Additiveoperatorsgroupleft-to-right.
Ifeitheroperandoftheoperatoris‘+’oftype string, thentheoperationisastringconcatenation(seeStringCon-
catenation). Inallothercases, typeofeachoperandoftheoperator‘+’mustbeconvertible(seeWideningNumeric
Conversions)toanumerictype(seeNumericTypes). Otherwise,acompile-timeerroroccurs.
Typeofeachoperandofthebinaryoperator‘-’mustbeconvertible(seeWideningNumericConversions)toanumeric
type(seeNumericTypes)inallcases. Otherwise,acompile-timeerroroccurs.
TypeofAdditiveexpressionisdeterminedasfollows:
7.22. AdditiveExpressions 129
ArkTSSpecification,Release1.2.0
• stringifanyoperandisoftypestring;
• TypeinferredafterwideningoperandsofnumerictypesbytherulesexplainedintheexampleinMultiplicative
Expressions.
#### 7.22.1 String Concatenation

Ifoneoperandofanexpressionisoftype string, thenthestringconversion(seeStringOperatorContexts)isper-
formedontheotheroperandatruntimetoproduceastring.
String concatenation produces a reference to a string object that is a concatenation of two operand strings. The
left-hand-sideoperandcharactersprecedetheright-hand-sideoperandcharactersinanewlycreatedstring.
Iftheexpressionisnotaconstantexpression(seeConstantExpressions),thenanewstringobjectiscreated(seeNew
Expressions).
#### 7.22.2 Additive Operators for Numeric Types

Anumerictypesconversion(seeWideningNumericConversions)performedonapairofoperandsensuresthatboth
operandsareofanumerictype. Iftheconversionfails,thenacompile-timeerroroccurs.
Thebinaryoperator‘+’performsadditionandproducesthesumofsuchoperands.
Thebinaryoperator‘-’performssubtractionandproducesthedifferenceoftwonumericoperands.
Typeofanadditiveexpressionperformedonnumericoperandsisthelargesttype(seeNumericTypes)towhichoperands
ofthatexpressionareconverted(seeMultiplicativeExpressionsforanexample).
Ifthepromotedtypeisintorlong,thenintegerarithmeticisperformed. Ifthepromotedtypeisfloatordouble,
thenfloating-pointarithmeticisperformed.
Ifoperandexpressionshavenosideeffects,thenadditionisacommutativeoperation.
Ifalloperandsareofthesametype,thenintegeradditionisassociative.
Floating-pointadditionisnotassociative.
Ifoverflowoccursonanintegeraddition,then:
• Result is the low-order bits of the mathematical sum as represented in a sufficiently large two’s-complement
format.
• Signoftheresultisoppositetothatofthemathematicalsumoftheoperands’values.
Theresultofafloating-pointadditionisdeterminedincompliancewiththeIEEE754arithmeticasfollows:
• TheresultisNaNif:
– EitheroperandisNaN;or
– Theoperandsaretwoinfinitiesoftheoppositesigns.
• Thesumoftwoinfinitiesofthesamesignistheinfinityofthatsign.
• Thesumofinfinityandafinitevalueequalstheinfiniteoperand.
130 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• Thesumoftwozerosofoppositesignispositivezero.
• Thesumoftwozerosofthesamesigniszeroofthatsign.
• Thesumofzeroandanonzerofinitevalueisequaltothenonzerooperand.
• Thesumoftwononzerofinitevaluesofthesamemagnitudeandoppositesignispositivezero.
• Ifinfinity,zero,orNaNarenotinvolved,andtheoperandshavethesamesignordifferentmagnitudes,thenthe
exactsumiscomputedmathematically.
Ifthemagnitudeofthesumistoolargetorepresent,thentheoperationoverflows. Theresultisanappropriatelysigned
infinity.
Otherwise,thesumisroundedtothenearestvaluewithinthechosenvaluesetbyusingtheIEEE754round-to-nearest
mode. TheArkTSprogramminglanguagerequiresgradualunderflowsupportasdefinedbyIEEE754(seeFloating-
PointTypesandOperations).
Whenappliedtotwonumerictypeoperands(seeNumericTypes), thebinaryoperator‘-’performssubtraction, and
returnsthedifferenceofsuchoperands(minuendasleft-hand-side,andsubtrahendastheright-hand-sideoperand).
Theresultofa-bisalwaysthesameasthatofa+(-b)inbothintegerandfloating-pointsubtraction.
Thesubtractionfromzeroforintegervaluesisthesameasnegation. However,thesubtractionfromzeroforfloating-
pointoperandsandnegationisnotthesame(ifxis+0.0,then0.0-xis+0.0;however-xis-0.0).
The evaluation of a numeric additive operator never throws an error despite possible overflow, underflow, or loss of
information.
### 7.23 Shift Expressions

Shift expressions use shift operators ‘<<’ (left shift), ‘>>’ (signed right shift), and ‘>>>’ (unsigned right shift). The
valuetobeshiftedistheleft-hand-sideoperandinashiftoperator,andtheright-hand-sideoperandspecifiestheshift
distance.
Thesyntaxofshiftexpressionispresentedbelow:
shiftExpression:
expression '<<' expression
| expression '>>' expression
| expression '>>>' expression
;
Shiftoperatorsgroupleft-to-right.
Bothoperandsofashiftexpressionmustbeofnumerictypesortypebigint.
Ifthetypeofoneorbothoperandsisdoubleor float, thentheoperandoroperandsaretruncatedfirsttolongor
int, respectively. Ifthetypeoftheleft-hand-sideoperandisbyteor short, thentheoperandisconvertedtoint.
Ifbothoperandsareoftype bigint, thennoconversionisrequired. Acompile-timeerroroccursifoneoperandis
typebigint,andtheotheroneisanumerictype. Also,acompile-timeerroroccursif‘>>>’(unsignedrightshift)is
appliedtooperandsoftypebigint.
Theresultofashiftexpressionisofthetypetowhichitsfirstoperandconverted.
7.23. ShiftExpressions 131
ArkTSSpecification,Release1.2.0
Iftheleft-hand-sideoperandisofthepromotedtypeint,thenonlyfivelowest-orderbitsoftheright-hand-sideoperand
specifytheshiftdistance(asifusingabitwiselogicalANDoperator‘&’withthemaskvalue0x1f or0b11111onthe
right-hand-sideoperand). Thus,itisalwayswithintheinclusiverangeof0through31.
Iftheleft-hand-sideoperandisofthepromotedtypelong,thenonlysixlowest-orderbitsoftheright-hand-sideoperand
specifytheshiftdistance(asifusingabitwiselogicalANDoperator‘&’withthemaskvalue0x3f or0b111111the
right-hand-sideoperand). Thus,itisalwayswithintheinclusiverangeof0through63.
Shift operations are performed on the two’s-complement integer representation of the value of the left-hand-side
operandatruntime.
Thevalueofn<<sisnleft-shiftedbysbitpositions. Itisequivalenttomultiplicationbytwotothepowersevenin
caseofanoverflow.
Thevalueofn>>sisnright-shiftedbysbitpositionswithsign-extension. Theresultantvalueis𝑓𝑙𝑜𝑜𝑟(𝑛/2𝑠). Ifnis
non-negative,thenitisequivalenttotruncatingintegerdivision(ascomputedbytheintegerdivisionoperatorby2to
thepowers).
Thevalueofn>>>sisnright-shiftedbysbitpositionswithzero-extension,where:
• Ifnispositive,thentheresultisthesameasthatofn>>s.
• Ifnisnegative,andtypeoftheleft-hand-sideoperandisint,thentheresultisequaltothatoftheexpression(n
>>s)+ (2 << ~s).
• Ifnisnegative,andtypeoftheleft-hand-sideoperandislong,thentheresultisequaltothatoftheexpression
(n>>s)+ ((2 as long) << ~s).
### 7.24 Relational Expressions

Relationalexpressionsuserelationaloperators‘<’,‘>’,‘<=’,and‘>=’.
Thesyntaxofrelationalexpressionispresentedbelow:
relationalExpression:
expression '<' expression
| expression '>' expression
| expression '<=' expression
| expression '>=' expression
;
Relationaloperatorsgroupleft-to-right.
Arelationalexpressionisalwaysoftypeboolean.
Thefourkindsofrelationalexpressionsaredescribedbelow. Thekindofarelationalexpressiondependsontypesof
operands. Itisacompile-timeerrorifatleastonetypeofoperandsisdifferentfromtypesdescribedbelow.
132 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
#### 7.24.1 Numeric Relational Operators

Type of each operand in a numeric relational operator must be convertible to a numeric type (see Numeric
Types). Otherwise,acompile-timeerroroccurs.
Dependingontheconvertedtypeofoperands,acomparisonisperformedasfollows:
• Signedintegercomparison,iftheconvertedoperandtypeisintorlong.
• Floating-pointcomparison,iftheconvertedoperandtypeisfloatordouble.
Thecomparisonoffloating-pointvaluesdrawnfromanyvaluesetmustbeaccurate.
Afloating-pointcomparisonmustbeperformedinaccordancewiththeIEEE754standardspecificationasfollows:
• Theresultofafloating-pointcomparisonisfalseifeitheroperandisNaN.
• AllvaluesotherthanNaNmustbeorderedwiththefollowing:
– Negativeinfinitylessthanallfinitevalues;and
– Positiveinfinitygreaterthanallfinitevalues.
• Positivezeroequalsnegativezero.
Basedontheabovepresumption, thefollowingrulesapplytointeger, floating-point, or bigintoperandsotherthan
NaN:
• Thevalueproducedbytheoperator‘<’istrueifthevalueoftheleft-hand-sideoperandislessthanthatofthe
right-hand-sideoperand. Otherwise,thevalueisfalse.
• Thevalueproducedbytheoperator‘<=’istrueifthevalueoftheleft-hand-sideoperandislessthanorequal
tothatoftheright-hand-sideoperand. Otherwise,thevalueisfalse.
• Thevalueproducedbytheoperator‘>’istrueifthevalueoftheleft-hand-sideoperandisgreaterthanthatof
theright-hand-sideoperand. Otherwise,thevalueisfalse.
• Thevalueproducedbytheoperator‘>=’istrueifthevalueoftheleft-hand-sideoperandisgreaterthanorequal
tothatoftheright-hand-sideoperand. Otherwise,thevalueisfalse.
#### 7.24.2 String Relational Operators

Resultsofallstringcomparisonsaredefinedasfollows:
• Operator ‘<’ delivers true if the string value of the left-hand-side operand is lexicographically less than the
stringvalueoftheright-hand-sideoperand,orfalseotherwise.
• Operator ‘<=’ delivers true if the string value of the left-hand-side operand is lexicographically less than or
equaltothestringvalueoftheright-hand-sideoperand,orfalseotherwise.
• Operator‘>’deliverstrueifthestringvalueoftheleft-hand-sideoperandislexicographicallygreaterthanthe
stringvalueoftheright-hand-sideoperand,orfalseotherwise.
• Operator‘>=’deliverstrueifthestringvalueoftheleft-hand-sideoperandislexicographicallygreaterthanor
equaltothestringvalueoftheright-handoperand,orfalseotherwise.
7.24. RelationalExpressions 133
ArkTSSpecification,Release1.2.0
#### 7.24.3 Boolean Relational Operators

Resultsofallbooleancomparisonsaredefinedasfollows:
• Operator ‘<’ delivers true if the left-hand-side operand is false, and the right-hand-side operand is true, or
falseotherwise.
• Operator‘<=’delivers:
– truewhenbothoperandsaretrue,ortheleft-hand-sideoperandisfalseforanyright-handvalue;
– falsewhentheleft-hand-sideoperandistrue,andtheright-hand-sideoperandisfalse.
• Operator‘>’deliverstrueiftheleft-hand-sideoperandistrue,andtheright-hand-sideoperandisfalse,or
falseotherwise.
• Operator‘>=’delivers:
– truewhenbothoperandsarefalse,ortheleft-hand-sideoperandistrueforanyright-hand-sidevalue;
– falsewhentheleft-hand-sideoperandisfalse,andtheright-hand-sideoperandistrue.
#### 7.24.4 Enumeration Relational Operators

Ifbothoperandsareofthesameenumerationtype(seeEnumerations),thenNumericRelationalOperatorsorString
RelationalOperatorsareuseddependingonthekindofenumerationconstantvalue(EnumerationIntegerValuesor
EnumerationStringValues). Otherwise,acompile-timeerroroccurs.
### 7.25 Equality Expressions

Equalityexpressionsuseequalityoperators‘==’,‘===’,‘!=’,and‘!==’.
Thesyntaxofequalityexpressionispresentedbelow:
equalityExpression:
expression ('==' | '===' | '!=' | '!==') expression
;
Equalityoperatorsgroupleft-to-right. Equalityoperatorsarecommutativeifoperandexpressionscausenosideeffects.
Similarlytorelationaloperators,equalityoperatorsreturntrueor false. Equalityoperatorshavelowerprecedence
thanrelationaloperators,forexample,𝑎<𝑏==𝑐<𝑑istruewhenboth𝑎<𝑏and𝑐<𝑑aretrue.
Anyequalityexpressionisoftypeboolean.
Theresultproducedby a != band !(a == b)isthesameinallcases. Theresultproducedby a !== band !(a
=== b)isthesame.
The result of the operators ‘==’ and ‘===’ is the same in all cases except when comparing the values null and
undefined(seeExtendedEqualitywithnullorundefined).
Acomparisonthatusestheoperators‘==’and‘===’isevaluatedtotruewhen
• OperandsofTypebooleanhavethesamevalue;
134 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• OperandsofTypestringorstringliteraltype(seeStringLiteralTypes)havethesamecontents;
• OperandsafteranumericconversionareofTypebigint (seeNumericConversionsforRelationalandEquality
Operands)andhavethesamevalue;
• Operandsafteranumericconversion(seeWideningNumericConversions,NumericConversionsforRelational
andEqualityOperands)areofNumericTypes ofthesamevalueexcept NaN(seeNumericEqualityOperators
fordetail);
• OperandsofTypecharhavethesamevalue(bothoperandsrepresentthesameUnicodecodepoint);
• Operands of the same enumeration type (see Enumerations) have the same numeric values or the same string
contents,dependingonthetypeofenumerationconstantvalues;
• Functionreferencesthatrefertothesamefunctionalobject(seeFunctionTypeEqualityOperatorsfordetail).
Inallothercases,iftypesAand Bdonotoverlap(andthereforeanexpressionalwaysevaluatedtofalseatcompile
time),then:
• ifeachof AandBiseitherapredefinedtypeoraunionofpredefinedtypes,acompile-time-errorisissued..
• inallothercases,acompile-timewarningisissued.
Note. Therearetwomainreasonswhycompilerdonotusealwaysacompile-timeerror:
• CompatibilitywithTypeScriptcodebase
• Theinferredsmarttype(seeSmartTypes)couldleadinsomecasestotriggeringtheerroreveninthecasewhen
itisimpossibleatruntime(seeanexamplebelow):
class B {
1
f(): B|undefined { return undefined }
2
}
3
class D extends B {
4
f(): D { return this }
5
}
6
7
function f(c: B) {
8
if (c instanceof D) {
9
// smart type causes compile-time warning
10
c.f() == undefined
11
}
12
}
13
Anevaluationofequalityexpressionsalwaysusestheactualtypesofoperandsasintheexamplebelow:
function equ(a: Object, b: Object): boolean {
1
return a == b
2
}
3
4
equ(1, 1) // true, values are compared
5
equ(1, 2) // false, value are compared
6
7
equ("aa", "aa") // true, string contexts are compared
8
equ(1, "aa") // false, not compatible types
9
(continuesonnextpage)
7.25. EqualityExpressions 135
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
10
interface I1 {}
11
interface I2 {}
12
13
function equ1 (i1: I1, i2: I2) {
14
return i1 == i2 // to be resolved during program execution
15
}
16
class A implements I1, I2 {}
17
const a = new A
18
equ1 (a, a) // true, the same values
19
Anequalitywithvaluesoftwouniontypesisrepresentedintheexamplebelow:
function f1(x: number | string, y: boolean | null): boolean {
1
return x == y // compile-time error, always evaluates to false
2
}
3
4
function f2(x: number | string, y: boolean | "abc"): boolean {
5
// ok, can be evaluated as true
6
return x == y
7
}
8
#### 7.25.1 Numeric Equality Operators

Typeofeachoperandinanumeric equality operatormustbeconvertibletoanumerictype(seeNumericTypes)
asdescribedinNumericConversionsforRelationalandEqualityOperands. Otherwise,acompile-timeerroroccurs.
Awideningconversioncanoccur(seeWideningNumericConversions)iftypeofoneoperandissmallerthantypeof
theotheroperand(seeNumericTypes).
Iftheconvertedtypeoftheoperandsisintorlong,thenanintegerequalitytestisperformed.
Iftheconvertedtypeisfloatordouble,thenafloating-pointequalitytestisperformed.
Thefloating-pointequalitytestmustbeperformedinaccordancewiththefollowingIEEE754standardrules:
• Theresultof‘==’or‘===’isfalsebuttheresultof‘!=’istrueifeitheroperandisNaN.
Thetestx != xorx !== xistrueonlyifxisNaN.
• Positivezeroequalsnegativezero.
• Equalityoperatorsconsidertwodistinctfloating-pointvaluesunequalinanyothersituation.
Forexample,ifonevaluerepresentspositiveinfinity,andtheotherrepresentsnegativeinfinity,theneachcom-
paresequaltoitselfandunequaltoallothervalues.
Basedontheabovepresumptions,thefollowingrulesapplytointegeroperandsorfloating-pointoperandsotherthan
NaN:
• Ifthevalueoftheleft-hand-sideoperandisequaltothatoftheright-hand-sideoperand,thentheoperator‘==’
or‘===’producesthevaluetrue. Otherwise,theresultisfalse.
• Ifthevalueoftheleft-hand-sideoperandisnotequaltothatoftheright-hand-sideoperand, thentheoperator
‘!=’or‘!==’producesthevaluetrue. Otherwise,theresultisfalse.
136 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
5 == 5 // true
1
5 != 5 // false
2
3
5 === 5 // true
4
5
5 == new Number(5) // true
6
5 === new Number(5) // true
7
8
5 == 5.0 // true
9
#### 7.25.2 Function Type Equality Operators

Ifbothoperandsrefertothesamefunctionobject,thenthecomparisonreturnstrue. Whencomparingmethodrefer-
ences,notonlythesamemethodmustbeused,butalsoitsboundedinstancesmustbeequal.
function foo() {}
1
function bar() {}
2
function goo(p: number) {}
3
4
foo == foo // true, same function object
5
foo == bar // false, different function objects
6
foo == goo // false, different function objects
7
8
class A {
9
method() {}
10
static method() {}
11
foo () {}
12
}
13
const a = new A
14
a.method == a.method // true, same function object
15
A.method == A.method // true, same function object
16
17
const aa = new A
18
a.method == aa.method /* false, different function objects
19
20
as 'a' and 'aa' are different bounded objects */
a.method == a.foo // false, different function objects
21
#### 7.25.3 Extended Equality with null or undefined

ArkTS provides extended semantics for equalities with null and undefined to ensure better alignment with Type-
Script.
Ifoneoperandinanequalityexpressionisnull,andotherisundefined,thentheoperator‘!=’returnstrue,andthe
operator‘!==’returnsfalse:
7.25. EqualityExpressions 137
ArkTSSpecification,Release1.2.0
function foo(x: Object | null, y: Object | null | undefined) {
1
console.log(x == y, x === y)
2
}
3
4
foo(null, undefined) // output: true, false
5
foo(null, null) // output: true, true
6
Comparisonthevaluesnullandundefineddirectlyisalsoallowed:
console.log(null == undefined) // output: true
1
console.log(null === undefined) // output: false
2
### 7.26 Bitwise and Logical Expressions

Thebitwiseoperatorsandlogicaloperatorsareasfollows:
• ANDoperator‘&’;
• ExclusiveORoperator‘^’;and
• InclusiveORoperator‘|’.
Thesyntaxofbitwiseandlogicalexpressionispresentedbelow:
bitwiseAndLogicalExpression:
expression '&' expression
| expression '^' expression
| expression '|' expression
;
Theseoperatorshavedifferentprecedence. Theoperator‘&’hasthehighest,while‘|’hasthelowestprecedence.
Operatorsgroupleft-to-right. Eachoperatoriscommutativeiftheoperandexpressionshavenosideeffects,andasso-
ciative.
Thebitwiseandlogicaloperatorscancomparetwooperandsofanumerictype,ortwooperandsofthebooleantype.
Otherwise,acompile-timeerroroccurs.
#### 7.26.1 Integer Bitwise Operators

Integerbitwiseoperatorsare‘&’,‘^’,and‘|’appliedtooperandsofnumerictypesortypebigint.
Ifthetypeofoneorbothoperandsisdoubleorfloat,thentheoperandoroperandsaretruncatedfirsttotheappro-
priateintegertype. Ifthetypeofanyoperandisbyteorshort,thentheoperandisconvertedtoint. Ifoperandsare
ofdifferentintegertypes,thentheoperandofasmallertypeisconvertedtoalargertype(seeNumericTypes)byusing
WideningNumericConversions. Ifbothoperandsareoftypebigint,thennoconversionisrequired. Acompile-time
erroroccursifoneoperandoftypebigint,andtheotheroperandisofanumerictype.
Theresultanttypeofthebitwiseoperatoristhetypeofitsoperands.
138 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
Theresultantvalueof‘&’isthebitwiseANDoftheoperandvalues.
Theresultantvalueof‘^’isthebitwiseexclusiveORoftheoperandvalues.
Theresultantvalueof‘|’isthebitwiseinclusiveORoftheoperandvalues.
#### 7.26.2 Boolean Logical Operators

Booleanlogicaloperatorsare‘&’,‘^’,and‘|’appliedtooperandsoftypeboolean.
Ifbothoperandvaluesaretrue,thentheresultantvalueof‘&’istrue. Otherwise,theresultisfalse.
Iftheoperandvaluesaredifferent,thentheresultantvalueof‘^’istrue. Otherwise,theresultisfalse.
Ifbothoperandvaluesarefalse,thentheresultantvalueof‘|’isfalse. Otherwise,theresultistrue.
Thus,booleanlogicalexpressionisofthebooleantype.
### 7.27 Conditional-And Expression

Theconditional-andoperator‘&&’issimilarto‘&’(seeBitwiseandLogicalExpressions)butevaluatesitsright-hand-
sideoperandonlyifthevalueoftheleft-hand-sideoperandistrue.
Thecomputationresultsof‘&&’and‘&’on booleanoperandsarethesame. Theright-hand-sideoperandof‘&&’is
notnecessarilyevaluated.
Thesyntaxofconditional-andexpressionispresentedbelow:
conditionalAndExpression:
expression '&&' expression
;
Aconditional-and operatorgroupsleft-to-right.
Aconditional-and operatorisfullyassociativeasregardsboththeresultvalueandsideeffects(i.e.,theevaluationsof
theexpressions((a)&&(b))&&(c)and(a)&&((b)&&(c))producethesameresult,andthesamesideeffectsoccurin
thesameorderforanya,b,andc).
A conditional-and expression is always of type boolean except the extended semantics (see Extended Conditional
Expressions). Aconditional-and expressionwithextendedsemanticscanbeofthefirstexpressiontype.
Eachoperandoftheconditional-andoperatormustbeoftypeboolean,orofatypementionedinExtendedConditional
Expressions. Otherwise,acompile-timeerroroccurs.
Theleft-hand-sideoperandexpressionisfirstevaluatedatruntime.
If the resultant value is false, then the value of the conditional-and expression is false. The evaluation of the
right-hand-sideoperandexpressionisomitted.
Ifthevalueoftheleft-hand-sideoperandistrue,thentheright-hand-sideexpressionisevaluated. Theresultantvalue
isthevalueoftheconditional-and expression.
7.27. Conditional-AndExpression 139
ArkTSSpecification,Release1.2.0
### 7.28 Conditional-Or Expression

The conditional-or operator ‘||’ is similar to ‘|’ (see Integer Bitwise Operators) but evaluates its right-hand-side
operandonlyifthevalueofitsleft-hand-sideoperandisfalse.
Thesyntaxofconditional-orexpressionispresentedbelow:
conditionalOrExpression:
expression '||' expression
;
Aconditional-oroperatorgroupsleft-to-right.
Aconditional-or operatorisfullyassociativeasregardsboththeresultvalueandsideeffects(i.e.,theevaluationsof
theexpressions((a)||(b))||(c)and(a)||((b)||(c))producethesameresult,andthesamesideeffectsoccurin
thesameorderforanya,b,andc).
A conditional-or expression is always of type boolean except the extended semantics (see Extended Conditional
Expressions). Aconditional-orexpressionwithextendedsemanticscanbeofthefirstexpressiontype.
Each operand of the conditional-or operator must be of type boolean or type mentioned in Extended Conditional
Expressions. Otherwise,acompile-timeerroroccurs.
Theleft-hand-sideoperandexpressionisfirstevaluatedatruntime.
Iftheresultantvalueistrue,thenthevalueoftheconditional-or expressionistrue,andtheevaluationoftheright-
hand-sideoperandexpressionisomitted.
Iftheresultantvalueisfalse,thentheright-hand-sideexpressionisevaluated. Theresultantvalueisthevalueofthe
conditional-orexpression.
Thecomputationresultsof‘||’and‘|’on booleanoperandsarethesame,buttheright-hand-sideoperandin‘||’
cannotbeevaluated.
### 7.29 Assignment

Allassignmentoperatorsgroupright-to-left(i.e.,𝑎=𝑏=𝑐means𝑎=(𝑏=𝑐). Thevalueofcisthusassignedtob,
andthenthevalueofbtoa).
Thesyntaxofassignmentexpressionispresentedbelow:
assignmentExpression:
lhsExpression assignmentOperator rhsExpression
;
assignmentOperator
: '='
| '+=' | '-=' | '*=' | '=' | '%=' | (cid:96)**=(cid:96) | (cid:96)/=(cid:96)
| '<<=' | '>>=' | '>>>='
| '&=' | '|=' | '^='
(continuesonnextpage)
140 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
;
lhsExpression:
expression
;
rhsExpression:
expression
;
ThefirstoperandinanassignmentoperatorrepresentedbylhsExpressionmustbeleft-hand-sideexpression(seeLeft-
Hand-SideExpressions). Thisfirstoperanddenotesavariable.
Typeofthevariableisthetypeoftheassignmentexpression.
Theresultoftheassignmentexpressionatruntimeisnotavariableitselfbutthevalueofavariableaftertheassignment.
#### 7.29.1 Simple Assignment Operator

TheformofasimpleassignmentexpressionislhsExpression = rhsExpression.
Acompile-timeerroroccursinthefollowingsituations:
• TypeofrhsExpressionisnotassignable(seeAssignability)tothetypeofthevariable;or
• TypeoflhsExpressionisoneofthefollowing:
– readonlyarray(seeReadonlyParameters),whiletheconvertedtypeofrhsExpressionisanon-readonly
array;
– readonlytuple(seeReadonlyParameters),whiletheconvertedtypeofrhsExpressionisanon-readonly
tuple.
Otherwise,theassignmentexpressionisevaluatedatruntimeinoneofthefollowingways:
1. IflhsExpressionisafieldaccessexpressione.f(seeFieldAccessExpression),possiblyenclosedinparentheses,
then:
1. lhsExpressioneisevaluated: iftheevaluationofecompletesabruptly,thensodoestheassignmentexpres-
sion.
2. rhsExpressionisevaluated: iftheevaluationcompletesabruptly,thensodoestheassignmentexpression.
3. Ifthatevaluationcompletesnormally,thenthevalueofrhsExpressionisconvertedtothetypeofthefield.
Inthatcase,theresultoftheconversionisassignedtothefield.
2. IfthelhsExpressionisanarrayreferenceexpression(seeArrayIndexingExpression),possiblyenclosedinparen-
theses,then:
1. ArrayreferencesubexpressionoflhsExpressionisevaluated. Ifthisevaluationcompletesabruptly,thenso
doestheassignmentexpression. Inthatcase,rhsExpressionandtheindexsubexpressionarenotevaluated,
andnoassignmentoccurs.
2. If the evaluation completes normally, then the index subexpression of lhsExpression is evaluated. If this
evaluationcompletesabruptly,thensodoestheassignmentexpression. Inthatcase,rhsExpressionisnot
evaluated,andnoassignmentoccurs.
7.29. Assignment 141
ArkTSSpecification,Release1.2.0
3. Iftheevaluationcompletesnormally,thenrhsExpressionisevaluated. Ifthisevaluationcompletesabruptly,
thensodoestheassignmentexpression,andnoassignmentoccurs.
4. Iftheevaluationcompletesnormally,butthevalueoftheindexsubexpressionislessthanzero,orgreater
than,orequaltothelengthofthearray,thenRangeErroristhrown,andnoassignmentoccurs.
5. If lhsExpression denotes indexing of fixed-size array, and the type of rhsExpression is not a subtype of
arrayelementtype,thenArrayStoreErroristhrown,andnoassignmentoccurs.
6. Otherwise,thevalueoftheindexsubexpressionisusedtoselectanelementofthearrayreferredtobythe
valueofthearrayreferencesubexpressionandthevalueofrhsExpressionisconvertedtothetypeofthe
arrayelement. Inthatcase,theresultoftheconversionisassignedtothearrayelement.
3. IflhsExpressionisarecordaccessexpression(seeRecordIndexingExpression),possiblyenclosedinparenthe-
ses,then:
1. ObjectreferencesubexpressionoflhsExpressionisevaluated. Ifthisevaluationcompletesabruptly,thenso
doestheassignmentexpression. Inthatcase,rhsExpressionandtheindexsubexpressionarenotevaluated,
andnoassignmentoccurs.
2. Iftheevaluationcompletesnormally,theindexsubexpressionoflhsExpressionisevaluated. Ifthiseval-
uation completes abruptly, then so does the assignment expression. In that case, rhsExpression is not
evaluated,andnoassignmentoccurs.
3. If the evaluation completes normally, rhsExpression is evaluated. If this evaluation completes abruptly,
thensodoestheassignmentexpression. Inthatcase,noassignmentoccurs.
4. Otherwise,thevalueoftheindexsubexpressionisusedasthekey,andthevalueofrhsExpressionconverted
tothetypeoftherecordvalueisusedasthevalue. Inthatcase,theassignmentresultsinstoringthekey-
valuepairintherecordinstance.
Ifnoneoftheaboveistrue,thenthefollowingthreestepsareperformed:
1. lhsExpressionisevaluatedtoproduceavariable. Iftheevaluationcompletesabruptly,thensodoestheassign-
mentexpression. Inthatcase,rhsExpressionisnotevaluated,andnoassignmentoccurs.
2. Iftheevaluationcompletesnormally,thenrhsExpressionisevaluated. Iftheevaluationcompletesabruptly,then
sodoestheassignmentexpression. Inthatcase,noassignmentoccurs.
3. Ifthatevaluationcompletesnormally,thenthevalueofrhsExpressionisconvertedtothetypeoftheleft-hand-
sidevariable. Inthatcase,theresultoftheconversionisassignedtothevariable.
#### 7.29.2 Compound Assignment Operators

Acompoundassignmentexpressionintheform:
lhsExpression op= rhsExpression
isequivalentto
lhsExpression = ((lhsExpression) op (rhsExpression)) as T
whereTistypeoflhsExpression,exceptthatlhsExpressionisevaluatedonlyonce.
Whilethenullish-coalescingassignment(??=)onlyevaluatestherightoperand,andassignstotheleftoperandifthe
leftoperandisnullorundefined.
Anassignmentexpressioncanbeevaluatedatruntimeinoneofthefollowingways:
1. IflhsExpressionisnotanindexingexpression:
142 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
• lhsExpression is evaluated to produce a variable. If the evaluation completes abruptly, then so does the
assignmentexpression. Inthatcase,rhsExpressionisnotevaluated,andnoassignmentoccurs.
• Iftheevaluationcompletesnormally,thenthevalueoflhsExpressionissaved,andrhsExpressioniseval-
uated. If the evaluation completes abruptly, then so does the assignment expression. In that case, no
assignmentoccurs.
• Iftheevaluationcompletesnormally,thenthesavedvalueoftheleft-hand-sidevariable,andthevalueof
rhsExpressionareusedtoperformthebinaryoperationasindicatedbythecompoundassignmentoperator.
Iftheoperationcompletesabruptly, thensodoestheassignmentexpression. Inthatcase, noassignment
occurs.
• If the evaluation completes normally, then the result of the binary operation converts to the type of the
left-hand-sidevariable. Theresultofsuchconversionisstoredintothevariable.
2. IflhsExpressionisanarrayreferenceexpression(seeArrayIndexingExpression),then:
• ArrayreferencesubexpressionoflhsExpressionisevaluated. Iftheevaluationcompletesabruptly,thenso
doestheassignmentexpression. Inthatcase,theindexsubexpression,andrhsExpressionarenotevaluated,
andnoassignmentoccurs.
• If the evaluation completes normally, then the index subexpression of lhsExpression is evaluated. If the
evaluationcompletesabruptly,thensodoestheassignmentexpression. Inthatcase,rhsExpressionisnot
evaluated,andnoassignmentoccurs.
• Iftheevaluationcompletesnormally,thevalueofthearrayreferencesubexpressionreferstoanarray,and
thevalueoftheindexsubexpressionislessthanzero,greaterthan,orequaltothelengthofthearray,then
RangeErroristhrown. Inthatcase,noassignmentoccurs.
• Iftheevaluationcompletesnormally,thenthevalueoftheindexsubexpressionisusedtoselectanarray
elementreferredtobythevalueofthearrayreferencesubexpression. Thevalueofthiselementissaved,
and then rhsExpression is evaluated. If the evaluation completes abruptly, then so does the assignment
expression. Inthatcase,noassignmentoccurs.
• Iftheevaluationcompletesnormally,considerationmustbegiventothesavedvalueofthearrayelement
selectedinthepreviousstep. WhilethiselementisavariableoftypeS,andTistypeoflhsExpressionof
theassignmentoperatordeterminedatcompiletime:
– If Tisapredefinedvaluetype,thenSisthesameasT.
Thesavedvalueofthearrayelement,andthevalueofrhsExpressionareusedtoperformthebinary
operationofthecompoundassignmentoperator.
Ifthisoperationcompletesabruptly,thensodoestheassignmentexpression. Inthatcase,noassign-
mentoccurs.
If this evaluation completes normally, then the result of the binary operation converts to the type of
theselectedarrayelement. Theresultoftheconversionisstoredintothearrayelement.
– If Tisareferencetype,thenitmustbestring.
S must also be a string because the class string is the final class. The saved value of the array
element,andthevalueofrhsExpressionareusedtoperformthebinaryoperation(stringconcatenation)
of the compound assignment operator ‘+=’. If this operation completes abruptly, then so does the
assignmentexpression. Inthatcase,noassignmentoccurs.
– Iftheevaluationcompletesnormally,thenthestringresultofthebinaryoperationisstoredintothe
arrayelement.
3. IflhsExpressionisarecordaccessexpression(seeRecordIndexingExpression):
7.29. Assignment 143
ArkTSSpecification,Release1.2.0
• The object reference subexpression of lhsExpression is evaluated. If this evaluation completes abruptly,
thensodoestheassignmentexpression. Inthatcase, theindexsubexpressionandrhsExpressionarenot
evaluated,andnoassignmentoccurs.
• If this evaluation completes normally, then the index subexpression of lhsExpression is evaluated. If the
evaluationcompletesabruptly,thensodoestheassignmentexpression. Inthatcase,rhsExpressionisnot
evaluated,andnoassignmentoccurs.
• Ifthisevaluationcompletesnormally,thevalueoftheobjectreferencesubexpressionandthevalueofindex
subexpressionaresaved,thenrhsExpressionisevaluated. Iftheevaluationcompletesabruptly,thensodoes
theassignmentexpression. Inthatcase,noassignmentoccurs.
• If this evaluation completes normally, the saved values of the object reference subexpression and index
subexpression(asthekey)areusedtogetthevaluethatismappedtothekey(seeRecordIndexingExpres-
sion),thenthisvalueandthevalueofrhsExpressionareusedtoperformthebinaryoperationasindicated
by the compound assignment operator. If the operation completes abruptly, then so does the assignment
expression. Inthatcase,noassignmentoccurs.
• Iftheevaluationcompletesnormally,thentheresultofthebinaryoperationisstoredasthekey-valuepair
intherecordinstance(asinSimpleAssignmentOperator).
#### 7.29.3 Left-Hand-Side Expressions

Left-hand-sideexpressionisanexpressionthatisoneofthefollowing:
• Namedvariable;
• Fieldorsetterresultantfromafieldaccess(seeFieldAccessExpression);or
• Arrayorrecordelementaccess(seeIndexingExpressions).
Acompile-timeerroroccursinthefollowingsituations:
• Expressioncontainsthechainingoperator‘?.’(seeChainingOperator);
• Resultofexpressionisnotavariable.
### 7.30 Ternary Conditional Expressions

Theternaryconditionalexpression‘condition?whenTrue:whenFalse’usesthebooleanvalueofthefirstexpression
(condition)todecidewhichofothertwoexpressionstoevaluate:
ternaryConditionalExpression:
expression '?' expression ':' expression
;
Theternaryconditionaloperatorgroupsright-to-left(i.e.,themeaningof𝑎?𝑏:𝑐?𝑑:𝑒?𝑓 :𝑔and𝑎?𝑏:(𝑐?𝑑:(𝑒?𝑓 :𝑔))
isthesame).
Theternaryconditionaloperator‘condition?whenTrue:whenFalse’consistsofthreeoperandexpressionswiththe
separators‘?’betweenthefirstandthesecondexpression,and‘:’ betweenthesecondandthethirdexpression.
144 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
Acompile-timeerroroccursifthefirstexpressionisnotoftypeboolean,oratypementionedinExtendedConditional
Expressions.
Typeoftheternaryconditionalexpressionisdeterminedastheunionoftypesofthesecondandthethirdexpressions
furthernormalizedinaccordancewiththeprocessdiscussedinUnionTypesNormalization. Ifthesecondandthethird
expressionsareofthesametype,thenthisisthetypeoftheconditionalexpression.
Thefollowingstepsareperformedastheevaluationofaternaryconditionalexpressionoccursatruntime:
1. Thefirstoperand(condition)ofaternaryconditionalexpressionisevaluatedfirst.
2. Ifthevalueofthefirstoperandistrue,thenthesecondoperandexpression(whenTrue)isevaluated. Otherwise,
thethirdoperandexpression(whenFalse)isevaluated. Theresultofsuccessfulevaluationistheresultofthe
ternaryconditionalexpression.
Theexamplesbelowrepresentdifferentscenarioswithstandaloneexpressions:
class A {}
1
class B extends A {}
2
3
condition ? new A() : new B() // A | B => A
4
5
condition ? 5 : 6 // int
6
7
condition ? "5" : 6 // "5" | int
8
### 7.31 String Interpolation Expressions

‘Stringinterpolationexpression’isamultilinestringliteral,i.e.,astringliteraldelimitedwithbackticks(seeMultiline
StringLiteralfordetail)thatcontainsatleastoneembeddedexpression.
Thesyntaxofstringinterpolationexpressionispresentedbelow:
stringInterpolation:
'(cid:96)' (BacktickCharacter | embeddedExpression)* '(cid:96)'
;
embeddedExpression:
'${' expression '}'
;
An ‘embedded expression’ is an expression specified inside curly braces preceded by the dollar sign ‘$’. A string
interpolationexpressionisoftypestring(seeTypestring).
Whenevaluatingastringinterpolationexpression,theresultofeachembeddedexpressionsubstitutesthatembedded
expression. An embedded expression must be of type string. Otherwise, the implicit conversion to string takes
placeinthesamewayaswiththestringconcatenationoperator(seeStringConcatenation):
let a = 2
1
let b = 2
2
console.log((cid:96)The result of ${a} * ${b} is ${a * b}(cid:96))
3
// prints: The result of 2 * 2 is 4
4
7.31. StringInterpolationExpressions 145
ArkTSSpecification,Release1.2.0
Thestringconcatenationoperatorcanbeusedtorewritetheaboveexampleasfollows:
let a = 2
1
let b = 2
2
console.log("The result of " + a + " * " + b + " is " + a * b)
3
Anembeddedexpressioncancontainnestedmultilinestrings.
### 7.32 Lambda Expressions

Lambdaexpressionfullydefinesaninstanceofafunctiontype(seeFunctionTypes)byprovidingoptionalannotation
usage(seeUsingAnnotations),optionalasyncmark(seeAsyncLambdas),mandatorylambdasignature,anditsbody.
Thedeclarationoflambdaexpressionisgenerallysimilartothatofafunctiondeclaration(seeFunctionDeclarations),
exceptthatalambdaexpressionhasnofunctionnamespecified,andcanhavetypesofparametersomitted.
Thesyntaxoflambdaexpressionispresentedbelow:
lambdaExpression:
annotationUsage? 'async'? lambdaSignature '=>' lambdaBody
;
lambdaBody:
expression | block
;
lambdaSignature:
'(' lambdaParameterList? ')' returnType?
| identifier
;
lambdaParameterList:
lambdaParameter (',' lambdaParameter)* (',' restParameter)? ','?
| restParameter ','?
;
lambdaParameter:
annotationUsage? (lambdaRequiredParameter | lambdaOptionalParameter)
;
lambdaRequiredParameter:
identifier (':' type)?
;
lambdaOptionalParameter:
identifier '?' (':' type)?
;
lambdaRestParameter:
'...' lambdaRequiredParameter
;
146 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
TheusageofannotationsisdiscussedinUsingAnnotations.
Theexamplesofusagearepresentedbelow:
(x: number): number => { return Math.sin(x) } // block as lambda body
1
(x: number) => Math.sin(x) // expression as lambda body
2
e => e // shortest form of lambda
3
Alambdaexpressionevaluationcreatesaninstanceofafunctiontype(seeFunctionTypes)asdescribedindetailin
RuntimeEvaluationofLambdaExpressions.
#### 7.32.1 Lambda Signature

Similarlytofunctiondeclarations(seeFunctionDeclarations),alambdasignatureiscomposedofformalparameters
andoptionalreturntypes. Unlikefunctiondeclarations,typeannotationsofformalparameterscanbeomitted.
function foo<T> (a: (p1: T, ...p2: T[]) => T) {}
1
// All calls to foo pass valid lambda expressions in different forms
2
foo (e => e)
3
foo ((e1, e2) => e1)
4
foo ((e1, e2: Object) => e1)
5
foo ((e1: Object, e2) => e1)
6
foo ((e1: Object, e2, e3) => e1)
7
foo ((e1: Object, ...e2) => e1)
8
9
foo ((e1: Object, e2: Object) => e1)
10
11
function bar<T> (a: (...p: T[]) => T) {}
12
// Type can be omitted for the rest parameter
13
bar ((...e) => e)
14
15
function goo<T> (a: (p?: T) => T) {}
16
// Type can be omitted for the optional parameter
17
goo ((e?) => e)
18
ThespecificationofscopeisdiscussedinScopes,andshadowingdetailsofformalparameterdeclarationsinShadowing
byParameter.
Acompile-timeerroroccursif:
• Lambdaexpressiondeclarestwoformalparameterswiththesamename.
• Formalparametercontainsnotypeprovided,andtypecannotbederivedbyTypeInference.
7.32. LambdaExpressions 147
ArkTSSpecification,Release1.2.0
#### 7.32.2 Lambda Body

Lambda body can be a single expression or a block (see Block). Similarly to the body of a method or a function, a
lambdabodydescribesthecodetobeexecutedwhenalambdaexpressioncalloccurs(seeFunctionCallExpression).
Themeaningsofnames,andofthekeywordsthisandsuper(alongwiththeaccessibilityofthereferreddeclarations)
arethesameasinthesurroundingcontext. However,lambdaparametersintroducenewnames.
Ifanylocalvariableorformalparameterofthesurroundingcontextisusedbutnotdeclaredinalambdabody,thenthe
localvariableorformalparameteriscaptured bythelambda.
Ifaninstancememberofthesurroundingtypeisusedinthelambdabodydefinedinamethod,thenthisiscaptured
bythelambda.
Acompile-timeerroroccursifalocalvariableisusedinalambdabodybutisneitherdeclaredinnorassignedbefore
it.
Ifalambdabodyisasingleexpression,thenitishandledasfollows:
• If the expression is a call expression with return type void, then the body is equivalent to the block: {
expression }.
• Otherwise,thebodyisequivalenttotheblock: { return expression }.
Iflambdasignaturereturntypeisnot void(seeTypevoid)or never(seeTypenever),andtheexecutionpathofthe
lambdabodyhasnoreturnstatement(seereturnStatements)ornosingleexpressionasabody, thenacompile-time
erroroccurs.
#### 7.32.3 Lambda Expression Type

Lambdaexpressiontypeisafunctiontype(seeFunctionTypes)thathasthefollowing:
• Lambdaparameters(ifany)asparametersofthefunctiontype;and
• Lambdareturntypeasthereturntypeofthefunctiontype.
Note. Lambdareturntypecanbeinferredfromthelambdabodyandthusthereturntypecanbedroppedoff.
const lambda = () => { return 123 } // Type of the lambda is () => int
1
const int_var: int = lambda()
2
#### 7.32.4 Runtime Evaluation of Lambda Expressions

Theevaluationofalambdaexpressionitselfnevercausestheexecutionofthelambdabody. Ifcompletingnormallyat
runtime,theevaluationofalambdaexpressionproducesanewinstanceofafunctiontype(seeFunctionTypes)that
correspondstothelambdasignature. Inthatcase,itissimilartotheevaluationofaclassinstancecreationexpression
(seeNewExpressions).
If the available space is not sufficient for a new instance to be created, then the evaluation of the lambda expression
completesabruptly,andOutOfMemoryErroristhrown.
Everytimealambdaexpressionisevaluated,theoutervariablesreferredtobythelambdaexpressionarecapturedas
follows:
148 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
function foo() {
1
let y: int = 1
2
3
let x = () => { return y+1 } // 'y' is *captured*.
console.log(x()) // Output: 2
4
}
5
Thecapturedvariableisnotacopyoftheoriginalvariable. Ifthevalueofthevariablecapturedbythelambdachanges,
thentheoriginalvariableisimpliedtochange:
function foo() {
1
let y: int = 1
2
3
let x = () => { y++ } // 'y' is *captured*.
console.log(y) // Output: 1
4
x()
5
console.log(y) // Output: 2
6
}
7
Capturingwithinthefunctionscopeishighlightedbythefollowingexample:
function capturingFunction() { // Function scope
1
let v: number = 0 // A captured variable
2
return (p: number) => {
3
console.log ("Previous value: ", v, " new value: ", p)
4
v = p
5
}
6
}
7
8
const func1 = capturingFunction ()
9
const func2 = capturingFunction ()
10
// Note: func1 and func2 are two different function type instances
11
12
func1(11) // Previous value: 0 new value: 11
13
func2(22) // Previous value: 0 new value: 22
14
func1(33) // Previous value: 11 new value: 33
15
func2(44) // Previous value: 22 new value: 44
16
/* Note:
17
18
func1 calls work with their own version of variable 'v'
19
func2 calls work with their own version of variable 'v'
*/
20
Capturingwithintheloopscopeishighlightedbythefollowingexample:
const l = () => {}
1
const storage = [l, l, l, l, l] // fill array with some lambdas
2
3
for (let index = 0; index < 5; index++) {
4
storage [index] = () => { console.log ("Index ", index) }
5
// Every lambda captures loop index variable
6
}
7
for (let index = 0; index < 5; index++) {
8
storage[index]() // Captured indices printed
9
}
10
7.32. LambdaExpressions 149
ArkTSSpecification,Release1.2.0
### 7.33 Constant Expressions

Constantexpressionsareexpressionswithvaluesthatcanbeevaluatedatcompiletime.
Thesyntaxofconstantexpressionispresentedbelow:
constantExpression:
expression
;
Aconstantexpressionisanexpressionofavaluetype(seeValueTypes),oroftypestringthatcompletesnormally
whilebeingcomposedonlyofthefollowing:
• Literalsofapredefinedvaluetypes,andliteralsoftypestring(seeLiterals);
• Enumerationtypeconstants;
• Unaryoperators‘+’,‘-’,‘~’,and‘!’,butnot‘++’or‘--’(seeUnaryPlus,UnaryMinus,PrefixIncrement,and
PrefixDecrement);
• Castingconversionstonumerictypes(seeCastExpression);
• Multiplicativeoperators‘*’,‘/’,and‘%’(seeMultiplicativeExpressions);
• Additiveoperators‘+’and‘-’(seeAdditiveExpressions);
• Shiftoperators‘<<’,‘>>’,and‘>>>’(seeShiftExpressions);
• Relationaloperators‘<’,‘<=’,‘>’,and‘>=’(seeRelationalExpressions);
• Equalityoperators‘==’and‘!=’(seeEqualityExpressions);
• Bitwiseandlogicaloperators‘&’,‘^’,and‘|’(seeBitwiseandLogicalExpressions);
• Conditional-and operator ‘&&’ (see Conditional-And Expression), and conditional-or operator ‘||’ (see
Conditional-OrExpression);
• Ternaryconditionaloperator‘condition?whenTrue:whenFalse’(seeTernaryConditionalExpressions);
• Parenthesizedexpressions(seeParenthesizedExpression)thatcontainconstantexpressions;
• Simplenamesorqualifiednamesthatrefertoconstants(seeConstantDeclarations)withconstantexpressions
asinitializers,declaredinthesamemodule.
Theexamplesofconstantexpressionsarepresentedbelow:
const a = 2
1
2
// Constant expressions:
3
1 + 2
4
a + 1
5
"aa" + "bb"
6
(a < 0) || (a > 5)
7
Note. Thefollowingexpressionsarenotconstantexpressions:
150 Chapter7. Expressions
ArkTSSpecification,Release1.2.0
let x = 2
1
2
// non-constant expressions:
3
x + 1
4
0x7f as short
5
7.33. ConstantExpressions 151
ArkTSSpecification,Release1.2.0
152 Chapter7. Expressions
CHAPTER
EIGHT
STATEMENTS
Statementsaredesignedtocontrolexecution.
Thesyntaxofstatementsispresentedbelow:
statement:
expressionStatement
| block
| localDeclaration
| ifStatement
| loopStatement
| breakStatement
| continueStatement
| returnStatement
| switchStatement
| throwStatement
| tryStatement
;
### 8.1 Normal and Abrupt Statement Execution

Theactionsthateverystatementperformsinanormalmodeofexecutionarespecificfortheparticularkindofstatement.
Normalmodesofevaluationforeachkindofstatementaredescribedinthefollowingsections.
A statement execution is considered to complete normally if the desired action is performed without an error being
thrown. Onthecontrary,astatementexecutionisconsideredtocompleteabruptlyifitcausesanerrorthrown.
### 8.2 Expression Statements

Anyexpressioncanbeusedasastatement.
Thesyntaxofexpressionstatementispresentedbelow:
153
ArkTSSpecification,Release1.2.0
expressionStatement:
expression
;
Theexecutionofastatementleadstotheexecutionoftheexpression. Theresultofsuchexecutionisdiscarded.
### 8.3 Block

Asequenceofstatements(seeStatements)enclosedinbalancedbracesformsablock.
Thesyntaxofblockstatementispresentedbelow:
block:
'{' statement* '}'
;
Theexecutionofablockmeansthatallblockstatements, excepttypedeclarations, areexecutedoneafteranotherin
thetextualorderoftheirappearancewithintheblockwhileanerroristhrown(seeErrors),oruntilareturnoccurs(see
returnStatements).
If a block is the body of a functionDeclaration (see Function Declarations) or a classMethodDeclaration
(seeMethodDeclarations)declaredimplicitlyorexplicitlywithreturntypevoid(seeTypevoid),thentheblockcan
containnoreturnstatementatall. Suchablockisequivalenttoonethatendsinareturnstatement,andisexecuted
accordingly.
### 8.4 Local Declarations

Localdeclarationsdefinenewmutableorimmutablevariableswithintheenclosingcontext.
Letandconstdeclarationshavetheinitializationpartthatpresumesexecution,andactuallyactasstatements.
Thesyntaxoflocaldeclarationispresentedbelow:
localDeclaration:
annotationUsage?
( variableDeclaration
| constantDeclaration
)
;
154 Chapter8. Statements
ArkTSSpecification,Release1.2.0
Thevisibilityofalocaldeclarationnameisdeterminedbythesurroundingfunctionormethod,andbytheblockscope
rules(seeScopes). Inordertoavoidambiguousinterpretation,appropriatesectionsofthisSpecificationarededicated
toadetaileddiscussionofthefollowingentities:
• ifStatements,
• forStatements,
• for-ofStatements.
TheusageofannotationsisdiscussedinUsingAnnotations.
### 8.5 if Statements

Anifstatementallowsexecutingalternativestatements(ifprovided)undercertainconditions.
Thesyntaxofifstatementispresentedbelow:
ifStatement:
'if' '(' expression ')' thenStatement
('else' elseStatement)?
;
thenStatement:
statement
;
elseStatement:
statement
;
Typeofexpressionmustbeboolean,oratypementionedinExtendedConditionalExpressions. Otherwise,acompile-
timeerroroccurs.
Ifanexpressionissuccessfullyevaluatedastrue,thenathenStatementisexecuted. Otherwise,anelseStatement
isexecuted(ifprovided).
Anyelsecorrespondstothenearestprecedingifofanifstatement:
if (Cond1)
1
if (Cond2) statement1
2
else statement2 // Executes only if: Cond1 && !Cond2
3
ABlockcanbeusedtocombinetheelsepartwiththeinitialifasfollows:
if (Cond1) {
1
if (Cond2) statement1
2
}
3
else statement2 // Executes if: !Cond1
4
IfthenStatementorelseStatementisanykindofastatementbutnotablock(seeBlock),thennoblockscope(see
Scopes)iscreatedforsuchastatement.
8.5. if Statements 155
ArkTSSpecification,Release1.2.0
function foo(Cond1: boolean) {
1
if (Cond1) let x: number = 1
2
x = 2 // OK
3
4
if (Cond1) {
5
let x: number = 10; // OK, then-block scope
6
let y: number = x;
7
}
8
else {
9
let x: number = 20 // OK, no conflict, else-block scope
10
y = x; // CTE, no y in scope
11
}
12
13
console.log(x) // OK, prints 2
14
console.log(y) // CTE, y unknown
15
}
16
### 8.6 Loop Statements

ArkTShasfourkindsofloops. Aloopofeachkindcanbeoptionallylabelledwithanidentifier. Theidentifiercanbe
usedonlybythebreakStatementsandcontinueStatementscontainedintheloopbody.
Thesyntaxofloopstatementsispresentedbelow:
loopStatement:
(identifier ':')?
whileStatement
| doStatement
| forStatement
| forOfStatement
;
Acompile-timeerroroccursifthelabelidentifierisnotusedwithinloopStatement,orisusedinlambdaexpressions
(seeLambdaExpressions)withinaloopbody.
label: for (i = 1; i < 10; i++) {
1
const f1 = () => {
2
while (true) {
3
continue label // Compile-time error
4
}
5
}
6
const f2 = () => {
7
do
8
break label // Compile-time error
9
while (true)
10
}
11
}
12
156 Chapter8. Statements
ArkTSSpecification,Release1.2.0
### 8.7 while Statements and do Statements

Awhilestatementandadostatementevaluateanexpressionandexecutethestatementrepeatedlytilltheexpression
valueistrue. ThekeydifferenceisthatawhileStatementstartsfromevaluatingandcheckingtheexpressionvalue,
andadoStatementstartsfromexecutingthestatement.
Thesyntaxofwhileanddostatementsispresentedbelow:
whileStatement:
'while' '(' expression ')' statement
;
doStatement
: 'do' statement 'while' '(' expression ')'
;
Typeofexpressionmustbeboolean,oratypementionedinExtendedConditionalExpressions. Otherwise,acompile-
timeerroroccurs.
### 8.8 for Statements

Thesyntaxofforstatementsispresentedbelow:
forStatement:
'for' '(' forInit? ';' forContinue? ';' forUpdate? ')' statement
;
forInit:
expressionSequence
| variableDeclarations
;
forContinue:
expression
;
forUpdate:
expressionSequence
;
TypeofforContinueexpressionmustbeboolean,oratypementionedinExtendedConditionalExpressions. Other-
wise,acompile-timeerroroccurs.
// existing variable is used as a loop index variable
1
let i: number
2
for (i = 1; i < 10; i++) {
3
(continuesonnextpage)
8.7. whileStatementsanddoStatements 157
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
console.log(i)
4
}
5
6
// new variable is declared as a loop index variable with its type
7
// explicitly specified
8
for (let i: number = 1; i < 10; i++) {
9
console.log(i)
10
}
11
12
// new variable is declared as loop index variable with its type
13
// inferred from its initialization part of the declaration
14
for (let i = 1; i < 10; i++) {
15
console.log(i)
16
}
17
A variable declared in the forInit-part has the loop scope. It can be used in a forContinue expression, a forUpdate
expression,asingle-bodystatement,orinabodyblockifenclosedinparentheses:
// forInit declaration and no body block
1
let k: number = 0
2
for (let i: number = 1; i < 10; i++)
3
k += i
4
console.log(k)
5
// i = k // CTE when uncommented
6
let i: number = k // OK
7
### 8.9 for-of Statements

Afor-ofloopiterateselementsof arrayorstring,oraninstanceofiterableclassorinterface(seeIterableTypes).
Thesyntaxoffor-ofstatementsispresentedbelow:
forOfStatement:
'for' '(' forVariable 'of' expression ')' statement
;
forVariable:
identifier | ('let' | 'const') identifier (':' type)?
;
Acompile-timeerroroccursifthetypeofanexpressionisnotarray,string,oraniterabletype.
Theexecutionofa for-of loopstartsfromtheevaluationof expression. Iftheevaluationissuccessful, thenthe
resultantexpressionisusedforloopiterations(executionofthestatement). Oneachiteration,forVariableissetto
successiveelementsofthearray,string,ortheresultofclassiteratoradvancement.
If forVariable has the modifiers let or const, then a new variable is declared in the loop scope. The new variable
isaccessible onlyinside theloop body. Otherwise, thevariableis asdeclared above. The modifier const prohibits
assignmentsintoforVariable,whileletallowsmodifications.
158 Chapter8. Statements
ArkTSSpecification,Release1.2.0
ThetypeofforVariabledeclaredinsidetheloopisinferredtobethatoftheiterated elements,namely:
• T,if Array<T>orFixedArray<T>instanceisiterated;
• string,if stringvalueisiterated;
• Typeargumentoftheiterator,ifaninstanceoftheiterabletypeisiterated.
IfforVariableisdeclaredoutsidetheloop,thenthetypeofaniteratedelementmustbeassignable(seeAssignability)
tothetypeofthevariable. Otherwise,acompile-timeerroroccurs.
1
// existing variable 's'
let s : string
2
for (s of "a string object") {
3
console.log(s)
4
}
5
6
7
// new variable 's', its type is inferred from expression after 'of'
for (let s of "a string object") {
8
console.log(s)
9
}
10
11
12
// new variable 'element', its type is inferred from expression after 'of'.
13
// as 'const' it cannot be assigned with a new value in the loop body
for (const element of [1, 2, 3]) {
14
console.log(element)
15
16
element = 66 // Compile-time error as 'element' is 'const'
}
17
ExplicittypeannotationofforVariableisallowedasanexperimentalfeature(seeFor-ofExplicitTypeAnnotation).
### 8.10 break Statements

AbreakstatementtransferscontroloutoftheenclosingloopStatementorswitchStatement. Ifabreakstatement
isusedoutsidealoopStatementoraswitchStatement,thenacompile-timeerroroccurs.
Thesyntaxofbreakstatementispresentedbelow:
breakStatement:
'break' identifier?
;
Abreakstatementwiththelabelidentifiertransferscontroloutoftheenclosingstatementwiththesamelabelidentifier.
Ifthereisnoenclosingloopstatementwiththesamelabelidentifier(withinthebodyofthesurroundingfunctionor
method),thenacompile-timeerroroccurs.
A statement without a label transfers control out of the innermost enclosing switch, while, do, for, or for-of
statement. If breakStatementisplacedoutsideloopStatementorswitchStatement,thenacompile-timeerror
occurs.
Examplesof breakstatementswithandwithoutalabelarepresentedbelow:
8.10. breakStatements 159
ArkTSSpecification,Release1.2.0
// Single iteration
1
while (true) {
2
console.log("iteration") // get printed exactly once
3
break;
4
}
5
6
let a: number = 0
7
outer:
8
do {
9
for (a = 0; a < 10; a++) {
10
if (a == 1) break outer
11
console.log("inner") // get printed only once
12
}
13
console.log(a) // Never reached
14
} while (true) // condition never used
15
### 8.11 continue Statements

A continue statement stops the execution of the current loop iteration, and transfers control to the next iteration.
Appropriatechecksofloopexitconditionsdependonthekindoftheloop.
Thesyntaxofcontinuestatementispresentedbelow:
continueStatement:
'continue' identifier?
;
Acontinuestatementwithnolabeltransferscontroltothenextiterationoftheenclosingloopstatement. Ifthereis
noenclosingloopstatementwithinthebodyofthesurroundingfunctionormethod,thenacompile-timeerroroccurs.
Acontinuestatementwiththelabelidentifier transferscontroltothenextiterationoftheenclosingloopstatement
withthesamelabelidentifier. Ifthereisnoenclosingloopstatementwiththesamelabelidentifier(withinthebodyof
thesurroundingfunctionormethod),thenacompile-timeerroroccurs.
Examplesof continuestatementswithandwithoutalabelarepresentedbelow:
// continue // would cause CTE if uncommented
1
2
// continue without label
3
// will print 0, 1, 2, 4 (3 skipped)
4
for (let a: number = 0; a < 5; a++){
5
if (a == 3) continue
6
console.log("a = " + a)
7
}
8
9
let a: number
10
outer:
11
do {
12
for (a = 0; a < 10; a++) {
13
if (a > 1) continue outer
14
(continuesonnextpage)
160 Chapter8. Statements
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
console.log("inner") // get printed only twice
15
}
16
console.log("Outer") // Never reached
17
} while (false)
18
### 8.12 return Statements

Areturnstatementcanhaveornothaveanexpression.
Thesyntaxofreturnstatementispresentedbelow:
returnStatement:
'return' expression?
;
A return statement with expression can only occur inside a function, a method, or a lambda body with non-void
returntype.
Areturnstatement(withnoexpression)canoccurinsideoneofthefollowing:
• Initializerblock;
• Constructorbody;
• Function,method,orlambdabodywithreturntypevoid(seeTypevoid);
Acompile-timeerroroccursifareturnstatementisfoundin:
• Top-levelstatements(seeTop-LevelStatements);
• Functionsormethodswithreturntypevoid(seeTypevoid)thathaveanexpression;
• Functionsormethodswithanon-voidreturntypethathavenoexpression.
TheexecutionofareturnStatementleadstotheterminationofthesurroundingfunction,method,orinitializer. If
anexpressionisprovided,theresultantvalueistheevaluatedexpression.
In case of constructors, initializer blocks, and top-level statements, the control is transferred out of the scope of the
construction,butnoresultisrequired. Otherstatementsofthesurroundingfunction,methodbody,initializerblock,or
top-levelstatementarenotexecuted.
### 8.13 switch Statements

Aswitchstatementtransferscontroltoastatementorablockbyusingtheresultofsuccessfulevaluationofthevalue
ofaswitchexpression.
Thesyntaxofswitchstatementispresentedbelow:
8.12. returnStatements 161
ArkTSSpecification,Release1.2.0
switchStatement:
(identifier ':')? 'switch' '(' expression ')' switchBlock
;
switchBlock
: '{' caseClause* defaultClause? caseClause* '}'
;
caseClause
: 'case' expression ':' statement*
;
defaultClause
: 'default' ':' statement*
;
Theswitchexpressiontypemustbeoftypechar,byte,short,int,long,string,orenum.
If available, an optional identifier allows the break statement to transfer control out of a nested switch or loop
statement(seebreakStatements).
Acompile-timeerroroccursifnotallofthefollowingistrue:
• Everycaseexpressiontypeisassignable(seeAssignability)tothetypeoftheswitchstatementexpression.
• Inaswitchstatementexpressionoftypeenum,everycaseexpressionassociatedwiththeswitchstatementis
oftypeenum.
• Notwocaseconstantexpressions(seeConstantExpressions)haveidenticalvalues.
• Nocaseexpressionisnull.
let arg = prompt("Enter a value?");
1
switch (arg) {
2
case '0':
3
case '1':
4
console.log('One or zero')
5
break
6
case '2':
7
console.log('Two')
8
break
9
default:
10
console.log('An unknown value')
11
}
12
Theexecutionofaswitchstatementstartsfromtheevaluationoftheswitchexpression.
Thevalueoftheswitchexpressioniscomparedrepeatedlytothevalueofcaseexpressionsstartingfromthetoptill
thefirstmatch. Thematchmeansthatparticularcaseexpressionvalueequalsthevalueoftheswitchexpressionin
termsoftheoperator‘==’. However,iftheexpressionvalueisoftypestring,thentheequalityforstringsdetermines
theequality.
So,incaseofmatchexecutionistransferredtothesetofstatementsofthecaseClausewherematchoccurred. Ifthis
set of statements executes break statement then the whole switch statement terminates. If no break statement was
executedthenexecutioncontinuesthroughallremainingcaseClause*saswellas*defaultClauseatlastifitispresent.
IfnomatchoccurredanddefaultClauseispresentthenitisexecuted.
162 Chapter8. Statements
ArkTSSpecification,Release1.2.0
### 8.14 throw Statements

A throw statement causes an error object to be created and raised (see Error Handling). It immediately transfers
control, and can exit multiple statements, constructors, functions, and method calls until a try statement (see try
Statements)isfoundthatcatchesthevaluethrown. Ifnotrystatementisfound,thenUncaughtExceptionErroris
thrown.
Thesyntaxofthrowstatementispresentedbelow:
throwStatement:
'throw' expression
;
Theexpressiontypemustbeassignable(seeAssignability)totypeError. Otherwise,acompile-timeerroroccurs.
Thisimpliesthattheobjectthrownisnevernull.
Errorscanbethrownatanyplaceinthecode.
### 8.15 try Statements

Atrystatementrunsblockofcode,andprovidesoptionalcatchclausetohandleerrors(seeErrorHandling)which
mayoccurduringblockofcodeexecution.
Thesyntaxoftrystatementispresentedbelow:
tryStatement:
'try' block catchClause? finallyClause?
;
catchClause:
'catch' '(' identifier ')' block
;
finallyClause:
'finally' block
;
Atrystatementmustcontaineitherafinallyclause,oracatchclause. Otherwise,acompile-timeerroroccurs.
Ifthetryblockcompletesnormally,thennoactionistaken,andnocatchclauseblockisexecuted.
Ifanerroristhrowninthetryblockdirectlyorindirectly,thenthecontrolistransferredtothecatchclause.
8.14. throwStatements 163
ArkTSSpecification,Release1.2.0
#### 8.15.1 catch Clause

Acatchclauseconsistsoftwoparts:
• Acatchidentifierthatprovidesaccesstoanobjectassociatedwiththeerrorthrown;and
• Ablockofcodethathandlestheerror.
ThetypeofcatchidentifierinsidetheblockisError(seeErrorHandling).
class ZeroDivisor extends Error {}
1
2
function divide(a: number, b: number): number {
3
if (b == 0)
4
throw new ZeroDivisor()
5
return a / b
6
}
7
8
function process(a: number, b: number): number {
9
try {
10
let res = divide(a, b)
11
12
// further processing ...
13
return res
14
}
15
catch (e) {
16
return e instanceof ZeroDivisor? -1 : 0
17
}
18
}
19
Acatchclausehandlesallerrorsatruntime. Itreturns‘-1’fortheZeroDivisor,and‘0’forallothererrors.
#### 8.15.2 finally Clause

Afinallyclausedefinesthesetofactionsintheformofablocktobeexecutedwithoutregardtowhetheratry-catch
completesnormallyorabruptly.
Thesyntaxoffinallyclauseispresentedbelow:
finallyClause:
'finally' block
;
Afinallyblockisexecutedwithoutregardtohow(byreachingreturnortry-catchendorraisingnewerror)the
programcontrolistransferredout. Thefinallyblockisparticularlyusefultoensureproperresourcemanagement.
Anyrequiredactions(e.g.,flushbuffersandclosefiledescriptors)canbeperformedwhileleavingthetry-catch:
class SomeResource {
// some API
// ...
close() {}
}
(continuesonnextpage)
164 Chapter8. Statements
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
function ProcessFile(name: string) {
let r = new SomeResource()
try {
// some processing
}
finally {
// finally clause will be executed after try-catch is
executed normally or abruptly
r.close()
}
}
#### 8.15.3 try Statement Execution

1. Atryblockandtheentiretrystatementcompletenormallyifnocatchblockisexecuted. Theexecutionofa
tryblockcompletesabruptlyifanerroristhrowninsidethetryblock.
2. Thetheexecutionofatryblockcompletesabruptlyiferrorxisthrowninsidethetryblock. Ifthecatchclause
ispresent,andtheexecutionofthebodyofthecatchclausecompletesnormally,thentheentiretrystatement
completesnormally. Otherwise,thetrystatementcompletesabruptly.
3. Ifnocatchclauseisinplace,thentheerrorispropagatedtothesurroundingandcallerscopesuntilreaching
thescopewiththe catchclausetohandletheerror. Ifthereisnosuchscope, thenthewholecoroutinestack
(seeCoroutines(Experimental))isdiscarded. Subsequentstepsarethendefinedbytheexecutionenvironment.
4. If finally clause is in place, and its execution completes abruptly, then the try statement also completes
abruptly.
8.15. tryStatements 165
ArkTSSpecification,Release1.2.0
166 Chapter8. Statements
CHAPTER
NINE
CLASSES
Classdeclarationsintroducenewreferencetypesanddescribethemanneroftheirimplementation.
Aclassbodycontainsdeclarationsandinitializerblocks.
Declarationscanintroduceclassmembers(seeClassMembers)orclassconstructors(seeConstructorDeclaration).
Thebodyofthedeclarationofamembercomprisesthescopeofadeclaration(seeScopes).
Classmembersinclude:
• Fields,
• Methods,and
• Accessors.
Classmemberscanbedeclared orinherited.
Everymemberisassociatedwiththeclassdeclarationitisdeclaredin.
Field,method,accessorandconstructordeclarationscanhavethefollowingaccessmodifiers(seeAccessModifiers):
• Public,
• Protected,
• Private.
Everyclassdefinestwoclass-levelscopes(seeScopes): oneforinstancemembers,andtheotherforstaticmembers. It
meansthattwomembersofaclasscanhavethesamenameifoneisstaticwhiletheotherisnot.
### 9.1 Class Declarations

Everyclassdeclarationdefinesaclasstype,i.e.,anewnamedreferencetype.
Theclassnameisspecifiedbyanidentifierinsideaclassdeclaration.
If typeParametersaredefinedinaclassdeclaration,thenthatclassisagenericclass(seeGenerics).
Thesyntaxofclassdeclarationispresentedbelow:
classDeclaration:
classModifier? 'class' identifier typeParameters?
classExtendsClause? implementsClause?
(continuesonnextpage)
167
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
classMembers
;
classModifier:
'abstract' | 'final'
;
ClasseswiththefinalmodifierareanexperimentalfeaturediscussedinFinalClasses.
ThescopeofaclassdeclarationisspecifiedinScopes.
Anexampleofaclassispresentedbelow:
class Point {
1
public x: number
2
public y: number
3
public constructor(x : number, y : number) {
4
this.x = x
5
this.y = y
6
}
7
public distanceBetween(other: Point): number {
8
return Math.sqrt(
9
(this.x - other.x) * (this.x - other.x) +
10
(this.y - other.y) * (this.y - other.y)
11
)
12
}
13
static origin = new Point(0, 0)
14
}
15
#### 9.1.1 Abstract Classes

Aclasswiththemodifierabstractisknownasabstractclass. Anabstractclassisaclassthatcannotbeinstantiated,
i.e., no objects of this type can be created. It serves as a blueprint for other classes by defining common fields and
methodsthatsubclassesmustimplement. Abstractclassescancontainbothabstractandconcretemethods.
Acompile-timeerroroccursifanattemptismadetocreateaninstanceofanabstractclass:
abstract class X {
1
field: number
2
constructor (p: number) { this.field = p }
3
}
4
let x = new X(42)
5
// Compile-time error: Cannot create an instance of an abstract class.
6
Subclassesofanabstractclasscanbeabstractornon-abstract. Anon-abstractsubclassofanabstractsuperclasscanbe
instantiated. Asaresult,aconstructorfortheabstractclass,andfieldinitializersfornon-staticfieldsofthatclassare
executed:
abstract class Base {
1
field: number
2
(continuesonnextpage)
168 Chapter9. Classes
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
constructor (p: number) { this.field = p }
3
}
4
5
class Derived extends Base {
6
constructor (p: number) { super(p) }
7
}
8
A method with the modifier abstract is considered an abstract method (see Abstract Methods). Abstract methods
havenobodies,i.e.,theycanbedeclaredbutnotimplemented.
Onlyabstractclassescanhaveabstractmethods. Acompile-timeerroroccursifanon-abstractclasshasanabstract
method:
class Y {
1
abstract method (p: string)
2
/* Compile-time error: Abstract methods can only
3
be within an abstract class. */
4
}
5
Acompile-timeerroroccursifanabstractmethoddeclarationcontainsthemodifiersfinaloroverride.
abstract class Y {
1
final abstract method (p: string)
2
// Compile-time error: Abstract methods cannot be final
3
}
4
### 9.2 Class Extension Clause

AllclassesexceptclassObjectcancontaintheextendsclausethatspecifiesthebaseclass,orthedirectsuperclass
ofthecurrentclass. Inthissituation,thecurrentclassisaderivedclass,oradirectsubclass. Anyclass,exceptclass
Objectthathasnoextendsclause,isassumedtohavetheextends Objectclause.
Thesyntaxofclassextensionclauseispresentedbelow:
classExtendsClause:
'extends' typeReference
;
Acompile-timeerroroccursif:
• typeReference refers directly to, or is an alias of any non-class type, e.g., of interface, enumeration, union,
function,orutilitytype.
• ClasstypenamedbytypeReferenceisnotaccessible(seeAccessible).
• AnextendsclauseappearsinthedeclarationoftheclassObject.
• Theextendsgraphhasacycle.
Classextensionimpliesthataclassinheritsallmembersofthedirectsuperclass.
Note. Privatemembersareinheritedfromsuperclasses,butarenotaccessible(seeAccessible)withinsubclasses:
9.2. ClassExtensionClause 169
ArkTSSpecification,Release1.2.0
class Base {
1
/* All methods are accessible in the class where
2
they were declared */
3
public publicMethod () {
4
this.protectedMethod()
5
this.privateMethod()
6
}
7
protected protectedMethod () {
8
this.publicMethod()
9
this.privateMethod()
10
}
11
private privateMethod () {
12
this.publicMethod();
13
this.protectedMethod()
14
}
15
}
16
class Derived extends Base {
17
foo () {
18
this.publicMethod() // OK
19
this.protectedMethod() // OK
20
this.privateMethod() // compile-time error:
21
// the private method is inaccessible
22
}
23
}
24
Thetransitiveclosureofadirectsubclassrelationshipisthesubclassrelationship. ClassAcanbeasubclassofclassC
if:
• ClassAisthedirectsubclassof C;or
• ClassAisasubclassofsomeclassB,whichisinturnasubclassof C(i.e.,thedefinitionappliesrecursively).
ClassCisasuperclassofclassAif Aisitssubclass.
### 9.3 Class Implementation Clause

Aclasscanimplementoneormoreinterfaces. Interfacestobeimplementedbyaclassarelistedintheimplements
clause. Interfaceslistedinthisclausearedirectsuperinterfacesoftheclass.
Thesyntaxofclassimplementationclauseispresentedbelow:
implementsClause:
'implements' interfaceTypeList
;
interfaceTypeList:
typeReference (',' typeReference)*
;
Acompile-timeerroroccursif typeReferencefailstonameanaccessibleinterfacetype(seeAccessible).
170 Chapter9. Classes
ArkTSSpecification,Release1.2.0
// File1
1
interface I { } // Not exported
2
3
// File2
4
import {I} from "File1"
5
class C implements I {}
6
// Compile-time error I is not accessible
7
Ifsomeinterfaceisrepeatedasadirectsuperinterfaceinasingleimplementsclause(evenifthatinterfaceisnamed
differently),thenallrepetitionsareignored.
FortheclassdeclarationC<F1,..., Fn >(𝑛≥0,𝐶 ̸=𝑂𝑏𝑗𝑒𝑐𝑡):
• DirectsuperinterfacesofclasstypeC<F1 ,..., Fn >arethetypesspecifiedintheimplementsclauseofthe
declarationof C(ifthereisanimplementsclause).
ForthegenericclassdeclarationC<F1,..., Fn >(n>0):
• DirectsuperinterfacesoftheparameterizedclasstypeC<T1,..., Tn >arealltypesI<U1𝜃,..., Uk𝜃>if:
– Ti (1≤𝑖≤𝑛)isatype;
– I<U1,..., Uk >isthedirectsuperinterfaceof C<F1,..., Fn >;and
– 𝜃isthesubstitution[F1:= T1,..., Fn:= Tn ].
InterfacetypeIisasuperinterfaceofclasstypeCif Iisoneofthefollowing:
• Directsuperinterfaceof C;
• Superinterface of J which is in turn a direct superinterface of C (see Superinterfaces and Subinterfaces that
definessuperinterfaceofaninterface);or
• Superinterfaceofthedirectsuperclassof C.
Aclassimplementsallitssuperinterfaces.
Acompile-timeerroroccursifaclassimplementstwointerfacetypesthatrepresentdifferentinstantiationsofthesame
genericinterface(seeGenerics).
Ifaclassisnotdeclaredabstract,then:
• Anyabstractmethodofeachdirectsuperinterfaceisimplemented(seeInheritance)byadeclarationinthatclass.
• Thedeclarationofanexistingmethodisinheritedfromadirectsuperclass,oradirectsuperinterface.
Acompile-timeerroroccursifaclassfieldhasthesamenameasamethodfromoneofsuperinterfacesimplemented
bytheclass,exceptwhenoneisstaticandtheotherisnot.
#### 9.3.1 Implementing Interface Methods

Ifsuperinterfaceshavemorethenonedefaultimplementations(seeDefaultInterfaceMethodDeclarations)forsome
methodm,then:
• Theclassthatimplementstheseinterfaceshasmethodthatoverridesm(seeOverride-CompatibleSignatures);
or
• Thereisasingleinterfacemethodwithdefaultimplementationthatoverridesallothermethods;or
9.3. ClassImplementationClause 171
ArkTSSpecification,Release1.2.0
• All interface methods refer to the same implementation, and this default implementation is the current class
method.
Otherwise,acompile-timeerroroccurs.
interface I1 { foo () {} }
1
interface I2 { foo () {} }
2
class C1 implements I1, I2 {
3
foo () {} // foo() from C1 overrides both foo() from I1 and foo() from I2
4
}
5
6
class C2 implements I1, I2 {
7
// Compile-time error as foo() from I1 and foo() from I2 have different␣
8
implementations
˓→
}
9
10
interface I3 extends I1 {}
11
interface I4 extends I1 {}
12
class C3 implements I3, I4 {
13
// OK, as foo() from I3 and foo() from I4 refer to the same implementation
14
}
15
16
interface I5 extends I1 { foo() {} } // override method from I1
17
class C4 implements I1, I5 {
18
// Compile-time error as foo() from I1 and foo() from I5 have different␣
19
implementations
˓→
}
20
21
class Base {}
22
class Derived extends Base {}
23
24
interface IBase {
25
foo(p: Base) {}
26
}
27
interface IDerived {
28
foo(p: Derived) {}
29
}
30
class C implements IBase, IDerived {} // foo() from IBase overrides foo() from IDerived
31
new C().foo(new Base) // foo() from IBase is called
32
Asinglemethoddeclarationinaclassisallowedtoimplementmethodsofoneormoresuperinterfaces.
#### 9.3.2 Implementing Required Interface Properties

Aclassmustimplementallrequiredpropertiesfromallsuperinterfaces(seeInterfaceProperties)thatcanbedefined
inaformofafieldorasagetter,asetter,orboth. Inanycaseimplementationmaybeprovidedinaformoffieldor
accessors.
The following table summarizes all valid variants of implementation, and a compile-time error occurs for any other
combinations:
172 Chapter9. Classes
ArkTSSpecification,Release1.2.0
FormofInterfaceProperty ImplementationinaClass
readonlyfield readonlyfield,field,getter,orgetterandsetter
getteronly readonlyfield,field,getter,orgetterandsetter
field field,orgetterandsetter
getterandsetter field,orgetterandsetter
setteronly field,setter,orsetterandgetter
Providingimplementationforthepropertyintheformofafieldisnotnecessary:
interface Style {
1
get color(): string
2
set color(s: string)
3
}
4
5
class StyleClassOne implements Style {
6
color: string = ""
7
}
8
9
class StyleClassTwo implements Style {
10
private color_: string = ""
11
12
get color(): string {
13
return this.color_
14
}
15
16
set color(s: string) {
17
this.color_ = s
18
}
19
}
20
Ifapropertyisimplementedasafield, thenanyrequiredaccessorsandaprivatehiddenfieldaredefinedimplicitly.
EntitiesforStyleClassOneareimplicitlydefinedasfollows:
class StyleClassOne implements Style {
1
private $$_color: string = "" // the exact name of the field is implementation␣
2
specific
˓→
get color(): string { return this.$$_color }
3
set color(s: string) { this.$$_color = s }
4
}
5
Ifapropertyisdefinedinaformthatrequiresasetter,thentheimplementationofthepropertyintheformofareadonly
fieldcausesacompile-timeerror:
interface Style {
1
set color(s: string)
2
writable: number
3
}
4
5
class StyleClassTwo implements Style {
6
readonly color: string = "" // compile-time error
7
readonly writable: number = 0 // compile-time error
8
}
9
(continuesonnextpage)
9.3. ClassImplementationClause 173
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
10
function write_into_read_only (s: Style) {
11
s.color = "Black"
12
s.writable = 42
13
}
14
15
write_into_read_only (new StyleClassTwo)
16
Ifapropertyisdefinedinthereadonlyform,thentheimplementationofthepropertycaneitherkeepthereadonly
formorextendittoawritableformasfollows:
interface Style {
1
get color(): string
2
readonly readable: number
3
}
4
5
class StyleClassThree implements Style {
6
get color(): string { return "Black" }
7
set color(s: string) {} // OK!
8
readable: number = 0 // OK!
9
}
10
11
function how_to_write (s: Style) {
12
s.color = "Black" // compile-time error
13
s.readable = 42 // compile-time error
14
if (s instanceof StyleClassThree) {
15
let s1 = s as StyleClassThree
16
s1.color = "Black" // OK!
17
s1.readable = 42 // OK!
18
}
19
}
20
21
how_to_write (new StyleClassThree)
22
#### 9.3.3 Implementing Optional Interface Properties

AclasscanimplementOptionalInterfaceProperties)fromsuperinterfacesoruseimplicitlydefinedaccessorsfroman
interface.
Theuseofaccessorsimplicitlydefinedintheinterfaceisrepresentedintheexamplebelow:
interface I {
1
n?: number
2
}
3
class C implements I {}
4
5
let c = new C()
6
console.log(c.n) // Output: undefined
7
c.n = 1 // runtime error is thrown
8
174 Chapter9. Classes
ArkTSSpecification,Release1.2.0
Theimplementationofanoptionalinterfacepropertyasafieldisrepresentedintheexamplebelow:
interface I {
1
num?: number
2
}
3
class C implements I {
4
num?: number = 42
5
}
6
Fortheexampleabove,theprivatehiddenfieldandtherequiredaccessorsaredefinedimplicitlyfortheclassCoverriding
accessorsfromtheinterface:
class C implements I {
1
private $$_num: number = 42 // the exact name of the field is implementation specific
2
get num(): number | undefined { return this.$$_num }
3
set num(n: number | undefined) { this.$$_num = n }
4
}
5
Ifapropertyisimplementedbyaccessors(seeClassAccessorDeclarations),thenitisacceptabletoimplementonly
oneaccessorforanoptionalfield,andusedefaultimplementationforanotheraccessorasrepresentedinthefollowing
example:
interface I {
1
num?: number
2
}
3
4
class C1 implements I { // OK, both default implementations
5
}
6
7
class C2 implements I { // OK, default implementation used for get
8
set num(n: number | undefined) { this.$$_num = n }
9
}
10
11
class C3 implements I { // OK, both explicit implementations
12
get num(): number | undefined { return this.$$_num }
13
set num(n: number | undefined) { this.$$_num = n }
14
}
15
Acompile-timeerroroccurs,ifanoptionalpropertyinaninterfaceisimplementedasnon-optionalfield:
interface I {
1
num?: number
2
}
3
class C implements I {
4
num: number = 42 // compile-time error, must be optional
5
}
6
9.3. ClassImplementationClause 175
ArkTSSpecification,Release1.2.0
### 9.4 Class Members

Aclasscancontaindeclarationsofthefollowingmembers:
• Fields,
• Methods,
• Accessors,
• Constructors,
• Methodoverloads(seeClassMethodOverloadDeclarations),
• Constructoroverloads(seeConstructorOverloadDeclarations),and
• Singlestaticblockforinitialization(seeStaticInitialization).
Thesyntaxispresentedbelow:
classMembers:
'{'
classMember* staticBlock? classMember*
'}'
;
classMember:
annotationUsage?
accessModifier?
( constructorDeclaration
| overloadConstructorDeclaration
| classFieldDeclaration
| classMethodDeclaration
| overloadMethodDeclaration
| classAccessorDeclaration
)
;
staticBlock: 'static' Block;
Declarationscanbeinheritedorimmediatelydeclaredinaclass. Anydeclarationwithinaclasshasaclassscope. The
classscopeisfullydefinedinScopes.
Memberscanbestaticornon-staticasfollows:
• Staticmembersthatarenotpartofclassinstances,andcanbeaccessedbyusingaqualifiednamenotation(see
Names)anywheretheclassnameisaccessible(seeAccessible);and
• Non-static,orinstancemembersthatbelongtoanyinstanceoftheclass.
Namesofallstaticandnon-staticentitiesinaclassdeclarationscope(seeScopes)mustbeunique,i.e.,fields,methods,
andoverloadswiththesamestaticornon-staticstatuscannothavethesamename.
TheuseofannotationsisdiscussedinUsingAnnotations.
Classmembersareasfollows:
176 Chapter9. Classes
ArkTSSpecification,Release1.2.0
• Membersinheritedfromtheirdirectsuperclass(seeInheritance),exceptclassObjectthatcannothaveadirect
superclass.
• Membersdeclaredinadirectsuperinterface(seeSuperinterfacesandSubinterfaces).
• Membersdeclaredintheclassbody(seeClassMembers).
Classmembersdeclaredprivatearenotaccessible(seeAccessible)toallsubclassesofthecurrentclass.
Classmembersdeclaredprotectedorpublicareinheritedbyallsubclassesoftheclassandaccessible(seeAcces-
sible)forallsubclasses.
Constructorsandstaticblockarenotmembers,andarenotinherited.
Memberscanbeasfollows:
• Classfields(seeFieldDeclarations),
• Methods(seeMethodDeclarations),and
• Accessors(seeClassAccessorDeclarations).
Amethod isdefinedbythefollowing:
1. Typeparameter,i.e.,thedeclarationofanytypeparameterofthemethodmember.
2. Argumenttype,i.e.,thelistoftypesofargumentsapplicabletothemethodmember.
3. Returntype,i.e.,thereturntypeofthemethodmember.
### 9.5 Access Modifiers

Accessmodifiersdefinehowaclassmemberoraconstructorcanbeaccessed. AccessibilityinArkTScanbeofthe
followingkinds:
• Private,
• Protected,
• Public.
The desired accessibility of class members and constructors can be explicitly specified by the corresponding access
modifiers.
Thesyntaxofclassmembersorconstructorsmodifiersispresentedbelow:
accessModifier:
'private'
| 'protected'
| 'public'
;
Ifnoexplicitmodifierisprovided,thenaclassmemberoraconstructorisimplicitlyconsideredpublicbydefault.
9.5. AccessModifiers 177
ArkTSSpecification,Release1.2.0
#### 9.5.1 Private Access Modifier

Themodifierprivateindicatesthataclassmemberoraconstructorisaccessible(seeAccessible)withinitsdeclaring
class,i.e.,aprivatememberorconstructormdeclaredinsomeclassCcanbeaccessedonlywithintheclassbodyof C:
class C {
1
private count: number
2
getCount(): number {
3
return this.count // ok
4
}
5
}
6
7
function increment(c: C) {
8
9
c.count++ // compile-time error - 'count' is private
}
10
#### 9.5.2 Protected Access Modifier

Themodifier protectedindicatesthataclassmemberoraconstructorisaccessible(seeAccessible)onlywithinits
declaringclassandtheclassesderivedfromthatdeclaringclass. AprotectedmemberMdeclaredinsomeclassCcan
beaccessedonlywithintheclassbodyof CorofaclassderivedfromC:
class C {
1
protected count: number
2
getCount(): number {
3
return this.count // ok
4
}
5
}
6
7
class D extends C {
8
increment() {
9
this.count++ // ok, D is derived from C
10
}
11
}
12
13
function increment(c: C) {
14
15
c.count++ // compile-time error - 'count' is not accessible
}
16
#### 9.5.3 Public Access Modifier

The modifier public indicates that a class member or a constructor can be accessed everywhere, provided that the
memberortheconstructorbelongstoatypethatisalsoaccessible(seeAccessible).
178 Chapter9. Classes
ArkTSSpecification,Release1.2.0
### 9.6 Field Declarations

Fielddeclarationsrepresentdatamembersinclassinstancesorstaticdatamembers(seeStaticandInstanceFields).
Classinstancefielddeclarationsareitsownfieldsincontrasttotheinheritedones. Syntactically,afielddeclarationis
similartoavariabledeclaration.
classFieldDeclaration:
fieldModifier*
identifier
( '?'? ':' type initializer?
| '?'? initializer
| '!' ':' type
)
;
fieldModifier:
'static' | 'readonly' | 'override'
;
Afieldwithanidentifiermarkedwith‘?’iscalledoptionalfield(seeOptionalFields). Afieldwithanidentifiermarked
with‘!’iscalledfieldwithlateinitialization(seeFieldswithLateInitialization).
Acompile-timeerroroccursif:
• Somefieldmodifierisusedmorethanonceinafielddeclaration.
• Nameofafielddeclaredinthebodyofaclassdeclarationisalsousedforamethodofthisclasswiththesame
staticornon-staticstatus.
• Nameofafielddeclaredinthebodyofaclassdeclarationisalsousedforanotherfieldinthesamedeclaration
withthesamestaticornon-staticstatus.
Anystaticfieldcanbeaccessedonlywiththequalificationofasuperclassname(seeFieldAccessExpression).
A class can inherit more than one field or property with the same name from its superinterfaces, or from both its
superclass(seeInheritance)andsuperinterfaces(seeInterfaceInheritance. However,anattempttorefertosuchafield
orpropertybyitssimplenamewithintheclassbodycausesacompile-timeerror.
Thesamefieldorpropertydeclarationcanbeinheritedfromaninterfaceinmorethanoneway. Inthatcase,thefield
orpropertyisconsideredtobeinheritedonlyonce.
#### 9.6.1 Static and Instance Fields

Therearetwocategoriesofclassfieldsasfollows:
• Staticfields
Staticfieldsaredeclaredwiththemodifier static. Astaticfieldisnotpartofaclassinstance. Thereisone
copyofastaticfieldirrespectiveofhowmanyinstancesoftheclass(evenifzero)areeventuallycreated.
Staticfieldsarealwaysaccessedbyusingaqualifiednamenotationwherevertheclassnameisaccessible(see
Accessible).
• Instance,ornon-staticfields
9.6. FieldDeclarations 179
ArkTSSpecification,Release1.2.0
Instancefieldsbelongtoeachinstanceoftheclass. Aninstancefieldiscreatedfor,andassociatedwithanewly-
createdinstanceofaclass,orofitssuperclass. Aninstancefieldisaccessible(seeAccessible)viatheinstance
name.
#### 9.6.2 Readonly (Constant) Fields

Afieldwiththemodifierreadonlyisareadonlyfield. Changingthevalueofareadonlyfieldafterinitializationisnot
allowed. Bothstaticandnon-staticfieldscanbedeclaredreadonlyfields.
#### 9.6.3 Optional Fields

Optionalfieldf?: T = expreffectivelymeansthatthetypeoff(cid:96)(cid:96)is (cid:96)(cid:96)T | undefined. Ifaninitializerisabsent
inafielddeclaration,thenthedefaultvalueundefined(seeDefaultValuesforTypes)isusedastheinitialvalueof
thefield.
Forexample,thefollowingtwofieldsareactuallydefinedthesameway:
class C {
1
f?: string
2
g: string | undefined = undefined
3
}
4
#### 9.6.4 Field Initialization

AllfieldsexceptFieldswithLateInitializationareinitializedbyusingthedefaultvalue(seeDefaultValuesforTypes)
orafieldinitializer(seebelow). Otherwise,thefieldcanbeinitializedinoneofthefollowing:
• Initializerblockofastaticfield(seeStaticInitialization),or
• Classconstructorofanon-staticfield(seeConstructorDeclaration).
Field initializer is an expression that is evaluated at compile time or runtime. The result of successful evaluation is
assignedintothefield. Thesemanticsoffieldinitializersisthereforesimilartothatofassignments(seeAssignment).
Eachinitializerexpressionevaluationandthesubsequentassignmentareonlyperformedonce.
Readonlyfieldsinitializationneverusesdefaultvalues(seeDefaultValuesforTypes).
The initializer of a non-static field declaration is evaluated at runtime. The assignment is performed each time an
instanceoftheclassiscreated.
Theinstancefieldinitializerexpressioncannotusethefollowingdirectlyinanyform:
• super;or
• this.
180 Chapter9. Classes
ArkTSSpecification,Release1.2.0
Iftheinitializerexpressioncontainsoneoftheabovepatterns,thenacompile-timeerroroccurs.
If allowed in the code, the above restrictions can break the consistency of class instances as shown in the following
examples:
class C {
1
a = this // Compile-time error
2
3
4
f1 = this.foo() // Compile-time error as 'this' method is invoked
5
f2 = "a string field"
6
7
foo (): string {
8
// Type safety requires fields to be initialized before access
9
console.log (this.f1, this.f2)
10
return this.f2
11
}
12
13
}
14
15
class B {}
16
function foo (f: () => B) { return f() }
17
class A {
18
field1 = foo(() => this.field2) // Compile-time error as this is used in the␣
19
initializer code
˓→
field2 = new B
20
}
21
#### 9.6.5 Fields with Late Initialization

Fieldwithlateinitializationmustbeaninstancefield. Ifitisdefinedasstatic,thenacompile-timeerroroccurs.
Fieldwithlateinitializationcannotbeofanullishtype(seeNullishTypes). Otherwise,acompile-timeerroroccurs.
Asallotherfields,afieldwithlateinitializationmustbeinitializedbeforeitisusedforthefirsttime. However,thisfield
canbeinitializedlater andnotwithinaclassdeclaration. Initializationofthisfieldcanbeperformedinaconstructor
(seeConstructorDeclaration),althoughitisnotmandatory.
Fieldwithlateinitializationcannothavefieldinitializersorbeanoptionalfield (seeOptionalFields). Fieldwithlate
initializationmustbeinitializedexplicitly,eventhoughitstypehasadefaultvalue.
Thefactofinitializationoffieldwithlateinitializationischeckedwhenthefieldvalueisread. Thecheckisnormally
performedatruntime. Ifthecompileridentifiesanerrorsituation,thentheerrorisreportedatcompiletime:
class C {
1
f!: string
2
}
3
4
let x = new C()
5
x.f = "aa"
6
console.log(x.f) // ok
7
8
(continuesonnextpage)
9.6. FieldDeclarations 181
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
let y = new C()
9
console.log(y.f) // runtime or compile-time error
10
Note. Accesstoafieldwithlateinitializationinmostcasesislessperformantthenaccesstootherfields.
TypeScript uses the term definite assignment assertion for the notion similar to late initialization. However, ArkTS
usesstricterrules.
#### 9.6.6 Overriding Fields

Whenextendingaclassorimplementinginterfaces,afielddeclaredinasuperclassorasuperinterfacecanbeoverridden
byafieldwiththesamename,andthesamestaticornon-staticmodifierstatus. Usingthekeywordoverrideis
notrequired. Thenewdeclarationactsasredeclaration.
Acompile-timeerroroccursif:
• Fieldmarkedwiththemodifieroverridedoesnotoverrideafieldfromasuperclass.
• Fielddeclarationcontainsthemodifierstaticalongwiththemodifieroverride.
• Typesoftheoverridingfieldandoftheoverriddenfieldaredifferent.
class C {
1
field: number = 1
2
}
3
class D extends C {
4
field: string = "aa" // compile-time error: type is not the same
5
override no_field = 1224 // compile-time error: no overridden field in the base␣
6
class
˓→
static override field: string = "aa" // compile-time error: static cannot override
7
}
8
Initializersofoverriddenfieldsarepreservedforexecution,andtheinitializationisnormallyperformedinthecontext
ofsuperclassconstructors.
class C {
1
field: number = this.init()
2
private init() {
3
console.log ("Field initialization in C")
4
return 123
5
}
6
}
7
class D extends C {
8
override field: number = 123 // field can be explicitly marked as overridden
9
}
10
11
class Derived extends D {
12
field = this.init_in_derived()
13
private init_in_derived() {
14
console.log ("Field initialization in Derived")
15
return 42
16
(continuesonnextpage)
182 Chapter9. Classes
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
17
}
18
new Derived()
19
/* Output:
20
Field initialization in C
21
Field initialization in Derived
22
*/
23
Acompile-timeerroroccursifafieldisnotdeclaredasreadonlyinasuperclass,whileanoverridingfieldismarked
asreadonly:
class C {
1
field = 1
2
}
3
class D extends C {
4
readonly field = 2 // compile-time error, wrong overriding
5
}
6
Acompile-timeerroroccursifafieldoverridesgetterorsetterinasuperclass:
class C {
1
get num(): number { return 42 }
2
set num(x: number) {}
3
}
4
class D extends C {
5
num: number = 2 // compile-time error, wrong overriding
6
}
7
The same compile-time error occurs in more complex case, where a field simultaneously overrides a field from a
superclassandimplementsapropertyfromasuperinterface:
class C {
1
num: number = 1
2
}
3
interface I {
4
num: number
5
}
6
class D extends C implements I {
7
num: number = 2 // compile-time error, conflict in overriding
8
}
9
TheoverridingconflictoccursasnuminD,andmustbeboth:
• FieldtooverrideafieldinheritedfromthesuperclassC;and
• Twoaccessors(seeClassAccessorDeclarations)toimplementapropertyfromthesuperinterface‘I’(seeIm-
plementingRequiredInterfaceProperties).
Overridingafieldbyanaccessoralsocausesacompile-timeerrorasfollows:
class C {
1
num: number = 1
2
}
3
class D extends C {
4
(continuesonnextpage)
9.6. FieldDeclarations 183
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
get num(): number { return 42 } // compile-time error, wrong overriding
5
set num(x: number) {} // compile-time error, wrong overriding
6
}
7
### 9.7 Method Declarations

Methodsdeclareexecutablecodethatcanbecalled.
Thesyntaxofclassmethoddeclarationsispresentedbelow:
classMethodDeclaration:
methodModifier* identifier typeParameters? signature block?
;
methodModifier:
'abstract'
| 'static'
| 'final'
| 'override'
| 'native'
| 'async'
;
Theidentifierinaclassmethoddeclarationdefinesthemethodnamethatcanbeusedtorefertoamethod(seeMethod
CallExpression).
MethodswiththefinalmodifierisanexperimentalfeaturediscussedindetailinFinalMethods.
Acompile-timeerroroccursif:
• Methodmodifierappearsmorethanonceinamethoddeclaration;
• Bodyofaclassdeclarationdeclaresamethodbutthenameofthatmethodisalreadyusedforafieldinthesame
declaration.
Anon-staticmethoddeclaredinaclasscandothefollowing:
• Implementamethodinheritedfromasuperinterfaceorsuperinterfaces(seeImplementingInterfaceMethods);
• Overrideamethodinheritedfromasuperclass(seeOverridinginClasses);
• Actasmethoddeclarationofanewmethod.
Astaticmethoddeclaredinaclasscandothefollowing:
• Shadowastaticmethodinheritedfromasuperclass(seeStaticMethods);
• Actasmethoddeclarationofanewstaticmethod.
184 Chapter9. Classes
ArkTSSpecification,Release1.2.0
#### 9.7.1 Static Methods

Amethoddeclaredinaclasswiththemodifierstaticisastaticmethod.
Acompile-timeerroroccursif:
• The method declaration contains another modifier (abstract, final, or override) along with the modifier
static.
• Theheaderorbodyofaclassmethodincludesthenameofatypeparameterofthesurroundingdeclaration.
Staticmethodsarealwayscalledwithoutreferencetoaparticularobject. Asaresult,acompile-timeerroroccursifthe
keywordsthisorsuperareusedinsideastaticmethod.
Staticmethodscanbeinheritedfromasuperclassorshadowedbynameregardlessofthetheirsignature:
class Base {
1
static foo() { console.log ("static foo() from Base") }
2
static bar() { console.log ("static foo() from Base") }
3
}
4
5
class Derived extends Base {
6
static foo(p: string) { console.log ("static foo() from Derived") }
7
}
8
9
Base.foo() // Output: static foo() from Base
10
Base.bar() // Output: static foo() from Base
11
Derived.bar() // Output: static foo() from Base, bar() is inherited
12
Derived.foo("a string") // Output: static foo() from Derived, foo() is shadowed
13
Derived.foo() // compile-time error as foo() in Derived has shadowed Base.
14
foo()
˓→
Note: classstaticmethodsmayaccessprotectedorprivatemembersofthesameclasstypeorderivedonerepresented
asparametersorlocalvariables:
class C {
1
protected count1: number
2
private count2: number
3
static getCount(c: C): number {
4
const local_c = new C
5
return c.count1 + c.count2 + local_c.count1 + local_c.count2 // OK
6
}
7
static handleDerived (b: B) {
8
b.count1 + b.count2 // OK
9
}
10
}
11
class B extends C {
12
static dealWithProtected (b: B) {
13
b.count1 // OK
14
b.count2 // compile-time error
15
}
16
}
17
18
C.getCount (new C) // will return the sum of counts
19
C.handleDerived (new B) // will work with protected and private fields
20
9.7. MethodDeclarations 185
ArkTSSpecification,Release1.2.0
#### 9.7.2 Instance Methods

Amethodthatisnotdeclaredstaticiscallednon-staticmethod,orinstancemethod.
Aninstancemethodisalwayscalledwithrespecttoanobjectthatbecomesthecurrentobjectwhichthekeywordthis
referstoduringtheexecutionofthemethodbody.
#### 9.7.3 Abstract Methods

Anabstractmethoddeclarationintroducesthemethodasamemberalongwithitssignaturebutwithoutimplementa-
tion. Anabstractmethodisdeclaredwiththemodifierabstractinthedeclaration.
Non-abstractmethodscanbereferredtoasconcretemethods.
Acompile-timeerroroccursif:
• Anabstractmethodisdeclaredprivate.
• Themethoddeclarationcontainsanothermodifier(static,final,native,orasync)alongwiththemodifier
abstract.
• ThedeclarationofanabstractmethodmdoesnotappeardirectlywithinabstractclassA.
• Anynon-abstractsubclassof A(seeAbstractClasses)doesnotprovideimplementationform.
An abstract method declaration provided by an abstract subclass can override another abstract method. An abstract
methodcanalsooverridenon-abstractmethodsinheritedfrombaseclassesorbaseinterfacesasfollows:
class C {
1
foo() {}
2
}
3
interface I {
4
foo() {} // default implementation
5
}
6
abstract class X extends C implements I {
7
abstract foo(): void /* Here abstract foo() overrides both foo()
8
coming from class C and interface I */
9
}
10
#### 9.7.4 Async Methods

AsyncmethodsarediscussedinAsyncMethods.
186 Chapter9. Classes
ArkTSSpecification,Release1.2.0
#### 9.7.5 Overriding Methods

Theoverridemodifierindicatesthataninstancemethodinasuperclassisoverriddenbythecorrespondinginstance
methodfromasubclass(seeOverriding).
Theusageofthemodifieroverrideisoptionalbutstronglyrecommendedasitmakestheoverridingexplicit.
Acompile-timeerroroccursif:
• Methodmarkedwiththemodifieroverrideoverridesnomethodfromasuperclass.
• Methoddeclarationcontainsmodifierstaticalongwiththemodifieroverride.
If the signature of an overridden method contains parameters with default values (see Optional Parameters), then
the overriding method must always use the same default parameter values for the overridden method. Otherwise, a
compile-timeerroroccurs.
MoredetailsonoverridingareprovidedinOverridinginClassesandOverridingandOverloadinginInterfaces.
#### 9.7.6 Native Methods

NativemethodsarediscussedinNativeMethods.
#### 9.7.7 Method Body

Methodbodyisablockofcodethatimplementsamethod. Asemicolonoranemptybody(i.e.,nobodyatall)indicate
theabsenceofimplementation.
Anabstractornativemethodmusthaveanemptybody.
Inparticular,acompile-timeerroroccursif:
• Thebodyofanabstractornativemethoddeclarationisablock.
• Themethoddeclarationisneitherabstractnornative,butitsbodyiseitheremptyorasemicolon.
TherulesthatapplytoreturnstatementsinamethodbodyarediscussedinreturnStatements.
A compile-time error occurs if a method is declared to have a return type, but its body can complete normally (see
NormalandAbruptStatementExecution).
#### 9.7.8 Methods Returning this

Areturntypeofaninstancemethodcanbethis. Itmeansthatthereturntypeistheclasstypetowhichthemethod
belongs. Itistheonlyplacewherethekeywordthiscanbeusedastypeannotation(seeSignaturesandReturnType).
Theonlyresultthatisallowedtobereturnedfromsuchamethodisthis:
9.7. MethodDeclarations 187
ArkTSSpecification,Release1.2.0
class C {
1
foo(): this {
2
return this
3
}
4
}
5
Thereturntypeofanoverriddenmethodinasubclassmustalsobethis:
class C {
1
foo(): this {
2
return this
3
}
4
}
5
6
class D extends C {
7
foo(): this {
8
return this
9
}
10
}
11
12
13
let x = new C().foo() // type of 'x' is 'C'
14
let y = new D().foo() // type of 'y' is 'D'
Otherwise,acompile-timeerroroccurs.
### 9.8 Class Accessor Declarations

Classaccessorsareoftenusedinsteadoffieldstoaddadditionalcontrolforoperationsofgettingorsettingafieldvalue.
Anaccessorcanbeeitheragetterorasetter.
Thesyntaxofclassaccessordeclarationsispresentedbelow:
classAccessorDeclaration:
classAccessorModifier*
( 'get' identifier '(' ')' returnType? block?
| 'set' identifier '(' parameter ')' block?
)
;
classAccessorModifier:
'abstract'
| 'static'
| 'final'
| 'override'
| 'native'
;
Accessormodifiersareasubsetofmethodmodifiers. Theallowedaccessormodifiershaveexactlythesamemeaningas
thecorrespondingmethodmodifiers(seeAbstractMethodsforthemodifierabstract,StaticMethodsforthemodifier
188 Chapter9. Classes
ArkTSSpecification,Release1.2.0
static,FinalMethodsforthemodifierfinal,OverridingMethodsforthemodifieroverride,andNativeMethods
forthemodifiernative).
class Person {
1
private _age: number = 0
2
get age(): number { return this._age }
3
set age(a: number) {
4
if (a < 0) { throw new Error("wrong age") }
5
this._age = a
6
}
7
}
8
Aget-accessor(getter)musthaveanexplicitreturntypeandnoparameters,ornoreturntypeatallonconditionitcan
beinferredfromthegetterbody. Aset-accessor (setter)musthaveasingleparameterandnoreturntype. Theuseof
gettersandsetterslooksthesameastheuseoffields. Acompile-timeerroroccursif:
• Gettersorsettersareusedasmethods;
• Getterreturntypecannotbeinferredfromthegetterbody;
• Set-accessor(setter)hasasingleparameterthatisoptional(seeOptionalParameters):
class Person {
1
private _age: number = 0
2
get age(): number { return this._age }
3
set age(a: number) {
4
if (a < 0) { throw new Error("wrong age") }
5
this._age = a
6
}
7
}
8
9
let p = new Person()
10
p.age = 25 // setter is called
11
if (p.age > 30) { // getter is called
12
// do something
13
}
14
p.age(17) // Compile-time error: setter is used as a method
15
let x = p.age() // Compile-time error: getter is used as a method
16
17
class X {
18
set x (p?: Object) {} // Compile-time error: setter has optional parameter
19
}
20
Ifagetterhasnoreturntypespecified,thenthetypeisinferredasinReturnTypeInference.
class Person {
1
private _age: number = 0
2
get age() { return this._age } // return type is inferred as number
3
}
4
Aclasscandefineagetter,asetter,orbothwiththesamename. Ifbothagetterandasetterwithaparticularnameare
defined,thenbothmusthavethesameaccessormodifiers. Otherwise,acompile-timeerroroccurs.
Accessorscanbeimplementedbyusingaprivatefieldorfieldstostorethedataasintheexampleabove.
9.8. ClassAccessorDeclarations 189
ArkTSSpecification,Release1.2.0
class Person {
1
name: string = ""
2
surname: string = ""
3
get fullName(): string {
4
return this.surname + " " + this.name
5
}
6
}
7
console.log (new Person().fullName)
8
Anameofanaccessorcannotbethesameasthatofanon-staticfield,orofamethodofclassorinterface. Otherwise,
acompile-timeerroroccurs:
class Person {
1
name: string = ""
2
get name(): string { // Compile-time error: getter name clashes with the field name
3
return this.name
4
}
5
set name(a_name: string) { // Compile-time error: setter name clashes with the field␣
6
name
˓→
this.name = a_name
7
}
8
}
9
Intheprocessofinheritingandoverriding(seeOverriding),accessorsbehaveasmethods. Thegetterparametertypefol-
lowsthecovariancepattern,andthesetterparametertypefollowsthecontravariancepattern(seeOverride-Compatible
Signatures):
class Base {
1
get field(): Base { return new Base }
2
set field(a_field: Derived) {}
3
}
4
class Derived extends Base {
5
override get field(): Derived { return new Derived }
6
override set field(a_field: Base) {}
7
}
8
function foo (base: Base) {
9
base.field = new Derived // setter is called
10
let b: Base = base.field // getter is called
11
}
12
foo (new Derived)
13
### 9.9 Constructor Declaration

Constructorsareusedtoinitializeobjectsthatareinstancesofaclass. Aconstructordeclarationstartswiththekeyword
constructor,andhasoptionalname. Inanyothersyntacticalaspect,aconstructordeclarationissimilartoamethod
declarationwithnoreturntype:
190 Chapter9. Classes
ArkTSSpecification,Release1.2.0
constructorDeclaration:
'native'? 'constructor' identifier? parameters constructorBody?
;
AnoptionalidentifierinconstructordeclarationisanexperimentalfeaturediscussedinConstructorNames. Construc-
torsarecalledbythefollowing:
• Classinstancecreationexpressions(seeNewExpressions);and
• Explicitconstructorcallsfromotherconstructors(seeConstructorBody).
Access to constructors is governed by access modifiers (see Access Modifiers and Scopes). Declaring a constructor
inaccessiblepreventsclassinstantiationfromusingthisconstructor. Iftheonlyconstructorisdeclared inaccessible,
thennoclassinstancecanbecreated.
Anativeconstructor(anexperimentalfeaturedescribedinNativeConstructors)musthavenoconstructorBody. Oth-
erwise,acompile-timeerroroccurs.
Anon-nativeconstructormusthaveconstructorBody. Otherwise,acompile-timeerroroccurs.
Acompile-timeerroroccursifmorethenonenon-nativeanonymousconstructorsaredefinedinaclass:
class C {
1
constructor (s: string) {}
2
constructor () {} // compile-time error: multiple anonymous constructors
3
}
4
#### 9.9.1 Formal Parameters

Thesyntaxandsemanticsofaconstructor’sformalparametersareidenticaltothoseofamethod.
#### 9.9.2 Constructor Body

Constructorbodyisablockofcodethatimplementsaconstructor.
Thesyntaxofconstructorbodyispresentedbelow:
constructorBody:
'{' statement* '}'
;
Theconstructorbodymustprovidecorrectinitializationofnewclassinstances. Constructorshavetwovariations:
• Primaryconstructorthatinitializesinstanceownfieldsdirectly;
• Secondaryconstructorthatusesanothersame-classconstructortoinitializeitsinstancefields.
Thehigh-levelsequenceofaprimaryconstructorbodyincludesthefollowing:
1. Mandatorycalltoasuperconstructor(seeExplicitConstructorCall)ifaclasshasanextensionclause(seeClass
ExtensionClause)onallexecutionpathsoftheconstructorbody.
9.9. ConstructorDeclaration 191
ArkTSSpecification,Release1.2.0
2. Mandatoryexecutionoffieldinitializers(ifany)intheordertheyappearinaclassbodyimplicitlyaddedbythe
compiler.
3. Optionalarbitrarycodethatavoidsusageofnon-initializedfields.
4. Optionalcodethatensuresallobjectfieldstobeinitialized.
5. Optionalarbitrarycode.
Asstep4abovecannotbeguarantedatcompiletimeinallpossiblecases,thefollowingstrategyistobetaken:
• Ifthecompilercandetectthatanon-initializedfieldisaccessedduringcompilation,thenacompile-timeerror
occurs;
• Otherwise, it is a responsibility of the runtime system to detect such cases and handle them with a runtime
exception.
class Base {
1
x: Object
2
constructor() {
3
this.x = new Object // Base object is fully initialized
4
crash_this (this)
5
}
6
}
7
class Derived {
8
y: Object
9
constructor () {
10
super() // mandatory call to base class constructor
11
this.y = new Object
12
}
13
}
14
function crash_this (b: Base) {
15
if (b instanceof Derived) { // If b is of type Derived, then
16
console.log ((b as Derived).y) // Access y field of Derived object
17
// Depending on the compilation context, either the compiler reports
18
// a compile-time error, or the runtime system is to detect the case
19
}
20
}
21
Theexamplebelowrepresentsprimaryconstructors:
class Point {
1
x: number
2
y: number
3
constructor(x: number, y: number) {
4
this.x = x
5
this.y = y
6
}
7
}
8
9
class ColoredPoint extends Point {
10
static readonly WHITE = 0
11
static readonly BLACK = 1
12
color: number
13
constructor(x: number, y: number, color: number) {
14
super(x, y) // calls base class constructor
15
this.color = color
16
(continuesonnextpage)
192 Chapter9. Classes
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
17
}
18
Thehigh-levelsequenceofasecondaryconstructorbodyincludesthefollowing:
1. Calltoanothersame-classconstructorthatusesthekeywordthis(seeExplicitConstructorCall)onallexecution
pathsoftheconstructorbody.
2. Optionalarbitrarycode.
Theexamplebelowrepresentsprimaryandsecondaryconstructors:
class Point {
1
x: number
2
y: number
3
constructor(x: number, y: number) {
4
this.x = x
5
this.y = y
6
}
7
}
8
9
class ColoredPoint extends Point {
10
static readonly WHITE = 0
11
static readonly BLACK = 1
12
color: number
13
14
// primary constructor:
15
constructor(x: number, y: number, color: number) {
16
17
super(x, y) // calls base class constructor as class has 'extends'
this.color = color
18
}
19
// secondary constructor:
20
constructor zero(color: number) {
21
this(0, 0, color)
22
}
23
}
24
Acompile-timeerroroccursifaconstructorcallsitself,directlyorindirectlythroughaseriesofoneormoreexplicit
constructorcallsusingthis.
Aconstructorbodylookslikeamethodbody(seeMethodBody),exceptforthesemanticsasdescribedabove. Explicit
returnofavalue(seereturnStatements)isprohibited. Ontheopposite,aconstructorbodycanuseareturnstatement
withoutanexpression.
Aconstructorbodycanhavenomorethanonecalltothecurrentclassordirectsuperclassconstructor. Otherwise,a
compile-timeerroroccurs.
9.9. ConstructorDeclaration 193
ArkTSSpecification,Release1.2.0
#### 9.9.3 Explicit Constructor Call

Therearetwokindsofexplicitconstructorcalls:
• Superclassconstructorcalls(usedtocallaconstructorfromthedirectsuperclass)thatbeginwiththekeyword
super.
• Otherconstructorcallsthatbeginwiththekeywordthis(usedtocallanothersame-classconstructor).
Tocallanamedconstructor(ConstructorNames),thenameoftheconstructormustbeprovidedwhilecallingasuper-
classoranothersame-classconstructor.
Acompile-timeerroroccursifargumentsofanexplicitconstructorcallrefertooneofthefollowing:
• Anynon-staticfieldorinstancemethod;or
• thisorsuper.
// Class declarations without constructors
1
class Base {
2
constructor () {}
3
constructor base() {}
4
}
5
class Derived1 extends Base {
6
constructor () {
7
super() // Call Base class constructor
8
}
9
}
10
class Derived2 extends Base {
11
constructor () {
12
super.base() // Call Base class named constructor
13
}
14
}
15
class Derived3 extends Base {
16
constructor () {
17
this.derived() // Call same class named constructor
18
}
19
constructor derived() {}
20
}
21
#### 9.9.4 Default Constructor

If a class contains no constructor declaration, then a default constructor is implicitly declared. This guarantees that
everyclasseffectivelyhasatleastoneconstructor. Theformofadefaultconstructorisasfollows:
• Defaultconstructorhasmodifierpublic(seeAccessModifiers).
• Thedefaultconstructorbodycontains:
– CalltoasuperclassconstructorwithnoargumentsexcepttheprimordialclassObject. Thedefaultcon-
structorbodyfortheprimordialclassObjectisempty.
– Mandatoryexecutionoffieldinitializers(ifany)intheordertheyappearinaclassbody.
Acompile-timeerroroccursifadefaultconstructorisimplicit,butthesuperclasshasnoaccessibleconstructorwithout
parameters(seeAccessible).
194 Chapter9. Classes
ArkTSSpecification,Release1.2.0
// Class declarations without constructors
1
class Obj_no_ctor {}
2
class Base_no_ctor {}
3
class Derived_no_ctor extends Base_no_ctor {}
4
5
// Class declarations with default constructors declared implicitly
6
class Obj {
7
constructor () {} // Empty body - as there is no superclass
8
}
9
// Default constructors added
10
class Base { constructor () { super () } }
11
class Derived extends Base { constructor () { super () } }
12
13
// Example of an error case
14
class A {
15
private constructor () {}
16
}
17
class B0 extends A {} // OK. No constructor in B
18
// During compilation of B
19
class B1 extends A {
20
constructor () { // Default constructor added
21
// that leads to compile-time error
22
// as default constructor calls super()
23
// which is private and inaccessible
24
super ()
25
}
26
}
27
### 9.10 Inheritance

Class C inherits all accessible members from its direct superclass and direct superinterfaces (see Accessible), and
optionallyoverridesorshadowssomeoftheinheritedmembers.
IfCisnotabstract,thenitmustimplementallinheritedabstractmethods. Themethodofeachinheritedabstractmethod
mustbedefinedwithoverride-compatiblesignatures(seeOverride-CompatibleSignatures).
SemanticchecksforinheritedmethodandaccessorsaredescribedinOverridinginClasses.
Constructorsfromthedirectsuperclassof Carenotsubjectofoverridingbecausesuchconstructorsarenotaccessible
(seeAccessible)inCdirectly,andcanonlybecalledfromaconstructorof C(seeConstructorBody).
9.10. Inheritance 195
ArkTSSpecification,Release1.2.0
196 Chapter9. Classes
CHAPTER
TEN
INTERFACES
Aninterfacedeclarationdeclaresaninterfacetype,i.e.,areferencetypethat:
• Includespropertiesandmethodsasitsmembers;
• Hasnoinstancevariables(fields);
• Usuallydeclaresoneormoremethods;
• Allowsotherwiseunrelatedclassestoprovideimplementationsforthemethods,andsoimplementtheinterface.
Creatinganinstanceofinterfacetypeisnotpossible.
Aninterfacecanbedeclareddirectextensionofoneormoreotherinterfaces. Ifso,theinterfaceinheritsallmembers
fromtheinterfacesitextends. Inheritedmemberscanbeoptionallyoverriddenorhidden.
Aclasscanbedeclaredtodirectlyimplementoneormoreinterfaces. Anyinstanceofaclassimplementsallmethods
specified by its interface(s). A class implements all interfaces that its direct superclasses and direct superinterfaces
implement. Interfaceinheritanceallowsobjectstosupportcommonbehaviorswithoutsharingasuperclass.
Thevalueofavariabledeclaredinterfacetypecanbeareferencetoanyinstanceofaclassthatimplementsthespec-
ified interface. However, it is not enough for a class to implement all methods of an interface. A class or one of its
superclassesmustbeactuallydeclaredtoimplementaninterface. Otherwise,theclassisnotconsideredtoimplement
theinterface.
TherulesofsubtypingarediscussedindetailinSubtypingforNon-GenericClassesandInterfacesandSubtypingfor
GenericClassesandInterfaces.
### 10.1 Interface Declarations

Interfacedeclarationspecifiesanewnamedreferencetype.
Thesyntaxofinterfacedeclarationsispresentedbelow:
interfaceDeclaration:
'interface' identifier typeParameters?
interfaceExtendsClause? '{' interfaceMember* '}'
;
interfaceExtendsClause:
'extends' interfaceTypeList
;
(continuesonnextpage)
197
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
interfaceTypeList:
typeReference (',' typeReference)*
;
Theidentifierinaninterfacedeclarationspecifiestheinterfacename.
AninterfacedeclarationwithtypeParametersintroducesanewgenericinterface(seeGenerics).
ThescopeofaninterfacedeclarationisdefinedinScopes.
### 10.2 Superinterfaces and Subinterfaces

Aninterfacedeclaredwithanextendsclauseextendsallothernamedinterfaces,andthusinheritsalltheirmembers.
Suchothernamedinterfacesaredirectsuperinterfaces ofadeclaredinterface. Aclassthatimplements thedeclared
interfacealsoimplementsallinterfacesthattheinterfaceextends.
Acompile-timeerroroccursif:
• typeReference` intheextendsclauserefersdirectlyto,orisanaliasofnon-interfacetype.
• InterfacetypenamedbytypeReferenceisnotAccessible.
• Typearguments(seeTypeArguments)of typeReferencedenoteaparameterizedtypethatisnotwell-formed
(seeGenericInstantiations).
• Theextendsgraphhasacycle.
Ifaninterfacedeclaration(possiblygeneric)I<F1 ,..., Fn >(𝑛 ≥ 0)containsan extendsclause,thenthedirect
superinterfacesoftheinterfacetypeI<F1,..., Fn >arethetypesgivenintheextendsclauseofthedeclarationof
I.
AlldirectsuperinterfacesoftheparameterizedinterfacetypeI<T1,..., Tn >aretypesJ<U1𝜃,..., Uk𝜃>,if:
• Ti (1≤𝑖≤𝑛)isthetypeofagenericinterfacedeclarationI<F1,..., Fn >(𝑛>0);
• J<U1,..., Uk >isadirectsuperinterfaceof I<F1,..., Fn >;and
• 𝜃isasubstitution[F1:= T1,..., Fn:= Tn ].
Thetransitiveclosureofthedirectsuperinterfacerelationshipresultsinthesuperinterfacerelationship.
InterfaceI isasubinterfaceofK whereverK isasuperinterfaceofI.InterfaceK isasuperinterfaceofI if:
• I isadirectsubinterfaceofK;or
• K isasuperinterfaceofsomeinterfaceJ ofwhichI is,inturn,asubinterface.
There is no single interface to which all interfaces are extensions (unlike class Object to which every class is an
extension).
Acompile-timeerroroccursifaninterfacedependsonitself.
Ifsuperinterfaceshavedefaultimplementations(seeDefaultInterfaceMethodDeclarations)forsomemethodm,then
thefollowingoccurs:
• Methodmwithanoverride-compatiblesignature(seeOverride-CompatibleSignatures)declaredwithinthecur-
rentinterfaceoverridesallothermmethodsinheritedfromsuperinterfaces;or
198 Chapter10. Interfaces
ArkTSSpecification,Release1.2.0
• Allmethodsinheritedfromsuperinterfacesrefertothesameimplementation,andthisdefaultimplementationis
thecurrentinterfacemethod;or
• Onemethodminsomesuperinterfaceoverridesallothermethodsfromothersuperinterfaces.
Otherwise,acompile-timeerroroccurs.
interface I1 { foo () {} }
1
interface I2 { foo () {} }
2
interface II1 extends I1, I2 {
3
foo () {} // foo() from II1 overrides both foo() from I1 and foo() from I2
4
}
5
interface II2 extends I1, I2 {
6
// Compile-time error as foo() from I1 and foo() from I2 have different␣
7
implementations
˓→
}
8
interface I3 extends I1 {}
9
interface I4 extends I1 {}
10
interface II3 extends I3, I4 {
11
// OK, as foo() from I3 and foo() from I4 refer to the same implementation
12
}
13
14
class Base {}
15
class Derived extends Base {}
16
17
interface II1 {
18
foo (p: Base) {}
19
}
20
interface II2 {
21
foo (p: Derived) {}
22
}
23
interface II3 extends II1, II2 {}
24
// foo() from II1 overrides foo() from II2
25
### 10.3 Interface Members

Aninterfacedeclarationcancontaininterfacemembers,i.e.,itsproperties(seeInterfaceProperties)andmethods(see
InterfaceMethodDeclarations).
Thesyntaxofinterfacememberispresentedbelow:
interfaceMember
: annotationUsage?
( interfaceProperty
| interfaceMethodDeclaration
| overloadInterfaceMethodDeclaration
)
;
ThescopeofdeclarationofamembermthattheinterfacetypeIdeclaresorinheritsisspecifiedinScopes.
10.3. InterfaceMembers 199
ArkTSSpecification,Release1.2.0
TheusageofannotationsisdiscussedinUsingAnnotations.
Interfacemembersinclude:
• Membersdeclaredexplicitlyintheinterfacedeclaration;
• Membersinheritedfromadirectsuperinterface(seeSuperinterfacesandSubinterfaces).
A compile-time error occurs if the method explicitly declared by the interface has the same name as the Object’s
publicmethod.
interface I {
1
toString (p: number): void // Compile-time error
2
toString(): string { return "some string" } // Compile-time error
3
}
4
Aninterfaceinheritsallmembersoftheinterfacesitextends(seeInterfaceInheritance).
Anameinadeclarationscopemustbeunique,i.e.,thenamesofpropertiesandmethodsofaninterfacetypemustnot
bethesame(seeInterfaceDeclarations).
### 10.4 Interface Properties

Interfacepropertycanbedefinedintheformofafieldoranaccessor(agetterorasetter).
Thesyntaxofinterfacepropertyispresentedbelow:
interfaceProperty:
'readonly'? identifier '?'? ':' type
| 'get' identifier '(' ')' returnType
| 'set' identifier '(' parameter ')'
;
Aninterfacepropertyisarequiredproperty(seeRequiredInterfaceProperties)ifitisoneofthefollowing:
• Explicitaccessor,i.e.,agetterorasetter;or
• Formofafieldthathasno‘?’.
Otherwise,itisanoptionalproperty(seeOptionalInterfaceProperties).
If‘?’isusedafterthenameoftheproperty,thenthepropertytypeissemanticallyequivalenttotype | undefined.
interface I {
1
property?: Type
2
}
3
// is the same as
4
interface I {
5
property: Type | undefined
6
}
7
200 Chapter10. Interfaces
ArkTSSpecification,Release1.2.0
#### 10.4.1 Required Interface Properties

Arequiredpropertydefinedintheformofafieldimplicitlydefinesthefollowing:
• Getter,ifthepropertyismarkedasreadonly;
• Otherwise,bothagetterandasetterwiththesamename.
Atypeannotationforthefielddefinesreturntypeforthegetterandtypeofparameterforthesetter.
Asaresult,thefollowingdeclarationshavethesameeffect:
interface Style {
1
color: string
2
}
3
// is the same as
4
interface Style {
5
get color(): string
6
set color(s: string)
7
}
8
Note. Arequiredpropertydefinedinaformofaccessorsdoesnotdefineanyadditionalentitiesintheinterface.
A class that implements an interface with properties can also use a field or an accessor notation (see Implementing
RequiredInterfaceProperties,ImplementingOptionalInterfaceProperties).
#### 10.4.2 Optional Interface Properties

Anoptionalpropertycanbedefinedintwoforms:
• Shortformidentifier '?' ':' T;or
• Explicitformidentifier ':' T | undefined.
Inbothcases,identifierhaseffectivetypeT | undefined.
Theoptionalpropertyimplicitlydefinesthefollowing:
• Agetter(ifthepropertyismarkedasreadonly);
• Otherwise,bothagetterandasetterwiththesamename.
Accessors have implicitly defined bodies, in this aspect they are similar to Default Interface Method Declarations.
However,ArkTSdoesnotsupportexplicitlydefinedaccessorswithbodies.
Thefollowingdeclaration:
interface I {
1
num?: number
2
}
3
–implicitlydeclarestwoaccessors:
interface I {
1
get num(): number | undefined { return undefined }
2
set num(x: number | undefined) { throw new InvalidStoreAccessError }
3
}
4
10.4. InterfaceProperties 201
ArkTSSpecification,Release1.2.0
Ifthedefaultsetterisnotoverriddeninaclassthatimplementstheinterface,InvalidStoreAccessErroristhrown
atattempttosetvalueofanoptionalproperty. SeealsoImplementingOptionalInterfaceProperties.
### 10.5 Interface Method Declarations

Anordinaryinterfacemethoddeclarationspecifiesthemethodnameandsignature,andiscalledabstract. Itsimplicit
accessibilityispublic.
Aninterfacemethodcanhaveabody(seeDefaultInterfaceMethodDeclarations)asanexperimentalfeature.
Thesyntaxofinterfacemethoddeclarationispresentedbelow:
interfaceMethodDeclaration:
identifier signature
| interfaceDefaultMethodDeclaration
;
### 10.6 Interface Inheritance

InterfaceI inheritsallpropertiesandmethodsfromitsdirectsuperinterfaces. SemanticchecksaredescribedinOver-
ridingandOverloadinginInterfaces.
Note. Thesemanticrulesofmethodsapplytopropertiesbecauseanyinterfacepropertyimplicitlydefinesagetter,a
setter,orboth.
Privatemethodsdefinedinsuperinterfacesarenotaccessible(seeAccessible)intheinterfacebody.
Acompile-timeerroroccursifinterfaceI declaresaprivatemethodmwithasignaturecompatiblewiththeinstance
method𝑚′(seeOverride-CompatibleSignatures)thathasanyaccessmodifierinthesuperinterfaceofI.
202 Chapter10. Interfaces
CHAPTER
ELEVEN
ENUMERATIONS
Enumerationtypeenumspecifiesadistinctuser-definedtypewithanassociatedsetofnamedconstantsthatdefineits
possiblevalues.
Thesyntaxofenumerationdeclarationispresentedbelow:
enumDeclaration:
'const'? 'enum' identifier (':' type)? '{' enumConstantList? '}'
;
enumConstantList:
enumConstant (',' enumConstant)* ','?
;
enumConstant:
identifier ('=' constantExpression)?
;
Type const enum issupportedforsource-levelcompatibilitywithTypeScript. Themodifier constisskippedasit
hasnoimpactonenumsemanticsinArkTS.
Qualificationbytypeismandatorytoaccesstheenumerationconstant,exceptenumerationconstantinitializationex-
pressions:
enum Color { Red, Green, Blue }
1
let c: Color = Color.Red
2
3
enum Flags { Read, Write, ReadWrite = Read | Write }
4
// No need to use Flags.Read | Flags.Write in initialization
5
Ifenumerationtypeisexported,thenallenumerationconstantsareexportedalongwiththemandatoryqualification.
Forexample,ifColorisexported,thenallconstantslikeColor.Redareexportedalongwiththemandatoryqualifica-
tionColor.
Thevalueofanenumconstantcanbesetasfollows:
• Explicitlytoanumericconstantexpression(expressionoftypeintorlong)ortoaconstantexpressionoftype
string;or
• Implicitlybyomittingtheconstantexpression.
Ifconstantexpressionisomitted,thenthevalueoftheenumconstantissetimplicitlytoanintegervalue(seeEnumer-
ationIntegerValues).
Acompile-timeerroroccursifintegerorstringtypeenumerationconstantsarecombinedinasingleenumeration.
203
ArkTSSpecification,Release1.2.0
A type to which all enumeration constant values belong is called enumeration base type. This type is int, long or
string.
Anyenumerationconstantisoftypeenumeration. Implicitconversion(seeEnumerationtoConstantsTypeConver-
sions)ofanenumerationconstanttonumerictypesortypestringdependsonthetypeofconstants.
Inaddition,allenumerationconstantnamesmustbeunique. Otherwise,acompile-timeerroroccurs.
enum E1 { A, B = "hello" } // compile-time error
1
enum E2 { A = 5, B = "hello" } // compile-time error
2
enum E3 { A = 5, A = 77 } // compile-time error
3
enum E4 { A = 5, B = 5 } // OK! values can be the same
4
EmptyenumissupportedasacornercaseforcompatibilitywithTypeScript.
enum Empty {} // OK
1
### 11.1 Enumeration Integer Values

Theintegervalueofanenumconstantissetimplicitlyifanenumerationconstantspecifiesnovalue.
Aconstantexpressionoftypeintorlongcanbeusedtosetthevalueexplicitly:
enum Background { White = 0xFF, Grey = 0x7F, Black = 0x00 }
1
enum LongEnum { A = 0x7FFF_FFFF_1, B, C }
2
Choosingwhichtypetouse—intorlong—isbasedonthesameprincipleasforintegerliterals(seeIntegerLiterals).
Ifallconstantshavenovalue,thenthefirstconstantisassignedthevaluezero. Theotherconstantisassignedthevalue
oftheimmediatelyprecedingconstantplusone.
Ifsomebutnotallconstantshavetheirvaluessetexplicitly, thenthevaluesoftheconstantsaresetbythefollowing
rules:
• Theconstantwhichisthefirstandhasnoexplicitvaluegetszerovalue.
• Constantwithanexplicitvaluehasthatexplicitvalue.
• Constantthatisnotthefirstandhasnoexplicitvaluetakesthevalueoftheimmediatelyprecedingconstantplus
one.
Intheexamplebelow,thevalueof Redis0,of Blue,5,andof Green,6:
enum Color { Red, Blue = 5, Green }
1
### 11.2 Enumeration String Values

Astringvalueforenumerationconstantsmustbesetexplicitly:
204 Chapter11. Enumerations
ArkTSSpecification,Release1.2.0
enum Commands { Open = "fopen", Close = "fclose" }
1
### 11.3 Enumeration Operations

ThevalueofanenumerationconstantcanbeconvertedtotypestringbyusingthemethodtoString:
enum Color { Red, Green = 10, Blue }
1
let c: Color = Color.Green
2
console.log(c.toString()) // prints: 10
3
Thenameofenumerationtypecanbeindexedbythevalueofthisenumerationtypetogetthenameoftheconstant:
enum Color { Red, Green = 10, Blue }
1
let c: Color = Color.Green
2
console.log(Color[c]) // prints: Green
3
Ifseveralenumerationconstantshavethesamevalue,thenthetextuallylastconstanthasthepriority:
enum E { One = 1, one = 1, oNe = 1 }
1
console.log(E.fromValue (1)) // prints: oNe
2
AdditionalmethodsavailableforenumerationtypesandconstantsarediscussedinEnumerationMethodsinthechapter
ExperimentalFeatures.
11.3. EnumerationOperations 205
ArkTSSpecification,Release1.2.0
206 Chapter11. Enumerations
CHAPTER
TWELVE
ERROR HANDLING
ArkTSisdesignedtoprovidefirst-classsupportinrespondingto, andrecoveringfromdifferenterrorsituationsina
program. Normalprogramexecutioncanbeinterruptedbytheoccurrenceofsituationsoftwokinds:
• Runtimeerrors(e.g.,nullpointerdereferencing,arrayboundschecking,ordivisionbyzero);
• Operationcompletionfailures(e.g.,thetaskofreadingandprocessingdatafromafileondiskcanfailifthefile
doesnotexistonaspecifiedpath,readpermissionsarenotavailable,orelse).
ThetermerrorinthisSpecificationdenotesallkindsoferrorsituations.
### 12.1 Errors

Error is the base class of all error situations. Defining a new error class is normally not required because essential
errorclassesforvariouscases(e.g.,RangeError)aredefinedinthestandardlibrary(seeStandardLibrary).
However, a developer can handle a new error situation by using Error class itself, or by a subclass of Error. An
exampleoferrorhandlingisprovidedbelow:
class UnknownError extends Error { // User-defined error class
1
error: Error
2
constructor (error: Error) {
3
super()
4
this.error = error
5
}
6
}
7
8
function get_array_element<T>(array: T[], index: number): T|null {
9
try {
10
return array[index] // access array
11
}
12
catch (error) {
13
if (error instanceof RangeError) // invalid index detected
14
return null
15
(continuesonnextpage)
207
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
throw new UnknownError (error) // Unknown error occurred
16
}
17
}
18
Inmostcases,errorsareraisedbytheArkTSruntimesystem,orbythestandardlibrary(seeStandardLibrary)code.
Newerrorsituationscanbecreatedandraisedbythrowstatements(seethrowStatements).
Errorsarehandledbyusingtrystatements(seetryStatements).
Note. Noteveryerrorcanberecovered.
function handleAll(
1
actions : () => void,
2
handling_actions : () => void)
3
{
4
try {
5
actions()
6
}
7
catch (x) { // Type of x is Error
8
handling_actions()
9
}
10
}
11
208 Chapter12. ErrorHandling
CHAPTER
THIRTEEN
MODULES AND NAMESPACES
ProgramsinArkTSarestructuredassequencesofelementsreadyforcompilationcalledmodules. Eachmodulecre-
ates its own scope (see Scopes). Variables, functions, classes, interfaces, or other declarations of a module are only
accessible(seeAccessible)withinsuchascopeifnotexplicitlyexported.
Avariable,function,class,interface,orotherdeclarationsexportedfromamodulemustbeimportedfirstbythemodule
thatistousethem.
Allmodulesarestoredinafilesystemoradatabase(seeModulesinHostSystem).
Amodulecanoptionallyconsistofthefollowingfourparts:
1. Importdirectivesthatenablereferringimporteddeclarationsinamodule;
2. Top-leveldeclarations;
3. Top-levelstatements;and
4. Re-exportdirectives.
Thesyntaxofmoduleispresentedbelow:
moduleDeclaration:
importDirective* (topDeclaration | topLevelStatements | exportDirective)*
;
Everymodulecandirectlyuseallexportedentitiesfromthestandardlibrary(seeStandardLibraryUsage).
// Hello, world! module
1
function main() {
2
console.log("Hello, world!") // console is defined in the standard library
3
}
4
Ifamodulehasatleastonetop-levelambientdeclaration(seeAmbientDeclarations)thenallotherdeclarationsmust
beambientaswellandnotop-levelstatements(seeTop-LevelStatements). Otherwise,acompile-timeerroroccurs.
declare let x: number
1
function main() {}
2
// compile-time error: ambient and non-ambient declarations are mixed
3
209
ArkTSSpecification,Release1.2.0
### 13.1 Import Directives

Importdirectivesmakeentitiesexportedfromothermodules(seeModulesandNamespaces)availableforuseinthe
currentmodulebyusingdifferentbindingforms. Thesedirectiveshavenoeffectduringtheprogramexecution.
Animportdeclarationhasthefollowingtwoparts:
• Importpaththatdeterminesfromwhatmoduletoimport;
• Importbindingsthatdefinewhatentities,andinwhatform(eitherqualifiedorunqualified)thecurrentmodule
canuse.
Thesyntaxofimportdirectivesispresentedbelow:
importDirective:
'import' 'type'? bindings 'from' importPath
;
bindings:
defaultBinding
| (defaultBinding ',')? allBinding
| (defaultBinding ',')? selectiveBindings
;
allBinding:
'*' bindingAlias
;
bindingAlias:
'as' identifier
;
defaultBinding:
identifier
;
selectiveBindings:
nameBinding (',' nameBinding)*
;
nameBinding:
identifier bindingAlias?
| 'default' 'as' identifier
;
importPath:
StringLiteral
;
Eachbindingaddsadeclarationordeclarationstothescopeofamodule(seeScopes). Anydeclarationaddedsomust
bedistinguishableinthedeclarationscope(seeDeclarations).
ImportwithtypemodifierisdiscussedinImportTypeDirective.
Acompile-timeerroroccursif:
• Declarationaddedtothescopeofamodulebyabindingisnotdistinguishable;
210 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
• Moduleimportsitselfdirectly: importPathreferstothefileinwhichthecurrentmoduleisstored;or
#### 13.1.1 Bind All with Qualified Access

Importbinding* as AbindsthesinglenamedentityAtothedeclarationscopeofthecurrentmodule.
AqualifiednameconsistingofAandthenameofentityA.nameisusedtoaccessanyentityexportedfromthemodule
asdefinedbytheimportpath.
Import Usage
import * as Math from "..." let x = Math.sin(1.0)
Thisformofimportisrecommendedbecauseitsimplifiesthereadingandunderstandingofthesourcecodewhenall
exportedentitiesareprefixedwiththenameoftheimportedmodule.
#### 13.1.2 Default Import Binding

Defaultimportbindingallowsimportingadeclarationexportedfromamoduleasdefaultexport. Knowingtheactual
nameofadeclarationisnotrequiredasthenewnameisgivenatimporting. Acompile-timeerroroccursifanother
formofimportisusedtoimportanentityinitiallyexportedasdefault.
Therearetwoformsofdefaultimportbinding:
• Singleidentifier;
• Specialformofselectiveimportwiththekeyworddefault.
import DefaultExportedItemBindedName from ".../someFile"
1
import {default as DefaultExportedItemNewName} from ".../someFile"
2
function foo () {
3
let v1 = new DefaultExportedItemBindedName()
4
5
// instance of class 'SomeClass' to be created here
let v2 = new DefaultExportedItemNewName()
6
7
// instance of class 'SomeClass' to be created here
}
8
9
// SomeFile
10
export default class SomeClass {}
11
12
// Or
13
class SomeClass {}
14
export default SomeClass
15
13.1. ImportDirectives 211
ArkTSSpecification,Release1.2.0
#### 13.1.3 Selective Binding

Selectivebindingallowstobindanentityexportedasidentifier, oranentityexportedbydefault(seeDefaultImport
Binding).
Bindingwithidentifierbindsanexportedentitywiththenameidentifiertothedeclarationscopeofthecurrentmodule.
Ifnobindingaliasispresent,thentheentityisaddedtothedeclarationscopeundertheoriginalname. Otherwise,the
identifierspecifiedinbindingaliasisused. Inthelattercase,theboundedentityisnolongeraccessible(seeAccessible)
undertheoriginalname.
If an identifier denotes an overload alias (see Function Overload Declarations), then all its accessible overloaded
functions,eitherimportedornot,areconsideredintheprocessofOverloadResolutionforcallvalidity.
// File1
1
export function f1(p: number) {}
2
export function f2(p: string) {}
3
export overload foo {f1, f2}
4
5
// File2
6
import {foo} from "File1" // Note: f1 and f2 are not mandatory imported
7
foo(5) // f1() is called
8
foo("a string") // f2() is called
9
10
// File3
11
import {foo, f1} from "File1" // Note: f1 is accessible as well
12
f1(5) // f1() is called
13
foo(6) // f1() is called
14
foo("a string") // f2() is called
15
Selectivebindingthatusesexportedentitiesisrepresentedintheexamplesbelow:
export const PI = 3.14
1
export function sin(d: number): number {}
2
Note. Theimportpathofthemoduleisirrelevantandreplacedfor‘...’intheexamplesbelow:
Import Usage
import {sin} from "..." let x = sin(1.0)
let f: float = 1.0
import {sin as Sine} from " let x = Sine(1.0) // OK
..." let y = sin(1.0) /* Error␣
‘sin’
˓→
is not accessible */
Asingleimportstatementcanlistseveralnamesasfollows:
212 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
Import Usage
import {sin, PI} from "..." let x = sin(PI)
import {sin as Sine, PI}␣ let x = Sine(PI)
from "
˓→
..."
ComplexcaseswithseveralbindingsmixedononeimportpatharediscussedbelowinSeveralBindingsforOneImport
Path.
#### 13.1.4 Import Type Directive

An import directive can have a type modifier exclusively for a better syntactic compatibility with TypeScript (also
seeExportTypeDirective). ArkTSsupportsnoadditionalsemanticchecksforentitiesimportedbyusingimporttype
directives.
ThesemanticchecksperformedbythecompilerinTypeScriptbutnotinArkTSarerepresentedbythefollowingcode:
// File module.ets
1
console.log ("Module initialization code")
2
3
export class Class1 {/*body*/}
4
5
class Class2 {}
6
export type {Class2}
7
8
// MainProgram.ets
9
10
import {Class1} from "./module.ets"
11
import type {Class2} from "./module.ets"
12
13
let c1 = new Class1() // OK
14
let c2 = new Class2() // Compile-time error in Typescript, OK in ArkTS
15
#### 13.1.5 Import Path

Importpathisastringliteralthatdetermineswhereandhowanimportedmoduleistobesearchedfor.
Importpathcanincludethefollowing:
• Initialdot‘.’ortwodots‘..’followedbytheslashcharacter‘/’.
13.1. ImportDirectives 213
ArkTSSpecification,Release1.2.0
• Oneormorepathcomponents(thesubsetofcharactersandcasesensitivityofpathcomponentsmustfollowthe
pathrulesofahostfilesystem).
• Slashcharactersseparatingcomponentsofthepath.
Theslashcharacter‘/’isusedinimportpathsirrespectiveofthehostsystem. Thebackslashcharacterisnotusedin
thiscontext.
In most file systems, an import path looks like a file path. Relative (see below) and non-relative import paths have
differentresolutionsthatmaptheimportpathtoafilepathofthehostsystem.
The compiler uses its own algorithm to locate a module source that processes the import path. If the import path
specifiesnofileextension,thenthecompilercanappendsomeaccordingtoitsownrulesandpriorities. Iftheimport
path refers to a folder, then the way to handle the case is determined by the actual compiler. If the compiler cannot
locateamodulesourcedefinitely,thenacompile-timeerroroccurs.
Arelativeimportpathstartswith‘./’or‘../’. Examplesofrelativepathsarepresentedbelow:
"./components/entry"
1
"../constants/http"
2
Resolvingrelativeimportisrelativetotheimportingfile. Relativeimportisusedonmodulestomaintaintheirrelative
location.
import * as Utils from "./mytreeutils"
1
Otherimportpathsarenon-relative.
Resolvinganon-relativepath dependsonthecompilationenvironment. Thedefinitionofthecompilerenvironment
canbeparticularlyprovidedinaconfigurationfileorenvironmentvariables.
ThebaseURLsettingisusedtoresolveapaththatstartswith‘/’. Pathmappingisusedinallothercases. Resolution
detailsdependontheimplementation. Forexample,thecompilationconfigurationfilecancontainthefollowinglines:
"baseUrl": "/home/project",
1
"paths": {
2
"std": "/arkts/stdlib"
3
}
4
In the example above, /net/http is resolved to /home/project/net/http, and std/components/treemap to
/arkts/stdlib/components/treemap.
Filename,placement,andformatareimplementation-specific.
Iftheaboveconfigurationisineffect,thefirstpathmapsdirectlytofilesystemafterapplyingbaseUrl,whilestdin
thesecondpathisreplacedfor/arkts/stdlib. Examplesofnon-relativepathsarepresentedbelow.
"/net/http"
1
"std/components/treemap"
2
214 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
#### 13.1.6 Several Bindings for One Import Path

Thesameboundentitiescanusethefollowing:
• Severalimportbindings,
• Oneimportdirective,orseveralimportdirectiveswiththesameimportpath:
Inoneimportdirective
import {sin, cos} from "..."
Inseveralimportdirectives
import {sin} from "..."
import {cos} from "..."
Noconflictoccursintheaboveexample,becausetheimportbindingsdefinedisjointsetsofnames.
Theorderofimportbindingsinanimportdeclarationhasnoinfluenceontheoutcomeoftheimport.
Therulesbelowprescribewhatnamesmustbeusedtoaddboundentitiestothedeclarationscopeofthecurrentmodule
ifmultiplebindingsareappliedtoasinglename:
13.1. ImportDirectives 215
ArkTSSpecification,Release1.2.0
Case Sample Rule
Anameisexplicitlyusedwithoutan OK. The compile-time warning is
aliasinseveralbindings. recommended.
import {sin, sin}
from "..."
A name is used explicitly without OK.Nowarning.
aliasinonebinding.
import {sin}
from "..."
A name is explicitly used without OK. Both the name and qualified
alias,andimplicitlywithalias. namecanbeused:
import {sin}
sinandM.sinareaccessible.
from "..."
import * as M
from "..."
Anameisexplicitlyusedwithalias. OK. Only alias is accessible for the
name,butnottheoriginalname:
import {sin as Sine}
• Sineisaccessible;
from "..."
• sinisnotaccessible.
Anameisexplicitlyusedwithalias, OK.Bothoptionscanbeused:
andimplicitlywithalias. • Sineisaccessible;
import {sin as Sine}
• M.sinisaccessible.
from "..."
import * as M
from "..."
Anameisexplicitlyusedwithalias OK.Bothaliasesareaccessible. But
severaltimes. warningcanbedisplayed.
import {sin as Sine,
sin as SIN}
from "..."
### 13.2 Standard Library Usage

Allentitiesexportedfromthestandardlibrary(seeStandardLibrary)areaccessibleassimplenames(seeAccessible)
in any module. Using these names as programmer-defined entities at module scope causes a compile-time error in
accordancetoDeclarations.
1
console.log("Hello, world!") // ok, 'console' is defined in the library
2
let console = 5 // compile-time error
3
216 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
### 13.3 Top-Level Declarations

Top-leveldeclarationsdeclaretop-leveltypes(class,interface,orenumseeTypeDeclarations),top-levelvariables
(seeVariableDeclarations), constants(seeConstantDeclarations), functions(seeFunctionDeclarations, overloads
(seeOverloadDeclarations),namespaces(seeNamespaceDeclarations),orotherdeclarations(seeAmbientDeclara-
tions,Annotations,FunctionswithReceiver,AccessorswithReceiver). Top-leveldeclarationscanbeexported.
Thesyntaxoftop-leveldeclarationsispresentedbelow:
topDeclaration:
('export' 'default'?)?
annotationUsage?
( typeDeclaration
| variableDeclarations
| constantDeclarations
| functionDeclaration
| overloadFunctionDeclaration
| namespaceDeclaration
| ambientDeclaration
| annotationDeclaration
| accessorDeclaration
| functionWithReceiverDeclaration
| accessorWithReceiverDeclaration
)
;
export let x: number[], y: number
1
TheusageofannotationsisdiscussedinUsingAnnotations.
#### 13.3.1 Exported Declarations

Top-leveldeclarationscanuseexportmodifiersthatmakethedeclarationsaccessible(seeAccessible)inothermodules
byusingimport(seeImportDirectives). Thesameresultmaybeachievedusingexportdirective(seeExportDirectives)
fortnetop-leveldeclaration. Thedeclarationswhicharenotexportedasmentionedabovecanbeusedonlyinsidethe
moduletheyaredeclaredin.
export class Point {}
1
export let Origin = new Point(0, 0)
2
export function Distance(p1: Point, p2: Point): number {
3
// ...
4
}
5
Inaddition,onlyonetop-leveldeclarationcanbeexportedbyusingthedefaultexportdirective. Itallowsspecifying
nodeclarednamewhenimporting(seeDefaultImportBindingfordetails). Acompile-timeerroroccursifmorethan
onetop-leveldeclarationismarkedasdefault.
export default let PI = 3.141592653589
1
Anothersupportedformofexportdefaultisusinganexpressionasexportdefaulttarget. Thisexportdirectiveeffectively
meansthatananonymousconstantvariableiscreatedwithavalueequaltothevalueoftheexpressionevaluationresult.
13.3. Top-LevelDeclarations 217
ArkTSSpecification,Release1.2.0
The export can be imported only by providing a name for the constant variable that is exported by using this export
directive. Otherwise,acompile-timeerroroccurs.
// File1
1
class A {
2
foo () {}
3
}
4
export default new A
5
6
// File2
7
import {default as a} from "File1"
8
9
10
a.foo() // Calling method foo() of class A where 'a' is an instance of type A
11
a = new A // Compile-time error as 'a' is a constant variable
12
// File3
13
import * as a from "File1" /* Compile-time error: such form of import
14
cannot be used for the default export */
15
Ifafunction,avariable,aconstant,oranaccessorisexported,oranexportedclassfieldormethodispublic,thenany
typedeclaredinthecurrentmoduleandusedintheirdeclarationmustbeexported. Otherwise,acompile-timeerror
occurs.
// Module
1
2
export function foo (p: SomeType): SomeType { ... } // Type 'SomeType' is not exported
3
export let v: SomeType // Type 'SomeType' is not exported
export class SomeClass {
4
5
field: SomeType // Type 'SomeType' is not exported
6
foo (p: SomeType): SomeType { ... } // Type 'SomeType' is not exported
}
7
class SomeType {}
8
### 13.4 Namespace Declarations

Namespacedeclarationintroducesthequalifiednametobeusedasaqualifierforaccesstoeachexportedentityofthe
namespace.
Thesyntaxofnamespacedeclarationsispresentedbelow:
namespaceDeclaration:
'namespace' qualifiedName
'{' namespaceMember* staticBlock? namespaceMember* '}'
;
namespaceMember:
topDeclaration | exportDirective
;
Namespacecanhaveaninitializerblock(staticBlockinnamespacedeclarationsyntaxabove). Theinitializerblockis
calledonlyincasewhenatleastoneofexportednamespacemembersisusedintheprogram. Itisguaranteedthatits
218 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
codeiscalledbeforeanyuseofnamespacemembers(seeStaticInitializationfordetail).
Theusageofanamespaceisrepresentedintheexamplebelow:
namespace NS1 {
1
export function foo() { }
2
export let variable = 1234
3
export const constant = 1234
4
export let someVar: string
5
6
// Will be called before any use of NS1 members
7
static {
8
someVar = "some string"
9
console.log("Init for NS1 done")
10
}
11
export function bar() {}
12
}
13
14
namespace NS2 {
15
export const constant = 1
16
// Will never be called since NS2 members are never used
17
static {
18
console.log("Init for NS2 done")
19
}
20
export function bar() {}
21
}
22
23
export function bar() {} // That is a different bar()
24
25
if (NS1.variable == NS1.constant) {
26
NS1.variable = 4321
27
}
28
NS1.bar() // namespace bar() is called
29
bar() // top-level bar() is called
30
Note. An exported namespace entity can be used in the form of a qualifiedName outside a namespace in the same
module. Anynamespaceentitycanbeandtypicallyisusedinsideanamespacewithoutqualification,i.e.,withouta
namespace name. A qualifiedName inside a namespace can be used for a namespace entity only when the entity is
exported. UsingaqualifiedNamefornon-exportedentitybothinsideandoutsideanamespacecausesacompile-time
error:
namespace NS {
1
export let a: number = 1
2
let b = 2
3
4
export function foo() {
5
let v: number
6
v = a // OK, no qualification
7
8
v = NS.a // OK, `a` exported
}
9
10
export function bar() {
11
let v: number
12
v = b // OK, no qualification
13
(continuesonnextpage)
13.4. NamespaceDeclarations 219
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
14
v = NS.b // CTE, `b` not exported
}
15
}
16
17
18
NS.a = 1 // OK, `NS.a` exported
19
NS.b = 1 // CTE, `NS.b` not exported
Note. Anamespacemustbeexportedtobeusedinanothermodule:
// File1
1
namespace Space1 {
2
export function foo() { ... }
3
export let variable = 1234
4
export const constant = 1234
5
}
6
export namespace Space2 {
7
export function foo(p: number) { ... }
8
export let variable = "1234"
9
}
10
11
// File2
12
import {Space2 as Space1} from "File1"
13
14
15
// compile-time error - there is no variable or constant called 'constant'
if (Space1.variable == Space1.constant) {
16
17
// compile-time error - incorrect assignment as type 'number'
18
// is not compatible with type 'string'
Space1.variable = 4321
19
}
20
21
Space1.foo() // compile-time error - there is no function 'foo()'
Space1.foo(1234) // OK
22
Note. Embeddednamespacesareallowed:
namespace ExternalSpace {
1
export function foo() { ... }
2
export let variable = 1234
3
export namespace EmbeddedSpace {
4
export const constant = 1234
5
}
6
}
7
8
if (ExternalSpace.variable == ExternalSpace.EmbeddedSpace.constant) {
9
ExternalSpace.variable = 4321
10
}
11
Note. Namespaceswithidenticalnamespacenamesinasinglemodulemergetheirexporteddeclarationsintoasingle
namespace. Aduplicationcausesacompile-timeerror. Exportedandnon-exporteddeclarationswiththesamename
arealsoconsideredacompile-timeerror. Onlyoneofthemergingnamespacescanhaveaninitializer. Otherwise, a
compile-timeerroroccurs.
// One source file
1
namespace A {
2
(continuesonnextpage)
220 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
export function foo() { console.log ("1st A.foo() exported") }
3
function bar() { }
4
export namespace C {
5
export function too() { console.log ("1st A.C.too() exported") }
6
}
7
}
8
9
namespace B { }
10
11
namespace A {
12
export function goo() {
13
A.foo() // calls exported foo()
14
foo() /* calls exported foo() as well as all A namespace
15
declarations are merged into one */
16
A.C.moo()
17
}
18
//export function foo() { }
19
// Compile-time error as foo() was already defined
20
21
// function foo() { console.log ("2nd A.foo() non-exported") }
22
// Compile-time error as foo() was already defined as exported
23
}
24
25
namespace A.C {
26
export function moo() {
27
too() // too() accessible when namespace C and too() are both exported
28
A.C.too()
29
30
}
31
}
32
33
A.goo()
34
35
// File
36
namespace A {
37
export function foo() { ... }
38
export function bar() { ... }
39
}
40
41
namespace A {
42
function goo() { bar() } // exported bar() is accessible in the same namespace
43
export function foo() { ... } // Compile-time error as foo() was already defined
44
}
45
46
namespace X {
47
static {}
48
}
49
namespace X {
50
static {} // Compile-time error as only one initializer allowed
51
}
52
Note. Anamespacenamecanbeaqualifiedname. Itisashortcutnotationofembeddednamespacesasrepresented
below:
13.4. NamespaceDeclarations 221
ArkTSSpecification,Release1.2.0
namespace A.B {
1
/*some declarations*/
2
}
3
Thecodeaboveistheshortcuttothefollowingcode:
namespace A {
1
export namespace B {
2
/*some declarations*/
3
}
4
}
5
Thiscodeillustratestheusageofdeclarationsinthefollowingcase:
namespace A.B.C {
1
export function foo() { ... }
2
}
3
4
5
A.B.C.foo() // Valid function call, as 'B' and 'C' are implicitly exported
Ifanambientnamespace(seeAmbientNamespaceDeclarations)definedinamodule(seeModulesandNamespaces),
thenallambientnamespacedeclarationsareaccessibleacrossalldeclarationsandtop-levelstatementsofthemodule.
declare namespace A {
1
function foo(): void
2
type X = Array<number>
3
}
4
5
6
A.foo() // Valid function call, as 'foo' is accessible for top-level statements
function foo () {
7
8
A.foo() // Valid function call, as 'foo' is accessible here as well
}
9
class C {
10
method () {
11
12
A.foo() // Valid function call, as 'foo' is accessible here too
let x: A.X = [] // Type A.X can be used
13
}
14
}
15
### 13.5 Export Directives

Exportdirectiveallowsthefollowing:
• Specifyingaselectivelistofexporteddeclarationswithoptionalrenaming;
• Specifyinganameofonedeclaration;
• Exportingatype;or
• Re-exportingdeclarationsfromothermodules.
Thesyntaxofanexportdirectiveispresentedbelow:
222 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
exportDirective:
selectiveExportDirective
| singleExportDirective
| exportTypeDirective
| reExportDirective
;
#### 13.5.1 Selective Export Directive

Top-leveldeclarationscanbemadeexported byusingaselectiveexportdirective. Theselectiveexportdirectivepro-
vides an explicit list of names of the declarations to be exported. Optional renaming allows having the declarations
exportedwithnewnames.
Thesyntaxofselectiveexportdirectiveispresentedbelow:
selectiveExportDirective:
'export' selectiveBindings
;
Aselectiveexportdirectiveusesthesameselectivebindingsasanimportdirective:
export { d1, d2 as d3}
1
Theabovedirectiveexports‘d1’byitsname,and‘d2’as‘d3’. Thename‘d2’isnotaccessible(seeAccessible)inthe
modulesthatimportthismodule.
#### 13.5.2 Single Export Directive

Singleexportdirectiveallowsspecifyingthedeclarationtobeexportedfromthecurrentmodulebyusingthedeclara-
tion’sownname,oranonymously.
Thesyntaxofsingleexportdirectiveispresentedbelow:
singleExportDirective:
'export'
( identifier
| 'default' (expression | identifier)
| '{' identifier 'as' 'default' '}'
)
;
Ifdefaultispresent,thenonlyonesuchexportdirectiveispossibleinthecurrentmodule. Otherwise,acompile-time
erroroccurs.
Thedirectiveintheexamplebelowexportsvariable‘v’byitsname:
13.5. ExportDirectives 223
ArkTSSpecification,Release1.2.0
export v
1
let v = 1
2
Thedirectiveintheexamplebelowexportsclass‘A’byitsnameasdefaultexport:
class A {}
1
export default A
2
export {A as default} // such syntax is also acceptable
3
Thedirectiveintheexamplebelowexportsaconstantvariableanonymously:
class A {}
1
export default new A
2
Singleexportdirectiveactsasre-exportwhenthedeclarationreferredtobyidentifierisimported.
import {v} from "some location"
1
export v
2
#### 13.5.3 Export Type Directive

AnexportdirectivecanhaveatypemodifierexclusivelyforabettersyntacticcompatibilitywithTypeScript(alsosee
ImportTypeDirective).
Theexporttypedirectivesyntaxispresentedbelow:
exportTypeDirective:
'export' 'type' selectiveBindings
;
ArkTSsupportsnoadditionalsemanticchecksforentitiesexportedbyusingexporttypedirectives.
#### 13.5.4 Re-Export Directive

In addition to exporting what is declared in the module, it is possible to re-export declarations that are part of other
modules’export. Aparticulardeclarationoralldeclarationscanbere-exportedfromamodule. Whenre-exporting,
newnamescanbegiven. Thisactionissimilartoimportingbuthastheoppositedirection.
Thesyntaxofre-exportdirectiveispresentedbelow:
reExportDirective:
'export'
('*' bindingAlias?
| selectiveBindings
| '{' 'default' bindingAlias? '}'
)
(continuesonnextpage)
224 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
'from' importPath
;
AnimportPathcannotrefertothefilethecurrentmoduleisstoredin. Otherwise,acompile-timeerroroccurs.
Ifre-exporteddeclarationsarenotdistinguishable(seeDeclarations)withinthescopeofthecurrentmodule, thena
compile-timeerroroccurs.
There-exportingpracticesarerepresentedinthefollowingexamples:
export * from "path_to_the_module" // re-export all exported declarations
1
export * as qualifier from "path_to_the_module"
2
// re-export all exported declarations with qualification
3
export { d1, d2 as d3} from "path_to_the_module"
4
// re-export particular declarations some under new name
5
export {default} from "path_to_the_module"
6
// re-export default declaration from the other module
7
export {default as name} from "path_to_the_module"
8
9
// re-export default declaration from the other module under 'name'
### 13.6 Top-Level Statements

Amodulecancontainsequencesofstatementsthatlogicallycompriseonesequenceofstatements.
Thesyntaxoftop-levelstatementsispresentedbelow:
topLevelStatements:
statement*
;
A module can contain any number of top-level statements that logically merge into a single sequence in the textual
order:
statements_1
1
/* top-declarations except constant and variable declarations */
2
statements_2
3
Thesequenceaboveisequaltothefollowing:
/* top-declarations except constant and variable declarations */
1
statements_1; statements_2
2
Thissituationisrepresentedbytheexamplebelow:
// The actual text combination of the statements and declarations
1
console.log ("Start of top-level statements")
2
type A = number | string
3
let a: A = 56
4
function foo () {
5
console.log (a)
6
(continuesonnextpage)
13.6. Top-LevelStatements 225
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
7
a = "a string"
8
9
10
// The logically ordered text - declarations then statements
11
type A = number | string
12
function foo () {
13
console.log (a)
14
}
15
console.log ("Start of top-level statements")
16
let a: A = 56
17
a = "a string"
18
• If a module is imported by some other module, then the semantics of top-level statements is to initialize the
importedmodule. Itmeansthatalltop-levelstatementsareexecutedonlyoncebeforeacalltoanyotherfunction,
orbeforetheaccesstoanytop-levelvariableofthemodule.
• Ifamoduleisusedasaprogram,thentop-levelstatementsareusedasaprogramentrypoint(seeProgramEntry
Point). Thesetoftop-levelstatementsbeingemptyimpliesthattheprogramentrypointisalsoemptyanddoes
nothing. Ifamodulehasthemainfunction,thenitisexecutedaftertheexecutionofthetop-levelstatements.
// Source file A
1
{ // Block form
2
console.log ("A.top-level statements")
3
}
4
5
// Source file B
6
import * as A from "Source file A "
7
function main () {
8
console.log ("B.main")
9
}
10
Theoutputisasfollows:
A. Top-levelstatements,
B. Main.
// One source file
1
console.log ("A.Top-level statements")
2
function main () {
3
console.log ("B.main")
4
}
5
Acompile-timeerroroccursiftop-levelstatementscontainareturnstatement(ExpressionStatements).
Theexecutionoftop-levelstatementsmeansthatallstatements,excepttypedeclarations,areexecutedoneafteranother
inthetextualorderoftheirappearancewithinthemoduleuntilanerrorsituationisthrown(seeErrors),orlaststatement
isexecuted.
226 Chapter13. ModulesandNamespaces
ArkTSSpecification,Release1.2.0
### 13.7 Program Entry Point

Modules can act as programs (applications). Program execution starts from the execution of a program entry point
whichcanbeofthefollowingtwokinds:
• Top-levelstatementsformodules(seeTop-LevelStatements);or
• Entrypointfunction(seebelow).
Amodulecanhavethefollowingformsofentrypoint:
• Soleentrypointfunction(mainorotherasdescribedbelow);
• Soletop-levelstatement(thefirststatementinthetop-levelstatementsactsastheentrypoint);
• Both top-level statement and entry point function (same as above, plus the function called after the top-level
statementexecutioniscompleted).
Entrypointfunctionshavethefollowingfeatures:
• Anyexportedtop-levelfunctioncanbeusedasanentrypoint. Anentrypointisselectedbythecompiler, the
executionenvironment,orboth;
• Entry point function must either have no parameters, or have one parameter of type string[] that provides
accesstotheargumentsofaprogramcommandline;
• Entrypointfunctionreturntypeiseithervoid(seeTypevoid)orint;
• Entrypointfunctioncannothaveoverloading;
• Entrypointfunctioniscalledmainbydefault.
Theexamplebelowrepresentsdifferentformsofvalidandinvalidentrypoints:
function main() {
1
// Option 1: a return type is inferred from the body of main().
2
3
// It will be 'int' if the body has 'return' with the integer expression
4
// and 'void' if no return at all in the body
}
5
6
function main(): void {
7
// Option 2: explicit :void - no return in the function body required
8
}
9
10
function main(): int {
11
// Option 3: explicit :int - return is required
12
return 0
13
}
14
15
function main(): string { // compile-time error: incorrect main signature
16
return ""
17
}
18
19
function main(p: number) { // compile-time error: incorrect main signature
20
}
21
22
// Option 4: top-level statement is the entry point
23
console.log ("Hello, world!")
24
25
// Option 5: top-level exported function
26
(continuesonnextpage)
13.7. ProgramEntryPoint 227
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
export function entry() {}
27
28
// Option 5: top-level exported function with command-line arguments
29
export function entry(cmdLine: string[]) {}
30
228 Chapter13. ModulesandNamespaces
CHAPTER
FOURTEEN
AMBIENT DECLARATIONS
Ambientdeclarationspecifiesanentitythatisdeclaredelsewhere. Ambientdeclarations:
• Providetypeinformationforentitiesincludedintoaprogramfromexternalsources.
• Introducenonewentitieslikeregulardeclarationsdo.
• Cannotincludeexecutablecode,andthushavenoinitializers.
Ambientfunctions,methods,andconstructorshavenobodies.
Thesyntaxofambientdeclarationispresentedbelow:
ambientDeclaration:
'declare'
( ambientConstantDeclaration
| ambientFunctionDeclaration
| overloadFunctionDeclaration
| ambientClassDeclaration
| ambientInterfaceDeclaration
| ambientNamespaceDeclaration
| ambientAnnotationDeclaration
| ambientAccessorDeclaration
| 'const'? enumDeclaration
| typeAlias
)
;
AnambientenumerationtypedeclarationcanbeprefixedbythekeywordconstforTypeScriptcompatibility. Ithas
noinfluenceonthedeclaredtype.
Acompile-timeerroroccursifthemodifierdeclareisusedinacontextthatisalreadyambient:
declare namespace A{
1
declare function foo(): void // compile-time error
2
}
3
Acompile-timewarningoccursifanambientdeclarationismarkedwithexportkeywordasallambientdeclarations
areexportedbydefault:
export declare namespace A{ // compile-time warning
1
function foo(): void
2
}
3
229
ArkTSSpecification,Release1.2.0
### 14.1 Ambient Constant Declarations

Thesyntaxofambientconstantdeclarationispresentedbelow:
ambientConstantDeclaration:
'const' ambientConstList ';'
;
ambientConstList:
ambientConst (',' ambientConst)*
;
ambientConst:
identifier ((':' type) | ('='␣
(IntegerLiteral|FloatLiteral|StringLiteral|MultilineStringLiteral)))
˓→
;
Aninitializerexpressionforanambientconstantmustbeanumericorstringliteral. Themeaningoftheliteralisto
define the type of the ambient constant, while the actual value must be provided when a non-ambient declaration is
available.
### 14.2 Ambient Function Declarations

Thesyntaxofambientfunctiondeclarationispresentedbelow:
ambientFunctionDeclaration:
'function' identifier
typeParameters? signature
;
Acompile-timeerroroccursifexplicitreturntypeforanambientfunctiondeclarationisnotspecified.
declare function foo(x: number): void // ok
1
declare function bar(x: number) // compile-time error
2
Ambientfunctionscannothaveparameterswithdefaultvaluesbutcanhaveoptionalparameters.
Ambientfunctiondeclarationscannotspecifyfunctionbodies.
declare function foo(x?: string): void // ok
1
declare function bar(y: number = 1): void // compile-time error
2
Note. Themodifierasynccannotbeusedinanambientcontext.
230 Chapter14. AmbientDeclarations
ArkTSSpecification,Release1.2.0
### 14.3 Ambient Overload Function Declarations

The syntax of ambient overload function declaration is identical to that of Function Overload Declarations. The
semanticsofsuchdeclarationsisdefinedbythesamerules.
// Top-level functions are overloaded
1
declare function foo1(p: string): void
2
declare function foo2(p: number): void
3
declare overload foo {foo1, foo2}
4
5
// Namespace functions are overloaded
6
declare namespace N {
7
function foo1(p: string): void
8
function foo2(p: number): void
9
overload foo {foo1, foo2}
10
}
11
12
// All calls are valid
13
foo("a string")
14
foo(5)
15
N.foo("a string")
16
N.foo(5)
17
### 14.4 Ambient Class Declarations

Thesyntaxofambientclassdeclarationispresentedbelow:
ambientClassDeclaration:
'class'|'struct' identifier typeParameters?
classExtendsClause? implementsClause?
'{' ambientClassMember* '}'
;
ambientClassMember:
ambientAccessModifier?
( ambientFieldDeclaration
| ambientConstructorDeclaration
| ambientMethodDeclaration
| overloadMethodDeclaration
| ambientClassAccessorDeclaration
| ambientIndexerDeclaration
| ambientCallSignatureDeclaration
| ambientIterableDeclaration
)
;
ambientAccessModifier:
'public' | 'protected'
;
14.3. AmbientOverloadFunctionDeclarations 231
ArkTSSpecification,Release1.2.0
Ambientfielddeclarationshavenoinitializers.
Thesyntaxofambientfielddeclarationispresentedbelow:
ambientFieldDeclaration:
ambientFieldModifier* identifier ':' type
;
ambientFieldModifier:
'static' | 'readonly'
;
Ambientconstructor,method,andaccessordeclarationshavenobodies.
Theirsyntaxispresentedbelow:
ambientConstructorDeclaration:
'constructor' parameters
;
ambientMethodDeclaration:
ambientMethodModifier* identifier signature
;
ambientMethodModifier:
'static'
;
ambientClassAccessorDeclaration:
ambientMethodModifier*
( 'get' identifier '(' ')' returnType
| 'set' identifier '(' parameter ')'
)
;
Ambientmethodscanbeoverloadedsimilarlytonon-ambientmethodswiththesamesyntaxandsemantics(seeClass
MethodOverloadDeclarations).
// Class methods are overloaded
1
declare class A {
2
foo1(p: string): void
3
foo2(p: number): void
4
overload foo {foo1, foo2}
5
}
6
7
// All methods calls are valid
8
function demo (a: A) {
9
a.foo("a string")
10
a.foo(5)
11
}
12
232 Chapter14. AmbientDeclarations
ArkTSSpecification,Release1.2.0
#### 14.4.1 Ambient Indexer

Ambientindexerdeclarationsspecifytheindexingofaclassinstanceinanambientcontext. Thefeatureisprovided
forTypeScriptcompatibility:
Thesyntaxofambientindexerdeclarationispresentedbelow:
ambientIndexerDeclaration:
'readonly'? '[' identifier ':' indexType ']' returnType
;
indexType: 'number';
Thefollowingrestrictionapplies: Onlyoneambientindexerdeclarationisallowedinanambientclassdeclaration.
declare class C {
1
[index: number]: number
2
}
3
Note. Ambientindexerdeclarationissupportedinambientcontextsonly. IfwritteninArkTS,ambientclassimple-
mentationmustconformtoIndexableTypes.
#### 14.4.2 Ambient Call Signature

Ambientcallsignaturedeclarationsareusedtospecifycallabletypesinanambientcontext. Thefeatureisprovided
forTypeScriptcompatibility:
Thesyntaxofambientcallsignaturedeclarationispresentedbelow:
ambientCallSignatureDeclaration:
signature
;
declare class C {
1
(someArg: number): boolean
2
}
3
Note. Ambientclasssignaturedeclarationissupportedinambientcontextsonly. IfwritteninArkTS,ambientclass
implementationmustconformtoCallableTypeswith$_invokeMethod.
#### 14.4.3 Ambient Iterable

Ambientiterabledeclarationindicatesthataclassinstanceisiterableinanambientcontext. Thefeatureisprovided
forTypeScriptcompatibility:
Thesyntaxofambientiterabledeclarationispresentedbelow:
ambientIterableDeclaration:
'[Symbol.iterator]' '(' ')' returnType
;
14.4. AmbientClassDeclarations 233
ArkTSSpecification,Release1.2.0
Thefollowingrestrictionsapply:
• returnTypemustbeatypethatimplementsIteratorinterfacedefinedinStandardLibrary.
• Onlyoneambientiterabledeclarationisallowedinanambientclassdeclaration.
declare class C {
1
[Symbol.iterator] (): CIterator
2
}
3
Note. Ambientiterabledeclarationissupportedinambientcontextsonly. IfwritteninArkTS,ambientclassimple-
mentationmustconformtoIterableTypes.
### 14.5 Ambient Interface Declarations

Thesyntaxofambientinterfacedeclarationispresentedbelow:
ambientInterfaceDeclaration:
'interface' identifier typeParameters?
interfaceExtendsClause?
'{' ambientInterfaceMember* '}'
;
ambientInterfaceMember
: interfaceProperty
| ambientInterfaceMethodDeclaration
| ambientIndexerDeclaration
| ambientIterableDeclaration
;
ambientInterfaceMethodDeclaration:
'default'? identifier signature
;
Ambientinterfacecancontainadditionalmembersinthesamemannerasanambientclass(seeAmbientIndexer,and
AmbientIterable).
If aninterface methoddeclaration ismarked withthe keyword default, then anon-ambient interface mustcontain
thedefaultimplementationforthemethodasfollows:
declare interface I1 {
1
default foo (): void // method foo will have the default implementation
2
}
3
class C1 implements I1 {} // Class C1 is valid as foo() has the default implementation
4
5
interface I1 {
6
// If such interface is used as I1 it will be runtime error as there is
7
// no default implementation for foo()
8
foo (): void
9
}
10
11
(continuesonnextpage)
234 Chapter14. AmbientDeclarations
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
declare interface I2 {
12
foo (): void // method foo has no default implementation
13
}
14
class C2 implements I2 {} // Class C2 is invalid as foo() has no implementation
15
class C3 implements I2 { foo() {} } // Class C3 is valid as foo() has implementation
16
### 14.6 Ambient Namespace Declarations

Namespacesareusedtologicallygroupmultipleentities. ArkTSsupportsambientnamespacesforbetterTypeScript
compatibility. TypeScriptoftenusesambientnamespacestospecifytheplatformAPIorathird-partylibraryAPI.
Thesyntaxofambientnamespacedeclarationispresentedbelow:
ambientNamespaceDeclaration:
'namespace' identifier '{' ambientNamespaceElement* '}'
;
ambientNamespaceElement:
ambientNamespaceElementDeclaration | exportDirective
;
ambientNamespaceElementDeclaration:
'export'?
( ambientConstantDeclaration
| ambientFunctionDeclaration
| ambientClassDeclaration
| ambientInterfaceDeclaration
| ambientNamespaceDeclaration
| ambientAccessorDeclaration
| 'const'? enumDeclaration
| typeAlias
)
;
AnenumerationtypedeclarationcanbeprefixedwiththekeywordconstforTypeScriptcompatibility. Theprefixhas
noinfluenceonthedeclaredtype. Onlyexportedentitiescanbeaccessedoutsideanamespace.
Namespacescanbenested:
declare namespace A {
1
export namespace B {
2
export function foo(): void;
3
}
4
}
5
Anamespaceisnotanobjectbutmerelyascopeforentitiesthatcanbeaccessedbyusingqualifiednamesonly.
If an ambient namespace is imported from a module, then all ambient namespace declarations are accessible (see
Accessible)acrossalldeclarationsandtop-levelstatementsofthecurrentmodule.
14.6. AmbientNamespaceDeclarations 235
ArkTSSpecification,Release1.2.0
// File1.d.ets
1
export declare namespace A { // namespace itself must be exported
2
function foo(): void
3
type X = Array<number>
4
}
5
6
// File2.ets
7
import {A} from 'File1.d.ets'
8
9
10
A.foo() // Valid function call, as 'foo' is accessible for top-level statements
function foo () {
11
12
A.foo() // Valid function call, as 'foo' is accessible here as well
}
13
class C {
14
method () {
15
16
A.foo() // Valid function call, as 'foo' is accessible here too
let x: A.X = [] // Type A.X can be used
17
}
18
}
19
Acompile-timeerroroccursifanambientnamespacedeclarationcontainsanexportDirectivethatreferstoadeclaration
whichisnotapartofthenamespace.
export declare namespace A {
1
2
export {foo} // compile-time error: no 'foo' in namespace 'A'
}
3
function foo() {}
4
#### 14.6.1 Implementing Ambient Namespace Declaration

IfanambientnamespaceisimplementedinArkTS,anamespacewiththesamenamemustbedeclared(seeNamespace
Declarations)asthetop-leveldeclarationofamodule. Allnamespacenamesofanestednamespace(i.e. anamespace
embeddedintoanothernamespace)mustbethesameasinambientcontext.
236 Chapter14. AmbientDeclarations
CHAPTER
FIFTEEN
SEMANTIC RULES
ThisChaptercontainssemanticrulestobeusedthroughoutthisSpecificationdocument. Thedescriptionoftherules
ismoreorlessinformal. Somedetailsareomittedtosimplifytheunderstanding.
### 15.1 Semantic Essentials

Thesectiongivesabriefintroductiontothemajorsemantictermsandtheirusageinseveralcontexts.
#### 15.1.1 Type of Standalone Expression

Standaloneexpression(seeTypeofExpression)isanexpressionforwhichthereisnotargettypeinthecontextwhere
theexpressionisused.
Thetypeofastandaloneexpressionisdeterminedasfollows:
• IncaseofNumericLiterals,thetypeisthedefaulttypeofaliteral:
– TypeofIntegerLiteralsisintorlong;
– TypeofFloating-PointLiteralsisdoubleorfloat.
• IncaseofConstantExpressions,thetypeisinferredfromoperandtypesandoperations.
• In case of an Array Literal, the type is inferred from the elements (see Array Type Inference from Types of
Elements).
• Otherwise,acompile-timeerroroccurs. Specifically,acompile-timeerroroccursifanobjectliteralisusedasa
standaloneexpression.
Thesituationisrepresentedintheexamplebelow:
function foo() {
1
2
1 // type is 'int'
3
### 1.0 // type is 'number'

[1.0, 2.0] // type is number[]
4
[1, "aa"] // type is (int | string)
5
}
6
237
ArkTSSpecification,Release1.2.0
#### 15.1.2 Specifics of Assignment-like Contexts

Assignment-likecontext (seeAssignment-likeContexts)canbeconsideredasanassignment x = expr,wherexisa
left-hand-sideexpression,and exprisaright-hand-sideexpression. E.g.,thereisanimplicitassignmentof exprto
theformalparameter foointhecallfoo(expr),andimplicitassignmentstoelementsorpropertiesinArrayLiteral
andObjectLiteral.
Assignment-likecontextisspecificinthatthetypeofaleft-hand-sideexpressionisknown,butthetypeofaright-hand-
sideexpressionisnotnecessarilyknowninthecontextasfollows:
• Ifthetypeofaright-hand-sideexpressionisknownfromtheexpressionitself, thentheAssignability checkis
performedasintheexamplebelow:
function foo(x: string, y: string) {
1
x = y // ok, assignability is checked
2
}
3
• Otherwise,anattemptismadetoapplythetypeoftheleft-hand-sideexpressiontotheright-hand-sideexpression.
Acompile-timeerroroccursiftheattemptfailsasintheexamplebelow:
function foo(x: int, y: double[]) {
1
2
x = 1 // ok, type of '1' is inferred from type of 'x'
y = [1, 2] // ok, array literal is evaluated as [1.0, 2.0]
3
}
4
#### 15.1.3 Specifics of Variable Initialization Context

Ifthevariableoraconstantdeclaration(seeVariableandConstantDeclarations)hasanexplicittypeannotation,then
the same rules as for assignment-like contexts apply. Otherwise, there are two cases for let x = expr (see Type
InferencefromInitializer)asfollows:
• Thetypeoftheright-hand-sideexpressionisknownfromtheexpressionitself,thenthistypebecomesthetype
ofthevariableasintheexamplebelow:
function foo(x: int) {
1
2
let y = x // type of 'y' is 'int'
}
3
• Otherwise,thetypeof exprisevaluatedastypeofastandaloneexpressionasintheexamplebelow:
function foo() {
1
2
let x = 1 // x is of type 'int' (default type of '1')
3
let y = [1, 2] // x is of type 'number[]'
}
4
238 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
#### 15.1.4 Specifics of Numeric Operator Contexts

Thepostfixandprefixincrementanddecrementoperatorsevaluatebyteandshortoperandswithoutwidening.
Itisalsotrueforanassignmentoperator(consideringassignmentasabinaryoperator).
Forothernumericoperators,theoperandsofunaryandbinarynumericexpressionsarewidenedtoalargernumeric
type. Theminimumtypeisint. Noneofthoseoperatorsevaluatesvaluesoftypesbyteandshortwithoutwidening.
DetailsofspecificoperatorsarediscussedincorrespondingsectionsoftheSpecification.
#### 15.1.5 Specifics of String Operator Contexts

Ifoneoperandofthebinaryoperator‘+’isoftypestring,thenthestringconversionappliestoanothernon-string
operandtoconvertittostring(seeStringConcatenationandStringOperatorContexts).
#### 15.1.6 Other Contexts

Theonlysemanticruleforallothercontexts,andspecificallyforOverriding,istouseSubtyping.
#### 15.1.7 Specifics of Type Parameters

Ifthetypeofaleft-hand-sideexpressioninassignment-likecontextisatypeparameter,thenitprovidesnoadditional
informationfortypeinferenceevenwhereatypeparameterconstraintisset.
If the target type of an expression is a type parameter, then the type of the expression is inferred as the type of a
standaloneexpression.
Thesemanticsisrepresentedintheexamplebelow:
class C<T extends number> {
1
constructor (x: T) {}
2
}
3
4
new C(1) // compile-time error
5
Thetypeof‘1’intheexampleaboveisinferredasint(defaulttypeofanintegerliteral). Theexpressionisconsidered
new C<int>(1)andcausesacompile-timeerrorbecauseintisnotasubtypeofnumber(typeparameterconstraint).
Explicittypeargumentnew C<number>(1)mustbeusedtofixthecode.
15.1. SemanticEssentials 239
ArkTSSpecification,Release1.2.0
#### 15.1.8 Semantic Essentials Summary

Majorsemantictermsarelistedbelow:
• TypeofExpression;
• Assignment-likeContexts;
• TypeInferencefromInitializer;
• NumericOperatorContexts;
• StringOperatorContexts;
• Subtyping;
• Assignability;
• Overriding;
• Overloading;
• TypeInference.
### 15.2 Subtyping

SubtyperelationshipbetweentypesSand T,where Sisasubtypeof T(recordedasS<:T),meansthatanyobjectof
type S can be safely used in any context to replace an object of type T. The opposite relation (recorded as T:>S) is
calledsupertyperelationship. Eachtypeisitsownsubtypeandsupertype(S<:SandS:>S).
Bythedefinitionof S<:T,typeTbelongstothesetofsupertypesoftypeS.Thesetofsupertypesincludesalldirect
supertypes(discussedinsubsections),andalltheirrespectivesupertypes. Moreformallyspeaking,thesetisobtained
byreflexiveandtransitiveclosureoverthedirectsupertyperelation.
The terms subclass, subinterface, superclass, and superinterface are used in the following sections as synonyms for
subtypeandsupertypewhenconsideringnon-genericclasses,genericclasses,orinterfacetypes.
Ifarelationshipoftwotypesisnotdescribedinoneofthefollowingsections, thenthetypesarenotrelatedtoeach
other. Specifically,twoResizableArrayTypesandtwoTupleTypesarenotrelatedtoeachother,exceptwheretheyare
identical(seeTypeIdentity).
class Base {}
1
class Derived extends Base {}
2
3
function not_a_subtype (
4
ab: Array<Base>, ad: Array<Derived>,
5
tb: [Base, Base], td: [Derived, Derived],
6
) {
7
ab = ad // Compile-time error
8
tb = td // Compile-time error
9
}
10
240 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
#### 15.2.1 Subtyping for Non-Generic Classes and Interfaces

Sfornon-genericclassesandinterfacesisadirectsubclassorsubinterfaceof T(orof Objecttype)whenoneofthe
followingconditionsistrue:
• ClassSisadirectsubtypeofclassT(S<:T)if Tismentionedintheextendsclauseof S(seeClassExtension
Clause):
// Illustrating S<:T
1
class T {}
2
class S extends T {}
3
function foo(t: T) {}
4
5
// Using T
6
foo(new T)
7
8
// Using S (S<:T)
9
foo(new S)
10
• ClassSisadirectsubtypeofclassObject(S<:Object)if ShasnoClassExtensionClause:
// Illustrating S<:Object
1
class S {}
2
function foo(o: Object) {}
3
4
// Using Object
5
foo(new Object)
6
7
// Using S (S<:Object)
8
foo(new S)
9
• Class S is a direct subtype of interface T (S<:T) if T is mentioned in the implements clause of S (see Class
ImplementationClause):
// Illustrating S<:T
1
// S is class, T is interface
2
interface T {}
3
class S implements T {}
4
function foo(t: T) {}
5
let s: S = new S
6
7
// Using T
8
let t: T = s
9
foo(t)
10
11
// Using S (S<:T)
12
foo(s)
13
• InterfaceSisadirectsubtypeofinterfaceT(S<:T)if Tismentionedintheextendsclauseof S(seeSuperin-
terfacesandSubinterfaces):
// Illustrating S<:T
1
// S is interface, T is interface
2
interface T {}
3
interface S extends T {}
4
(continuesonnextpage)
15.2. Subtyping 241
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
function foo(t: T) {}
5
let t: T
6
let s: S
7
8
// Using T
9
class A implements T {}
10
t = new A
11
foo(t)
12
13
// Using S (S<:T)
14
class B implements S {}
15
s = new B
16
foo(s)
17
• Interface SisadirectsubtypeofclassObject(S<:Object)if Shasnoextendsclause(seeSuperinterfaces
andSubinterfaces).
// Illustrating subinterface of Object
1
interface S {}
2
function foo(o: Object) {}
3
4
// Using Object
5
foo(new Object)
6
7
// Using subinterface of Object
8
class A implements S {}
9
let s: S = new A;
10
foo(s)
11
#### 15.2.2 Subtyping for Generic Classes and Interfaces

AgenericclassorgenericinterfaceisdeclaredasC<F1,..., Fn >,wheren>0isadirectsubtypeofanothergeneric
classorinterfaceT,ifoneofthefollowingconditionsistrue:
• Tisadirectsuperclassof C<F1,..., Fn >mentionedintheextendsclauseof C:
// T<U, V> is direct superclass of C<U,V>
1
// T<U, V> >: C<U, V>
2
3
class T<U, V> {
4
foo(p: U|V): U|V { return p }
5
}
6
7
class C<U, V> extends T<U, V> {
8
bar(u: U): U { return u }
9
}
10
11
12
// OK, exact match
13
(continuesonnextpage)
242 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
let t: T<int, boolean> = new T<int, boolean>
14
let c: C<int, boolean> = new C<int, boolean>
15
16
17
// OK, assigning to direct superclass
18
t = new C<int, boolean>
19
20
// CTE, cannot assign to subclass
21
c = new T<int, boolean>
22
• Tisoneofdirectsuperinterfacesof C<F1,..., Fn >(seeSuperinterfacesandSubinterfaces):
// Interface I<U, V> is direct superinterface
1
// of J<U,V>, X<U, V>
2
3
interface I<U, V> {
4
foo(u: U): U;
5
bar(v: V): V;
6
}
7
8
// J<U, V> <: I<U, V>
9
// since J extebds I
10
interface J<U, V> extends I<U, V>
11
{
12
foo(u: U): U
13
bar(v: V): V
14
15
foo1(p: U|V): U|V
16
}
17
18
// X<U, V> <: I<U, V>
19
// since X implements I
20
class X<U, V> implements I<U,V> {
21
foo(u: U): U { return u }
22
bar(v: V): V { return v }
23
}
24
25
// Y<U,V> <: J<U, V> (directly)
26
// Also Y<U, V> <: I<U, V> (transitively)
27
class Y<U, V> implements J<U,V> {
28
foo(u: U): U { return u }
29
bar(v: V): V { return v }
30
31
foo1(p: U|V): U|V { return p }
32
}
33
34
let i: I<int, boolean>
35
let j: J<int, boolean>
36
let x = new X<int, boolean>
37
let y = new Y<int, boolean>
38
39
// OK, assigning to direct supertypes
40
(continuesonnextpage)
15.2. Subtyping 243
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
i = x
41
j = y
42
43
// OK, assigning subinterface (J<:I)
44
i = j
45
46
// CTE, cannot assign superinterface (I>:JJ
47
j = i
48
• TistypeObject(C<:Object)if C<F1 ,..., Fn >iseitheragenericclasstypewithnodirectsuperclasses,or
agenericinterfacetypewithnodirectsuperinterfaces:
// Object is direct superclass and for C<U,V>
1
// and direct superinrerface for I<U,V>
2
//
3
class C<U, V> {
4
foo(u: U): U { return u }
5
bar(v: V): V { return v }
6
}
7
interface I<U, V> {
8
foo(u: U): U { return u }
9
bar(v: V): V { return v }
10
}
11
12
let o: Object = new Object
13
let c: C<int, boolean> = new C<int, boolean>
14
let i: I<int, boolean>
15
16
// // example1 - C<U,V> <: Object
17
function example1(o: Object) {}
18
19
// OK, example(Object)
20
example1(o)
21
// OK, C<int, boolean> <: Object
22
example1(c)
23
24
// // example2 - I<U,V> <: Object
25
function example2(o: Object) {}
26
class D<U, V> implements I<U, V> {}
27
i = new D<int, boolean>
28
29
// OK, example2(Object)
30
example2(o)
31
// OK, I<int, boolean> <: Object
32
example2(i)
33
Thedirectsupertypeofatypeparameteristhetypespecifiedastheconstraintofthattypeparameter.
Iftypeparametersofagenericclassoraninterfacehaveavariancespecified(seeTypeParameterVariance),thenthe
subtypingforinstantiationsoftheclassorinterfaceisdeterminedinaccordancewiththevarianceoftheappropriate
typeparameter. Forexample,withgenericclassG<in T1,out T2>theG<S,T> <: G<U, V>whenS>:UandT<:V
Thefollowingcodeillustratesthis:
244 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
// Subtyping illustration for generic with parameter variance
1
2
// U1 <: U0
3
class U0 {}
4
class U1 extends U0 {}
5
6
// Generic with contravariant parameter
7
class E<in T> {}
8
9
let e0: E<U0> = new E<U1> // CTE, E<U0> is subtype of E<U1>
10
let e1: E<U1> = new E<U0> // OK, E<U1> is supertype for E<U0>
11
12
// Generic with covariant parameter
13
class F<out T> {}
14
15
let f0: F<U0> = new F<U1> // OK, F<U0> is supertype for F<U1>
16
let f1: F<U1> = new F<U0> // CTE, F<U1> is subtype of F<U0>
17
#### 15.2.3 Subtyping for Literal Types

Any string literal type (see String Literal Types) is subtype of type string. It affects overriding as shown in the
examplebelow:
class Base {
1
foo(p: "1"): string { return "42" }
2
}
3
class Derived extends Base {
4
override foo(p: string): "1" { return "1" }
5
}
6
// Type "1" <: string
7
8
let base: Base = new Derived
9
let result: string = base.foo("1")
10
/* Argument "1" (value) is compatible to type "1" and to type string in
11
the overridden method
12
Function result of type string accepts "1" (value) of literal type "1"
13
*/
14
Literal type null (see Literal Types) is a subtype and a supertype to itself. Similarly, literal type undefined is a
subtypeandasupertypetoitself.
15.2. Subtyping 245
ArkTSSpecification,Release1.2.0
#### 15.2.4 Subtyping for Union Types

AuniontypeUparticipatesinasubtypingrelationship(seeSubtyping)inthefollowingcases:
1. UniontypeU(U1| ... | Un )isasubtypeoftypeTifeachUi isasubtypeof T.
let s1: "1" | "2" = "1"
1
let s2: string = s1 // ok
2
3
let a: string | number | boolean = "abc"
4
let b: string | number = 42
5
a = b // OK
6
7
b = a // compile-time error, boolean is absent is 'b'
8
class Base {}
9
class Derived1 extends Base {}
10
class Derived2 extends Base {}
11
12
let x: Base = ...
13
let y: Derived1 | Derived2 = ...
14
15
x = y // OK, both Derived1 and Derived2 are subtypes of Base
16
y = x // compile-time error
17
18
let x: Base | string = ...
19
let y: Derived1 | string ...
20
x = y // OK, Derived1 is subtype of Base
21
y = x // compile-time error
22
2. TypeTisasubtypeofuniontypeU(U1| ... | Un )ifforsomeiTisasubtypeof Ui .
let u: number | string = 1 // ok
1
u = "aa" // ok
2
3
u = 1.0 // ok, 1.0 is of type 'number' (double)
4
u = 1 // compile-time error, type 'int' is not a subtype of 'number'
u = true // compile-time error
5
Note. Ifuniontypenormalizationproducesasingletype,thenthistypeisusedinsteadoftheinitialsetofuniontypes.
Thisconceptisrepresentedintheexamplebelow:
1
let u: "abc" | "cde" | string // type of 'u' is string
#### 15.2.5 Subtyping for Function Types

FunctiontypeFwithparametersFP1, ... , FPm andreturntypeFRisasubtypeoffunctiontypeSwithparameters
SP1, ... , SPn andreturntypeSRif allofthefollowingconditionsaremet:
• m≤n;
• Parametertypeof SPi foreachi≤misasubtypeofparametertypeof FPi (contravariance),andSPi is: -Rest
parameterif FPi isarestparameter;-Optionalparameterif FPi isanoptionalparameter.
• TypeFRisasubtypeof SR(covariance).
246 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
class Base {}
1
class Derived extends Base {}
2
3
function check(
4
bb: (p: Base) => Base,
5
bd: (p: Base) => Derived,
6
db: (p: Derived) => Base,
7
dd: (p: Derived) => Derived
8
) {
9
bb = bd
10
/* OK: identical parameter types, and covariant return type */
11
bb = dd
12
/* Compile-time error: parameter type are not contravariant */
13
db = bd
14
/* OK: contravariant parameter types, and covariant return type */
15
16
let f: (p: Base, n: number) => Base = bb
17
/* OK: subtype has less parameters */
18
19
let g: () => Base = bb
20
/* Compile-time error: less parameters than expected */
21
}
22
23
24
let foo: (x?: number, y?: string) => void = (): void => {} // OK: ``m <= n``
25
foo = (p?: number): void => {} // OK: ``m <= n``
foo = (p1?: number, p2?: string): void => {} // OK: Identical types
26
foo = (p: number): void => {}
27
// Compile-time error: 1st parameter in type is optional but mandatory in lambda
28
foo = (p1: number, p2?: string): void => {}
29
// Compile-time error: 1st parameter in type is optional but mandatory in lambda
30
#### 15.2.6 Subtyping for Fixed-Size Array Types

Subtypingforfixed-sizearraytypesisbasedonsubtypingoftheirelementtypes. Itisformallydefinedasfollows:
FixedSize<B> <: FixedSize<A>if B <: A.
Thesituationisrepresentedinthefollowingexample:
let x: FixedArray<number> = [1, 2, 3]
1
let y: FixedArray<Object> = x // ok, as number <: Object
2
x = y // compile-time error
3
SuchsubtypingallowsarrayassignmentsthatcanleadtoArrayStoreErroratruntimeifavalueofatypewhichis
not a subtype of an element type of one array is put into that array by using the subtyping of another array element
type. Typesafetyisensuredbyruntimechecksperformedbytheruntimesystemasrepresentedintheexamplebelow:
class C {}
1
class D extends C {}
2
3
(continuesonnextpage)
15.2. Subtyping 247
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
function foo (ca: FixedArray<C>) {
4
ca[0] = new C() // ArrayStoreError if ca refers to FixedArray<D>
5
}
6
7
let da: FixedArray<D> = [new D()]
8
9
10
foo(da) // leads to runtime error in 'foo'
#### 15.2.7 Subtyping for Intersection Types

IntersectiontypeIdefinedas(I1& ... | In )isasubtypeoftypeTif Ii isasubtypeof Tforsomei.
TypeTisasubtypeofintersectiontype(I1& ... | In )if TisasubtypeofeachIi .
#### 15.2.8 Subtyping for Difference Types

DifferencetypeA - Bisasubtypeof Tif Aisasubtypeof T.
TypeTisasubtypeofthedifferencetypeA - Bif Tisasubtypeof A,andnovaluebelongsbothtoTandB(i.e.,T &
B = never).
### 15.3 Type Identity

Identity relation between two types means that the types are indistinguishable. Identity relation is symmetric and
transitive. IdentityrelationfortypesAandBisdefinedasfollows:
• ArraytypesA=T1[]andB=Array<T2>areidenticalif T1andT2areidentical.
• TupletypesA=[T1 ,T2 ,...,Tn ]andB=[U1 ,U2 ,...,Um ]areidenticalonconditionthat:
– nisequaltom,i.e.,thetypeshavethesamenumberofelements;
– EveryT i isidenticaltoU i foranyiin1 .. n.
• UniontypesA=T1 |T2 |...|Tn andB=U1 |U2 |...|Um areidenticalonconditionthat:
– nisequaltom,i.e.,thetypeshavethesamenumberofelements;
– U i inUundergoesapermutationafterwhicheveryT i isidenticaltoU i foranyiin1 .. n.
• TypesAandBareidenticalif Aisasubtypeof B(A<:B),andBisatthesametimeasubtypeof A(A:>B).
Note. TypeAliasDeclarationcreatesnonewtypebutonlyanewnamefortheexistingtype. Analiasisindistinguishable
fromitsbasetype.
248 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
Note. IfagenericclassoraninterfacehasatypeparameterTwhileitsmethodhasitsowntypeparameterT,thenthe
twotypesaredifferentandunrelated.
class A<T> {
1
data: T
2
3
constructor (p: T) { this.data = p } // OK, as here 'T' is a class type parameter
method <T>(p: T) {
4
5
this.data = p // compile-time error as 'T' of the class is different from 'T' of the␣
method
˓→
}
6
}
7
### 15.4 Assignability

TypeT1 isassignabletotypeT2 if:
• T1 istypenever;
• T1 isidenticaltoT2 (seeTypeIdentity);
• T1 isasubtypeof T2 (seeSubtyping);or
• Implicitconversion(seeImplicitConversions)ispresentthatallowsconvertingavalueoftypeT1 totypeT2 .
Assignabilityrelationshipisasymmetric,i.e.,thatT1 isassignabletoT2 doesnotimplythatT2 isassignabletotypeT1 .
### 15.5 Invariance, Covariance and Contravariance

Variance is how subtyping between types relates to subtyping between derived types, including generic types (See
Generics),membersignaturesofgenerictypes(typeofparameters,returntype),andoverridingentities(SeeOverride-
CompatibleSignatures). Variancecanbeofthreekinds:
• Covariance,
• Contravariance,and
• Invariance.
Covariancemeansitispossibletouseatypewhichismorespecificthanoriginallyspecified.
Contravariancemeansitispossibletouseatypewhichismoregeneralthanoriginallyspecified.
Invariancemeansitisonlypossibletousetheoriginaltype,i.e.,thereisnosubtypingforderivedtypes.
Validandinvalidusagesofvariancearerepresentedintheexamplesbelow. IfclassBaseisdefinedasfollows:
class Base {
1
method_one(p: Base): Base {}
2
method_two(p: Derived): Base {}
3
method_three(p: Derived): Derived {}
4
}
5
15.4. Assignability 249
ArkTSSpecification,Release1.2.0
—thenthecodebelowisvalid:
class Derived extends Base {
1
// invariance: parameter type and return type are unchanged
2
override method_one(p: Base): Base {}
3
4
// covariance for the return type: Derived is a subtype of Base
5
override method_two(p: Derived): Derived {}
6
7
// contravariance for parameter types: Base is a supertype for Derived
8
override method_three(p: Base): Derived {}
9
}
10
Onthecontrary,thefollowingcodecausescompile-timeerrors:
class Derived extends Base {
1
2
// covariance for parameter types is prohibited
3
override method_one(p: Derived): Base {}
4
5
// contravariance for the return type is prohibited
6
override method_tree(p: Derived): Base {}
7
}
8
### 15.6 Compatibility of Call Arguments

Thefollowingsemanticchecksmustbeperformedtoargumentsfromthelefttotherightwhencheckingthevalidity
ofanyfunction,method,constructor,orlambdacall:
Step 1: All arguments in the form of spread expression (see Spread Expression) are to be linearized recursively to
ensurethatnospreadexpressionisleftatthecallsite.
Step2:Thefollowingchecksareperformedonallargumentsfromlefttoright,startingfromarg_pos=1andpar_pos
=1:
ifparameteratpositionpar_posisofnon-restform,then
ifT
arg_pos
<: T
par_pos
,thenincrementarg_posandpar_poselseacompile-timeerroroccurs,
exitStep2
else//parameterisofrestform(seeRestParameter)
ifparameterisofrest_array_form,then
ifT
arg_pos
<: T
rest_array_type
,thenincrementarg_poselseincrementpar_pos
else//parameterisofrest_tuple_form
forrest_tuple_posin1.. rest_tuple_types.countdo
ifT
arg_pos
<: T
rest_tuple_pos
,thenincrement arg_posandrest_tuple_poselse
ifrest_tuple_pos<rest_tuple_types.count,thenincrementrest_tuple_pos
elseacompile-timeerroroccurs,exitStep2
endincrementpar_pos
250 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
end
end
Checksarerepresentedintheexamplesbelow:
call (...[1, "str", true], ...[ ...123]) // Initial call form
1
2
call (1, "str", true, 123) // To be unfolded into the form with no spread expressions
3
4
5
6
function foo1 (p: Object) {}
7
8
foo1 (1) // Type of '1' must be assignable to 'Object'
// p becomes 1
9
10
function foo2 (...p: Object[]) {}
11
12
foo2 (1, "111") // Types of '1' and "111" must be assignable to 'Object'
// p becomes array [1, "111"]
13
14
function foo31 (...p: (number|string)[]) {}
15
foo31 (...[1, "111"]) // Type of array literal [1, "111"] must be assignable to␣
16
(number|string)[]
˓→
// p becomes array [1, "111"]
17
18
function foo32 (...p: [number, string]) {}
19
20
foo32 (...[1, "111"]) // Types of '1' and "111" must be assignable to 'number' and 'string
' accordingly
˓→
// p becomes tuple [1, "111"]
21
22
function foo4 (...p: number[]) {}
23
foo4 (1, ...[2, 3]) //
24
// p becomes array [1, 2, 3]
25
26
function foo5 (p1: number, ...p2: number[]) {}
27
foo5 (...[1, 2, 3]) //
28
// p1 becomes 1, p2 becomes array [2, 3]
29
### 15.7 Type Inference

ArkTS supports strong typing but allows not to burden a programmer with the task of specifying type annotations
everywhere. A smart compiler can infer types of some entities and expressions from the surrounding context. This
techniquecalledtypeinferenceallowskeepingtypesafetyandprogramcodereadability,doinglesstyping,andfocusing
onbusinesslogic. Typeinferenceisappliedbythecompilerinthefollowingcontexts:
• TypeInferenceforNumericLiterals;
• Variableandconstantdeclarations(seeTypeInferencefromInitializer);
• Implicitgenericinstantiations(seeImplicitGenericInstantiations);
• Function,methodorlambdareturntype(seeReturnTypeInference);
15.7. TypeInference 251
ArkTSSpecification,Release1.2.0
• Lambdaexpressionparametertype(seeLambdaSignature);
• Arrayliteraltypeinference(seeArrayLiteralTypeInferencefromContext,andArrayTypeInferencefromTypes
ofElements);
• Objectliteraltypeinference(seeObjectLiteral);
• Smarttypes(seeSmartTypes).
#### 15.7.1 Type Inference for Numeric Literals

ThetypeofexpressionofanumerictypeforConstantExpressionsisfirstevaluatedfromtheexpressionasfollows:
• Typeofanintegerliteralisthedefaulttypeoftheliteral: intorlong(seeIntegerLiterals);
• Typeofafloating-pointliteralisthedefaulttypeoftheliteral: doubleorfloat(seeFloating-PointLiterals);
• Typeofanamedconstantisspecifiedintheconstantdeclaration;
• Resulttypeofanoperatorisevaluatedaccordingtotherulesoftheoperator;
• TypeofaCastExpressionisspecifiedintheexpressiontargettype.
Theevaluatednumericresulttypecanbeinferredtoanumerictargettypefromthecontextonconditionthat:
1. Lastexecutedoperatorintheexpressionisnotacastoperatoras;
2. Targettypeisanumerictypelargerthentheevaluatedresulttype;or
3. Theevaluatedresulttypeisanintegertype,thetargettypeisasmallerintegertypewiththevalueoftheexpression
fittingintoitsrange;or
4. Thetargettypeisfloat,theevaluatedresulttypeisdoubleandthevalueoftheexpressionfitsintotherange
oftypefloat.
Acompile-timeerroroccursifthecontextisauniontype,andtheevaluatedvaluecanbetreatedasvalueofseveralof
unioncomponenttypes.
Validandinvalidnarrowingisrepresentedintheexamplesbelow:
let b: byte = 127 // ok, int -> byte narrowing
1
b = 64 + 63 // ok, int -> byte narrowing
2
b = 128 // compile-time-error, value is out of range
3
b = 1.0 // compile-time-error, floating-point value cannot be narrowed
4
5
b = 1 as short // // compile-time-error, cast expression fixes 'short' type
6
let s: short = 32768 // compile-time-error, value is out of range
7
8
let u: byte | int = 1 // compile-time error, ambiguity
9
252 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
#### 15.7.2 Smart Types

Dataentitieslikelocalvariables(seeVariableandConstantDeclarations)andparameters(seeParameterList),ifnot
capturedinalambdabodyandmodifiedbythelambdacode,aresubjectedtosmarttyping.
Everydataentityhasastatictype,whichisspecifiedexplicitlyorinferredatthepointofdeclaration. Thistypedefines
thesetofoperationsthatcanbeappliedtotheentity(namely,whatmethodscanbecalled,andwhatotherentitiescan
beaccessediftheentityactsasareceiveroftheoperation):
let a = new Object
1
2
a.toString() // entity 'a' has method toString()
Ifanentityisclasstype(seeClasses),interfacetype(seeInterfaces),oruniontype(seeUnionTypes),thenthecompiler
cannarrow(smartcast)astatictypetoamoreprecisetype(smarttype),andallowoperationsthatarespecifictothe
typesonarrowed:
function boo() {
1
let a: number | string = 42
2
3
a++ /* Smart type of 'a' is number and number-specific
operations are type-safe */
4
}
5
6
class Base {}
7
class Derived extends Base { method () {} }
8
function goo() {
9
let b: Base = new Derived
10
11
b.method () /* Smart type of 'b' is Derived and Derived-specific
operations can be applied in type-safe way */
12
}
13
Other examples are explicit calls to instanceof (see InstanceOf Expression) or checks against null (see Equality
Expressions)aspartsof ifstatements(seeifStatements)orternaryconditionalexpressions(seeTernaryConditional
Expressions):
function foo (b: Base, d: Derived|null) {
1
if (b instanceof Derived) {
2
b.method()
3
}
4
if (d != null) {
5
d.method()
6
}
7
}
8
Inlikecases,asmartcompilerrequiresnoadditionalchecksorcasts(seeCastExpression)todeduceasmarttypeof
anentity.
Overloading(seeOverloadDeclarations)cancausetrickysituationswhenasmarttyperesultsincallinganentitythat
suitsthesmarttyperatherthanadeclaredtypeofanargument(seeOverloadResolution):
class Base {b = 1}
1
class Derived extends Base{d = 2}
2
3
function fooBase (p: Base) {}
4
function fooDerived (p: Derived) {}
5
6
(continuesonnextpage)
15.7. TypeInference 253
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
overload foo { fooDerived, fooBase }
7
8
function too() {
9
let a: Base = new Base
10
foo (a) // fooBase will be called
11
let b: Base = new Derived
12
13
foo (b) // as smart type of 'b' is Derived, fooDerived will be called
}
14
Particularcasessupportedbythecompileraredeterminedbythecompilerimplementation.
### 15.8 Overriding

Methodoverridingisthelanguagefeaturecloselyconnectedwithinheritance. Itallowsasubclassorasubinterfaceto
offeraspecificimplementationofamethodalreadydefinedinitssupertypeoptionallywithmodifiedsignature.
Theactualmethodtobecalledisdeterminedatruntimebasedonobjecttype. Thus,overridingisrelatedtoruntime
polymorphism.
ArkTSusestheoverride-compatibilityruletocheckthecorrectnessofoverriding. Theoverridingiscorrectifmethod
signatureinasubtype(subclassorsubinterface)isoverride-compatiblewiththemethoddefinedinasupertype(see
Override-CompatibleSignatures).
AnimplementationisforcedtoMakeaBridgeMethodforOverridingMethod insomecasesofmethodoverriding.
#### 15.8.1 Overriding in Classes

Note. Onlyaccessible(seeAccessible)methodsaresubjectedtooverriding. Thesameruleappliestoaccessorsincase
ofoverriding.
Anoverridingmembercankeeporextendanaccessmodifier(seeAccessModifiers)ofamemberthatisinheritedor
implemented. Otherwise,acompile-timeerroroccurs.
Acompile-timeerroroccursifanattemptismadetodothefollowing:
• Overrideaprivatemethodofasuperclass;or
• Declareamethodwiththesamenameasthatofaprivatemethodwithdefaultimplementationfromanysuper-
interface.
class Base {
1
public public_member() {}
2
protected protected_member() {}
3
private private_member() {}
4
}
5
6
interface Interface {
7
(continuesonnextpage)
254 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
public_member() // All members are public in interfaces
8
private private_member() {} // Except private methods with default implementation
9
}
10
11
class Derived extends Base implements Interface {
12
public override public_member() {}
13
// Public member can be overridden and/or implemented by the public one
14
public override protected_member() {}
15
// Protected member can be overridden by the protected or public one
16
override private_member() {}
17
// A compile-time error occurs if an attempt is made to override private member
18
// or implement the private methods with default implementation
19
}
20
Thetablebelowrepresentssemanticrulesthatapplyinvariouscontexts:
Context SemanticCheck
An instance method is defined in a subclass with the If signatures are override-compatible (see Override-
samenameastheinstancemethod inasuperclass. Compatible Signatures), then overriding is used. Oth-
erwise,acompile-timeerroroccurs.
class Base {
1
method_1() {}
2
method_2(p: number) {}
3
}
4
class Derived extends Base {
5
override method_1() {} // overriding
6
method_2(p: string) {} // compile-time error
7
}
8
Aconstructorisdefinedinasubclass. All base class constructors are available for call in all
derived class constructors via super call (see Explicit
ConstructorCall).
class Base {
1
constructor(p: number) {}
2
}
3
class Derived extends Base {
4
constructor(p: string) {
5
super(5)
6
}
7
}
8
15.8. Overriding 255
ArkTSSpecification,Release1.2.0
#### 15.8.2 Overriding and Overloading in Interfaces

Context SemanticCheck
A method is defined in a subinterface with the same If signatures are override-compatible (see Override-
nameasthemethodinthesuperinterface. Compatible Signatures), then overriding is used. Oth-
erwise,acompile-timeerroroccurs.
A method is defined in a subinterface with the same Acompile-timeerroroccurs.
nameastheprivatemethodinthesuperinterface.
interface Base {
1
method_1()
2
method_2(p: number)
3
private foo() {} // private method with implementation body
4
}
5
interface Derived extends Base {
6
method_1() // overriding
7
method_2(p: string) // compile-time error: non-compatible signature
8
foo(p: number): void // compile-time error: the same name as private method
9
}
10
Twoormoremethodswiththesamenamearedefinedin TBDisused.
thesameinterface.
interface anInterface {
1
instance_method() // 1st signature
2
instance_method(p: number) // 2nd signature
3
}
4
#### 15.8.3 Override-Compatible Signatures

IftherearetwoclassesBaseandDerived,andclassDerivedoverridesthemethodfoo()of Base,thenfoo()in
BasehassignatureS1 <V1, ... Vk >(U1, ..., Un ):Un+1 ,andfoo()inDerivedhassignatureS2 <W1, ... Wl >
(T1, ..., Tm ):Tm+1 asintheexamplebelow:
class Base {
1
foo <V1, ... Vk> (p1: U1, ... pn: Un): Un+1
2
}
3
class Derived extends Base {
4
override foo <W1, ... Wl> (p1: T1, ... pm: Tm): Tm+1
5
}
6
ThesignatureS2 isoverride-compatiblewithS1 onlyif allofthefollowingconditionsaremet:
1. Numberofparametersofbothmethodsisthesame,i.e.,n = m.
2. EachparametertypeTi isasupertypeof Ui foriin1..n(contravariance).
256 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
3. IfreturntypeTm+1 isthis,thenUn+1 isthis,oranyofsuperinterfacesorsuperclassofthecurrenttype. Other-
wise,returntypeTm+1 isasubtypeof Un+1 (covariance).
4. Numberoftypeparametersofeithermethodisthesame,i.e.,k = l.
5. Constraintsof W1 ,... Wl aretobecontravariant(seeInvariance,CovarianceandContravariance)totheappro-
priateconstraintsof V1 ,... Vk .
Thefollowingruleappliestogenerics:
• Derivedclassmusthavetypeparameterconstraintstobesubtype(seeSubtyping)oftherespectivetypeparameter
constraintinthebasetype;
• Otherwise,acompile-timeerroroccurs.
class Base {}
1
class Derived extends Base {}
2
class A1 <CovariantTypeParameter extends Base> {}
3
class B1 <CovariantTypeParameter extends Derived> extends A1<CovariantTypeParameter> {}
4
// OK, derived class may have type compatible constraint of type parameters
5
6
class A2 <ContravariantTypeParameter extends Derived> {}
7
class B2 <ContravariantTypeParameter extends Base> extends A2<ContravariantTypeParameter>
8
{}
˓→
// Compile-time error, derived class cannot have non-compatible constraints of type␣
9
parameters
˓→
Thesemanticsisrepresentedintheexamplesbelow:
1. Class/InterfaceTypes
interface Base {
1
param(p: Derived): void
2
ret(): Base
3
}
4
5
interface Derived extends Base {
6
param(p: Base): void // Contravariant parameter
7
ret(): Derived // Covariant return type
8
}
9
2. FunctionTypes
interface Base {
1
param(p: (q: Base)=>Derived): void
2
ret(): (q: Derived)=> Base
3
}
4
5
interface Derived extends Base {
6
param(p: (q: Derived)=>Base): void // Covariant parameter type, contravariant␣
7
return type
˓→
ret(): (q: Base)=> Derived // Contravariant parameter type, covariant␣
8
return type
˓→
}
9
3. UnionTypes
15.8. Overriding 257
ArkTSSpecification,Release1.2.0
interface BaseSuperType {}
1
interface Base extends BaseSuperType {
2
// Overriding for parameters
3
param<T extends Derived, U extends Base>(p: T | U): void
4
5
// Overriding for return type
6
ret<T extends Derived, U extends Base>(): T | U
7
}
8
9
interface Derived extends Base {
10
// Overriding kinds for parameters, Derived <: Base
11
param<T extends Base, U extends Object>(
12
p: Base | BaseSuperType // contravariant parameter type: Derived | Base <: Base␣
13
| BaseSuperType
˓→
): void
14
// Overriding kinds for return type
15
ret<T extends Base, U extends BaseSuperType>(): T | U
16
}
17
4. TypeParameterConstraint
interface Base {
1
param<T extends Derived>(p: T): void
2
ret<T extends Derived>(): T
3
}
4
5
interface Derived extends Base {
6
param<T extends Base>(p: T): void // Contravariance for constraints of type␣
7
parameters
˓→
ret<T extends Base>(): T // Contravariance for constraints of the␣
8
return type
˓→
}
9
OverridecompatibilitywithObjectisrepresentedintheexamplebelow:
interface Base {
1
kinds_of_parameters<T extends Derived, U extends Base>( // It represents all␣
2
possible kinds of parameter type
˓→
p01: Derived,
3
p02: (q: Base)=>Derived,
4
p03: number,
5
p04: T | U,
6
p05: E1,
7
p06: Base[],
8
p07: [Base, Base]
9
): void
10
kinds_of_return_type(): Object // It can be overridden by all subtypes of Object
11
}
12
interface Derived extends Base {
13
kinds_of_parameters( // Object is a supertype for all class types
14
p1: Object,
15
p2: Object,
16
p3: Object,
17
(continuesonnextpage)
258 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
p4: Object,
18
p5: Object,
19
p6: Object,
20
p7: Object
21
): void
22
}
23
24
interface Derived1 extends Base {
25
kinds_of_return_type(): Base // Valid overriding
26
}
27
interface Derived2 extends Base {
28
kinds_of_return_type(): (q: Derived)=> Base // Valid overriding
29
}
30
interface Derived3 extends Base {
31
kinds_of_return_type(): number // Valid overriding
32
}
33
interface Derived4 extends Base {
34
kinds_of_return_type(): number | string // Valid overriding
35
}
36
interface Derived5 extends Base {
37
kinds_of_return_type(): E1 // Valid overriding
38
}
39
interface Derived6 extends Base {
40
kinds_of_return_type(): Base[] // Valid overriding
41
}
42
interface Derived7 extends Base {
43
kinds_of_return_type(): [Base, Base] // Valid overriding
44
}
45
### 15.9 Overloading

Overloadingisthelanguagefeaturethatallowstousethesamenametocallseveralfunctions,ormethods,orconstruc-
torswithdifferentsignatures.
Theactualfunction,method,orconstructortobecalledisdeterminedatcompiletime. Thus,overloadingiscompile-
timepolymorphismbyname.
ArkTSsupportsthefollowingtwooverloadingmechanisms:
• ConventionaloverloadingTBD;and
• Innovativemanagedoverloading(seeOverloadDeclarations).
Overloadresolutionisusedtoselectoneentitytocallfromasetofcandidatesifthenametocallreferstoanoverload
declaration(seeOverloadResolution).
Bothmechanismsofresolutionusethefirst-matchtextualordertostreamlinetheresolutionprocess.
TBD:Acompile-timewarningisissuediftheorderofentitiesinanoverloaddeclarationimpliesthatsomeoverloaded
entitiescanneverbeselectedforacall.
15.9. Overloading 259
ArkTSSpecification,Release1.2.0
function f1 (p: number) {}
1
function f2 (p: string) {}
2
function f3 (p: number|string) {}
3
overload foo {f1, f2, f3} // f3 will never be called as foo()
4
5
foo (5) // f1() is called
6
foo ("5") // f2() is called
7
#### 15.9.1 Overload Resolution

Overloaddeclarationdefinesanorderedsetofentities,andthefirstentityfromthissetthatisaccessibleandhasan
appropriate signature is used to call at the call site. This approach is called managed overloading because the first-
matchalgorithmprovidesfullcontrolforadevelopertoselectaspecificentitytocall. Thisdevelopercontrolovercalls
isrepresentedinthefollowingexample:
function max2i(a: int, b: int): int
1
return a > b ? a : b
2
}
3
function max2d(a: double, b: double): double {
4
return a > b ? a : b
5
}
6
function maxN(...a: double[]): double {
7
8
// returns max element in array 'a'
}
9
overload max {max2i, max2d, maxN}
10
11
let i = 1
12
let j = 2
13
let pi = 3.14
14
15
max(i, j) // max2i is used
16
max(i, pi) // max2d is used
17
max(i, pi, 4) // maxN is used
18
max(1) // maxN is used
19
max(false, true) // compile-time error, no appropriate signature
20
Overloadresolutionforaninstancemethodoverload(seeClassMethodOverloadDeclarations)alwaysusesthetype
oftheobjectreferenceknownatcompiletime. Itcanbeeitherthetypeusedinadeclaration,orasmarttype(seeSmart
Types)asrepresentedintheexamplebelow:
class A {
1
foo1(x: A) { console.log("A.foo") }
2
overload foo {foo1}
3
}
4
class B extends A {
5
foo2(x: B) { console.log("B.foo") }
6
overload foo {foo2, foo1}
7
}
8
9
(continuesonnextpage)
260 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
function test(a: A) {
10
11
a.foo(new B()) // 'foo1' is called as overload from 'A' is used
}
12
13
test(new B()) // output: A.foo
14
15
let b = new B()
16
17
b.foo(b) // output: B.foo, as overload from 'B' is used
### 15.10 Type Erasure

Typeerasureisthecompilationtechniquewhichprovidesaspecialhandlingofcertainlanguagetypes,primarilyGener-
ics,whenappliedtothesemanticsofthefollowingexpressions:
• InstanceOfExpression;
• CastExpression.
As a result, special types must be used for the execution of such expressions. Certain types in such expressions are
handledastheircorrespondingeffectivetypes,whiletheeffectivetypeisdefinedastypemapping. Theeffectivetype
ofaspecifictypeTisalwaysasupertypeof T.Asaresult,therelationshipofanoriginaltypeandaneffectivetypecan
havethefollowingtwokinds:
• Effectivetypeof TisidenticaltoT,andtypeerasurehasnoeffect. So,typeTisretained.
• Ifeffectivetypeof TisnotidenticaltoT,thenthetypeTisconsideredaffectedbytypeerasure,i.e.,erased.
Inaddition,accessingavalueoftypeT,particularlybyFieldAccessExpression,MethodCallExpression,orFunction
CallExpression,cancauseClassCastErrorthrowniftypeTandthetargettypearebothaffectedbytypeerasure,
andthevalueisproducedbyaCastExpression.
class A<T> {
1
field?: T
2
3
test(value: Object) {
4
return value instanceof T // CTE, T is erased
5
}
6
7
cast(value: Object) {
8
return value as T // OK, but check is done during execution
9
}
10
}
11
12
function castToA(p: Object) {
13
p instanceof A<number> // CTE, A<number> is erased
14
15
return p as A<number> // OK, but check is performed against type A, but not A<number>
16
}
17
Typemappingdeterminestheeffectivetypesasfollows:
15.10. TypeErasure 261
ArkTSSpecification,Release1.2.0
• TypeParameterConstraintforTypeParameters.
• Instantiationofthesamegenerictype(seeExplicitGenericInstantiations)forgenerictypes(seeGenerics),with
itstypeargumentsselectedinaccordancewithTypeParameterVarianceasoutlinedbelow:
– Covarianttypeparametersareinstantiatedwiththeconstrainttype;
– Contravarianttypeparametersareinstantiatedwiththetypenever;
– Invarianttypeparametersareinstantiatedwithnotypeargument,i.e.,Array<T>isinstantiatedasArray<>.
• Union type constructed from the effective types of types T1 | T2 ... Tn within the original union type for
UnionTypesintheformT1 | T2 ... Tn.
• SameforArrayTypesintheformT[]asforgenerictypeArray<T>.
• Instantiation of FixedArray for FixedArray<T> instantiations, with the effective type of type argument T
preserved.
• InstantiationofaninternalgenericfunctiontypewithrespecttothenumberofparametertypesnforFunction
Typesintheform(P1, P2 ..., Pn) => R.ParametertypesP1, P2 ... PnareinstantiatedwithAny,and
thereturntypeRisinstantiatedwithtypenever.
• InstantiationofaninternalgenerictupletypewithrespecttothenumberofelementtypesnforTupleTypesin
theform[T1, T2 ..., Tn].
• StringforStringLiteralTypes.
• Enumerationbasetypeofthesameconstenumtypeforconstenumtypes(seeEnumerations).
• Otherwise,theoriginaltypeispreserved.
### 15.11 Static Initialization

Staticinitializationisaroutineperformedonceforeachclass(seeClasses),namespace(seeNamespaceDeclarations),
ormodule(seeModulesandNamespaces).
Staticinitializationexecutioninvolvestheexecutionofthefollowing:
• Initializersofvariablesorstaticfields;
• Top-levelstatements;
• Codeinsideastaticblock.
Staticinitializationisperformedbeforethefirstexecutionofoneofthefollowingoperations:
• Invocationofastaticmethodorfunctionofanentityscope;
• Accesstoastaticfieldorvariableofanentityscope;
• Instantiationofanentitythatisaninterfaceorclass;
• Staticinitializationofadirectsubclassofanentitythatisaclass.
Note. None of the operations above invokes a static initialization recursively if the static initialization of the same
entityisnotcomplete.
Note. Fornamespaces,thecodeinastaticblockisexecutedonlywhennamespacemembersareusedintheprogram
(anexampleisprovidedinNamespaceDeclarations).
262 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
Ifstaticinitializationroutineexecutionisterminatedduetoanexceptionthrown,thentheinitializationisnotcomplete.
Repeatinganattempttoexecuteastaticinitializationproducesanexceptionagain.
Staticinitializationroutineinvocationofaconcurrentexecution(seeCoroutines(Experimental))involvessynchroniza-
tionofallcoroutinesthattrytoinvokeit. Thesynchronizationistoensurethattheinitializationisperformedonlyonce,
andtheoperationsthatrequirethestaticinitializationtobeperformedareexecutedaftertheinitializationcompletes.
If static initialization routines of two concurrently initialized classes are circularly dependent, then a deadlock can
occur.
#### 15.11.1 Static Initialization Safety

Acompile-timeerroroccursifanamedreferencereferstoanotyetinitializedentity,includingoneofthefollowing:
• Variable(seeVariableandConstantDeclarations)ofamoduleornamespace(seeNamespaceDeclarations);
• Staticfieldofaclass(seeStaticandInstanceFields).
Ifdetectinganaccesstoanotyetinitializedentityisnotpossible,thenruntimeevaluationisperformedasfollows:
• Defaultvalueisproducedifthetypeofanentityhasadefaultvalue;
• Otherwise,NullPointerErroristhrown.
### 15.12 Dispatch

Asaresultofassignment(seeAssignment)toavariableorcall(seeMethodCallExpressionorFunctionCallExpres-
sion),theactualruntimetypeofaparameterofclassorinterfacecanbecomedifferentfromthetypeexplicitlyspecified
orinferredatthepointofdeclaration.
Inthissituationmethodcallsaredispatchedduringprogramexecutionbasedontheiractualtype.
Thismechanismiscalleddynamicdispatch. DynamicdispatchisusedinOOPlanguagestoprovidegreaterflexibility
and the required level of abstraction. Unlike static dispatch where the particular method to be called is known at
compile time, dynamic dispatch requires additional action during program code execution. Compilation tools can
optimizedynamictostaticdispatch.
### 15.13 Compatibility Features

Some features are added to ArkTS in order to support smooth TypeScript compatibility. Using these features while
doingtheArkTSprogrammingisnotrecommendedinmostcases.
15.12. Dispatch 263
ArkTSSpecification,Release1.2.0
#### 15.13.1 Extended Conditional Expressions

ArkTSprovidesextendedsemanticsforconditionalexpressionstoensurebetterTypeScriptalignment. Itaffectsthe
semanticsofthefollowing:
• Ternary conditional expressions (see Ternary Conditional Expressions, Conditional-And Expression,
Conditional-OrExpression,andLogicalComplement);
• whileanddostatements(seewhileStatementsanddoStatements);
• forstatements(seeforStatements);
• ifstatements(seeifStatements).
Note. TheextendedsemanticsistobedeprecatedinoneofthefutureversionsofArkTS.
Theextendedsemanticsapproachisbasedontheconceptoftruthinessthatextendsthebooleanlogictooperandsof
non-booleantypes.
Dependingonthekindofavalidexpression’stype,thevalueofthevalidexpressioncanbehandledastrueorfalse
asdescribedinthetablebelow:
ValueTypeKind Whenfalse Whentrue ArkTSCodeExampleto
Check
string emptystring non-emptystring s.length == 0
boolean false true x
enum enum constant handled as enum constant handled as x.valueOf()
false true
number(double/float) 0orNaN anyothernumber n != 0 && !isNaN(n)
anyintegertype == 0 != 0 i != 0
bigint == 0n != 0n i != 0n
nullorundefined always never x != nullor
x != undefined
Uniontypes When value is false ac- When value is true ac- x != nullor
cordingtothiscolumn cordingtothiscolumn x != undefined for
union types with nullish
types
AnyothernonNullishtype never always new SomeType != null
Extended semantics of Conditional-And Expression and Conditional-Or Expression affects the resultant type of ex-
pressionsasfollows:
• Typeofconditional-andexpressionA && BequalsthetypeofBiftheresultofAishandledastrue. Otherwise,
theexpressiontypeequalsthetypeof A.
• Typeofconditional-orexpressionA || BequalsthetypeofBiftheresultofAishandledasfalse. Otherwise,
theexpressiontypeequalsthetypeof A.
The way this approach works in practice is represented in the example below. Any nonzero number is handled as
true. Theloopcontinuesuntilitbecomeszerothatishandledasfalse:
for (let i = 10; i; i--) {
1
console.log (i)
2
}
3
/* And the output will be
4
10
5
9
6
(continuesonnextpage)
264 Chapter15. SemanticRules
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
8
7
7
8
6
9
5
10
4
11
3
12
2
13
1
14
*/
15
15.13. CompatibilityFeatures 265
ArkTSSpecification,Release1.2.0
266 Chapter15. SemanticRules
CHAPTER
SIXTEEN
CONCURRENCY
### 16.1 Introductory Note

Mostmodernhardwarehasmultiplecores. Toachievemaximumperformance,thesoftwaremustbecapableofusing
more than one core in some scenarios (e.g., multimedia processing, data analysis, simulation, modelling, databases
etc.).
ProvidingsupporttoanumberofasynchronousAPIsatdifferentlevelsisalsocrucial.
### 16.2 Concurrency Subsystem Overview

#### 16.2.1 Major Concurrency Features

ArkTShasAPIsforasynchronousprogrammingthatenablestaskstobesuspendedandresumedlater, andsupports
coroutines that can run in parallel (implicitly or explicitly). Since the ArkTS coroutines share memory, a developer
mustbeawareaboutthepossibleassociatedissues,anduseappropriatefunctionalitytoguaranteethreadsafety.
ArkTSenablesbothasynchronousprogrammingandparallel-runcoroutines,andprovidesmachineryfortrustworthy
concurrentprogramsbyprovidingthefollowing:
1. Asynchronousfeaturesasync/await/Promise;
2. Coroutines(experimental)inStandardLibrary;
3. StructuredconcurrencyinStandardLibrary(TaskPoolAPI);
4. Synchronizationprimitivesand“thread”-safecontainersinStandardLibrary.
267
ArkTSSpecification,Release1.2.0
### 16.3 Asynchronous API

#### 16.3.1 Async Functions

Asyncfunctionsarecoroutines(i.e.,functionswhichcanbesuspendedandresumedlater)thatcanbecalledasregular
functions. Acompile-timeerroroccursif:
• Asyncfunctioniscalledinastaticinitializer,includingmodulescope;
• Asyncfunctionhasanabstractoranativemodifier;
• ReturntypeofanasyncfunctionisotherthanPromise<T>.
TypePromise<T>isalibrarytypediscussedindetailintheArkTSConcurrencySpecification.
The returning values of both type Promise<T> and type T are allowed inside the async function body (see Return
TypeInference).
Using return statement without an expression is allowed if the return type is Promise<void>. No-argument return
statementcanbeaddedimplicitlyasthelaststatementofthefunctionbodyifthereisnoexplicitreturnstatementina
functionwiththereturnPromise<void>.
Note. UsingtypePromise<void>isnotrecommendedasthistypeissupportedforthesakeofbackwardTypeScript
compatibilityonly.
#### 16.3.2 Async Lambdas

Alamdbawiththemodifier async(seeLambdaExpressions)isanimplicitcoroutinethatcanbecalledasaregular
lambda.
AsynclambdasfollowthesamerulesasAsyncFunctions.
#### 16.3.3 Async Methods

A class method with the modifier async (see Method Declarations) is an implicit coroutine that can be called as a
regularmethod.
AsyncmethodsfollowthesamerulesasAsyncFunctions.
#### 16.3.4 await

Thesyntaxofawaitexpressionispresentedbelow:
awaitExpression:
'await' expression
;
268 Chapter16. Concurrency
ArkTSSpecification,Release1.2.0
TheexpressionisasubtypeofPromise. IfexpressionisPromise<T>,thentypeofawaitExpressionisAwaited<T>.
awaitisusedtowaitforPromise
If Promisenotresolved,thenthecurrentcoroutineissuspendeduntilitisresolved.
IfPromiseisrejected,thenthereasonoftherejectionisthrown.
Usingawaitoutsideofasyncfunctionsisforbidden.
#### 16.3.5 Promise

ThePromise objectisintroducedtosupportasynchronousAPI.Itistheobjectthatrepresentsaproxyfortheresultof
anasynchronousoperation. ThesemanticsofPromiseissimilartothesemanticsofPromiseinJavaScript/TypeScript
ifitisusedinthecontextofasinglecoroutine.
Promise object represents the values returned by the call of an async function. Promise object can be used
withoutanyqualificationasitisdefinedintheStandardLibrary.
ThePromiselifetimeisnotlimitedtothelifetimeoftherootcoroutineasitiscreated.
Promiseisnotingeneraldesignedtobeusedconcurrentlyandsimultaneouslyfrommultiplecoroutines. However,it
issafetodothefollowing:
• PassPromisefromonecoroutinetoanother,andavoidusingitagainintheoriginalcoroutine.
• PassPromisefromonecoroutinetoanother,useitinbothcoroutines,andcallthenonlyinonecoroutine.
• PassPromisefromonecoroutinetoanother, useitinbothcoroutines, andcall theninbothcoroutines. The
useristoprovidecustomsynchronizationtoguaranteethatthenisnotcalledsimultaneouslyforthisPromise.
Themethodsareusedasfollows:
• thentakestwoarguments. Thefirstargumentisthecallbackusedifthepromiseisfulfilled. Thesecondargument
isusedifitisrejected,andreturnsPromise<U>.
• If then is called from the same parent coroutine several times, then the order of then is the same if called
inJavaScript/TypeScript. Thecallbackiscalledonthecoroutinewhenthencalled,andif Promiseispassed
from one coroutine to another and called then in both, then they are called in different coroutines (possibly
concurrently). Thedevelopermustconsiderapossibledatarace,andtakeappropriatecare.
Promise<U>::then<U, E = never>(onFulfilled: ((value: T) => U|PromiseLike<U>␣
throws)|undefined, onRejected: ((error: Any) => E|PromiseLike<E> throws)|undefined):␣
˓→
Promise<Awaited<U|E>>
˓→
• catchtakesoneargument(thecallbackcalledafterpromiseisrejected)andreturnsPromise<Awaited<U|T>>
Promise<U>::catch<U = never>(onRejected?: (error: Any) => U|PromiseLike<U> throws):␣
Promise<Awaited<T | U>>
˓→
• finally takes one argument (the callback called after promise is either fulfilled or rejected) and returns
Promise<Awaited<T>>.
finally(onFinally?: () => void throws): Promise<Awaited<T>>
16.3. AsynchronousAPI 269
ArkTSSpecification,Release1.2.0
#### 16.3.6 Unhandled Rejected Promises

Incaseofanunhandledrejectionof Promise,eitherthecustomhandlerprovidedforPromiserejectioniscalled,or
thedefaultPromiserejectionhandleriscalledupontheentireprogramcompletion.
### 16.4 Coroutines (Experimental)

Afunctionorlambdacanbeacoroutine. ArkTSsupportsbasiccoroutinesandstructuredcoroutines. Basiccoroutines
areusedtocreateandlaunchacoroutine. Theresultisthentobeawaited. DetailsareprovidedinStandardLibrary.
270 Chapter16. Concurrency
CHAPTER
SEVENTEEN
EXPERIMENTAL FEATURES
This Chapter introduces the ArkTS features that are considered parts of the language, but have no counterpart in
TypeScript,andarethereforenotrecommendedtothosewhoseekasinglesourcecodeforTypeScriptandArkTS.
SomefeaturesintroducedinthisChapterarestillunderdiscussion. Theycanberemovedfromthefinalversionofthe
ArkTS specification. Once a feature introduced in this Chapter is approved and/or implemented, the corresponding
sectionismovedtothebodyofthespecificationasappropriate.
The array creation feature introduced in Resizable Array Creation Expressions enables users to dynamically create
objectsofarraytypebyusingruntimeexpressionsthatprovidethearraysize. Thisadditionisusefultootherarray-
relatedfeaturesofthelanguage,suchasarrayliterals. Thisfeaturecanalsobeusedtocreatearraysofarrays.
Overloading functions, methods, or constructors is a practical and convenient way to write program actions that are
similarinlogicbutdifferentinimplementation. ArkTSusesOverloadDeclarationsasaninnovativeformofmanaged
overloading.
Section Native Functions and Methods introduces practically important and useful mechanisms for the inclusion of
componentswritteninotherlanguagesintoaprogramwritteninArkTS.
SectionsFinalClassesandFinalMethodsdiscussthewell-knownfeaturethatinmanyOOPlanguagesprovidesaway
to restrict class inheritance and method overriding. Making a class final prohibits defining classes derived from it,
whereasmakingamethodfinalpreventsitfromoverridinginderivedclasses.
SectionAddingFunctionalitytoExistingTypesdiscussesthewaytoaddnewfunctionalitytoanalreadydefinedtype.
SectionEnumerationMethodsaddsmethodstodeclarationsoftheenumerationtypes. Suchmethodscanhelpinsome
kindsofmanipulationswithenums.
TheArkTSlanguagesupportswritingconcurrentapplicationsintheformofcoroutines(seeCoroutines(Experimen-
tal))thatallowexecutingfunctionsconcurrently.
There is a basic set of language constructs that support concurrency. A function to be launched asynchronously is
markedbyaddingthemodifierasynctoitsdeclaration. Inaddition,anyfunctionorlambdaexpressioncanbelaunched
asaseparatethreadexplicitlybyusingthelaunchfunctionfromthestandardlibrary.
### 17.1 Type char

Valuesof chartypeareUnicodecodepoints.
271
ArkTSSpecification,Release1.2.0
Type Type’sSetofValues
char(32-bits) SymbolswithcodesfromU+0000toU+10FFFF(maximumvalidUnicodecodepoint)in-
clusive
Predefinedconstructors,methods,andconstantsforchartypearepartsoftheArkTSStandardLibrary.
#### 17.1.1 Character Literals

Characterliteralrepresentsthefollowing:
• Valueconsistingofasinglecharacter;or
• Singleescapesequenceprecededbythecharacterssinglequote(U+0027)and‘c’(U+0063),andfollowedbya
singlequoteU+0027).
Thesyntaxofcharacterliteralisrepresentedbelow:
CharLiteral:
'c\'' SingleQuoteCharacter '\''
;
SingleQuoteCharacter:
~['\\\r\n]
| '\\' EscapeSequence
;
Theexamplesarepresentedbelow:
c'a'
1
c'\n'
2
c'\x7F'
3
c'\u0000'
4
Characterliteralsareoftypechar.
#### 17.1.2 Character Equality Operators

Valueequalityisusedforoperandsoftypechar.
IfbothoperandsrepresentthesameUnicodecodepoint, thentheresultof‘==’or‘===’istrue. Otherwise, the
resultisfalse.
272 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
### 17.2 Fixed-Size Array Types

Fixed-sizearraytype,writtenasFixedArray<T>,isthebuilt-intypecharacterizedbythefollowing:
• Any instance of array type contains elements. The number of elements is known as array length, and can be
accessedbyusingthelengthproperty.
• Arraylengthisanon-negativeintegernumber.
• Arraylengthissetonceatruntimeandcannotbechangedafterthat.
• Arrayelementisaccessedbyitsindex. Indexisanintegernumberstartingfrom0toarraylengthminus1.
• Accessinganelementbyitsindexisaconstant-timeoperation.
• Ifpassedtoanon-ArkTSenvironment,anarrayisrepresentedasacontiguousmemorylocation.
• Typeofeacharrayelementisassignabletotheelement’stypespecifiedinthearraydeclaration(seeAssignabil-
ity).
Fixed-sizearraysdifferfromresizablearraysasfollows:
• Fixed-sizearraylengthissetoncetoachievebetterperformance;
• Fixed-sizearrayshavenomethodsdefined;
• Fixed-sizearrayshaveseveralconstructors(seeFixed-SizeArrayCreation);
• Fixed-sizearraysarenotcompatiblewithresizablearrays.
Incompatibilitybetweenaresizablearrayandafixed-sizearrayisrepresentedbytheexamplebelow:
function foo(a: FixedArray<number>, b: Array<number>) {
1
a = b // compile-time error
2
b = a // compile-time error
3
}
4
#### 17.2.1 Fixed-Size Array Creation

Fixed-sizearraycanbecreatedbyusingArrayLiteralorconstructorsdefinedfortypeFixedArray<T>,whereTmust
beaconcretetype. Acompiletimeerroroccursif Tisatypeparameter.
Usinganarrayliteraltocreateanarrayisrepresentedintheexamplebelow:
let a : FixedArray<number> = [1, 2, 3]
1
/* create array with 3 elements of type number */
2
a[1] = 7 /* put 7 as the 2nd element of the array, index of this element is 1 */
3
4
let y = a[2] /* get the last element of array 'a' */
let count = a.length // get the number of array elements
5
y = a[3] // Will lead to runtime error - attempt to access non-existing array element
6
SeveralconstructorscanbecalledtocreateaFixedArray<T>instanceasfollows:
• constructor(len: int),iftypeThaseitheradefaultvalue(seeDefaultValuesforTypes)oraconstructor
thatcanbecalledwithnoargumentprovided:
17.2. Fixed-SizeArrayTypes 273
ArkTSSpecification,Release1.2.0
1
// type ``number`` has a default value:
let a = new FixedArray<number>(3) // creates array [0.0, 0.0, 0.0]
2
3
class C {
4
constructor (n?: number) {}
5
}
6
let b = new FixedArray<C>(2) // creates array [new C(), new C()]
7
• constructor(len: int, elem: T)foranyT.Theconstructorcreatesanarrayinstancefilledwithasingle
valueelem:
let a = new FixedArray<string>(3, "a") // creates array ["a", "a", "a"]
1
• constructor(len: int, elems: (inx: int) => T) for any T. The constructor creates an array in-
stancewhereeachielementisevaluatedasaresultoftheelemscallwithargumenti:
let a = new FixedArray<int>(3, (inx: int) => 3 - inx )
1
// creates array [3, 2, 1]
2
NewExpressionscannotusegenericparameterstocreateaFixed-sizearray. Attempttingtodosocausesacompile-time
errorasinthefollowingexample:
function f<T>(): T {
1
let ret = new FixedArray<T>(3) // compile-time error, generic parameter T
2
return ret
3
}
4
### 17.3 Resizable Array Creation Expressions

Arraycreationexpressioncreatesnewobjectsthatareinstancesofresizablearrays(seeResizableArrayTypes). An
arrayinstancecanbecreatedalternativelybyusingArrayLiteral.
Thesyntaxofarraycreationexpressionispresentedbelow:
newArrayInstance:
'new' arrayElementType dimensionExpression+ (arrayElement)?
;
arrayElementType:
typeReference
| '(' type ')'
;
dimensionExpression:
(continuesonnextpage)
274 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
'[' expression ']'
;
arrayElement:
'(' expression ')'
;
let x = new number[2][2] // create 2x2 matrix
1
Array creation expression creates an object that is a new array with the elements of the type specified by
arrayElelementType.
Thetypeofeachdimensionexpressionmustbeassignable(seeAssignability)toaninttype. Otherwise,acompile-
timeerroroccurs.
Acompile-timeerroroccursifanydimensionexpressionisaconstantexpressionthatisevaluatedtoanegativeinteger
valueatcompiletime.
Ifthetypeofanydimensionexpressionisnumberorotherfloating-pointtype,anditsfractionalpartisotherthan‘0’,
thenerrorsoccurasfollows:
• Compile-timeerror,ifthesituationisidentifiedduringcompilation;and
• Runtimeerror,ifthesituationisidentifiedduringprogramexecution.
If arrayElementisprovided,thenthetypeoftheexpressioncanbeasfollows:
• TypeofarrayelementdenotedbyarrayElelementType,or
• LambdafunctionwiththereturntypeequaltothetypeofarrayelementdenotedbyarrayElelementTypeand
theparametersoftypeint,andthenumberofparametersequaltothenumberofarraydimensions.
Otherwise,acompile-timeerroroccurs.
let x = new number[-3] // compile-time error
1
2
let y = new number[3.141592653589] // compile-time error
3
4
foo (3.141592653589)
5
function foo (size: number) {
6
let y = new number[size] // runtime error
7
}
8
A compile-time error occurs if arrayElelementType refers to a class that does not contain an accessible (see Ac-
cessible)parameterlessconstructor,orconstructorwithallparametersofthesecondformofoptionalparameters(see
OptionalParameters),orif typehasnodefaultvalue:
class C{
1
constructor (n: number) {}
2
}
3
let x = new C[3] // compile-time error: no parameterless constructor
4
5
class A {
6
constructor (p1?: number, p2?: string) {}
7
}
8
let y = new A[2] // OK, as all 3 elements of array will be filled with
9
// new A() objects
10
17.3. ResizableArrayCreationExpressions 275
ArkTSSpecification,Release1.2.0
Acompile-timeerroroccursif arrayElelementTypeisatypeparameter:
class A<T> {
1
foo() {
2
new T[2] // compile-time error: cannot create an array of type parameter␣
3
elements
˓→
}
4
}
5
#### 17.3.1 Runtime Evaluation of Array Creation Expressions

Theevaluationofanarraycreationexpressionatruntimeisperformedasfollows:
1. Thedimensionexpressionsareevaluated. Theevaluationisperformedleft-to-right. Ifanyexpressionevaluation
completesabruptly,thentheexpressionstotherightofitarenotevaluated.
2. The values of dimension expressions are checked. If the value of any dimension expression is less than zero,
thenNegativeArraySizeErroristhrown.
3. Space for the new array is allocated. If the available space is not sufficient to allocate the array, then
OutOfMemoryErroristhrown,andtheevaluationofthearraycreationexpressioncompletesabruptly.
4. Whenanarraywithonedimensioniscreated,eachelementofthatarrayisinitializedtoitsdefaultvalueiftype
defaultvalueisdefined(DefaultValuesforTypes). Ifthedefaultvalueforanelementtypeisnotdefined,butthe
elementtypeisaclasstype,thenitsparameterlessconstructorisusedtocreatethevalueofeachelement.
5. When array with several dimensions is created, the array creation effectively executes a set of nested loops of
depthn-1.
### 17.4 Enumerations Experimental

Severalexperimentalfeaturesdescribedbelowareavailableforenumerations.
#### 17.4.1 Enumeration Methods

Severalstaticmethodsareavailabletohandleeachenumerationtypeasfollows:
• Methodstatic values()returnsanarrayofenumerationconstantsintheorderofdeclaration.
• Method static getValueOf(name: string) returns an enumeration constant with the given name, or
throwsanerrorifnoconstantwithsuchnameexists.
• Methodstatic fromValue(value: T),whereTisthebasetypeoftheenumeration,returnsanenumeration
constantwithagivenvalue,orthrowsanerrorifnoconstanthassuchavalue.
276 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
enum Color { Red, Green, Blue = 5 }
1
let colors = Color.values()
2
//colors[0] is the same as Color.Red
3
4
let red = Color.getValueOf("Red")
5
6
Color.fromValue(5) // ok, returns Color.Blue
7
Color.fromValue(6) // throws runtime error
8
Additionalmethodsforinstancesofanenumerationtypeareasfollows:
• MethodvalueOf()returnsanumericorstringvalueofanenumerationconstantdependingonthetypeofthe
enumerationconstant.
• MethodgetName()returnsthenameofanenumerationconstant.
enum Color { Red, Green = 10, Blue }
1
let c: Color = Color.Green
2
console.log(c.valueOf()) // prints 10
3
console.log(c.getName()) // prints Green
4
Note. Methodsc.toString()andc.valueOf().toString()returnthesamevalue.
### 17.5 Indexable Types

Ifaclassoraninterfacedeclaresoneortwofunctionswithnames$_getand$_set,andsignatures(index: Type1):
Type2and(index: Type1,value: Type2)respectively,thenanindexingexpression(seeIndexingExpressions)canbe
appliedtovariablesofsuchtypes:
class SomeClass {
1
$_get (index: number): SomeClass { return this }
2
$_set (index: number, value: SomeClass) { }
3
}
4
let x = new SomeClass
5
x = x[1] // This notation implies a call: x = x.$_get (1)
6
x[1] = x // This notation implies a call: x.$_set (1, x)
7
If only one function is present, then only the appropriate form of indexing expression (see Indexing Expressions) is
available:
class ClassWithGet {
1
$_get (index: number): ClassWithGet { return this }
2
}
3
let getClass = new ClassWithGet
4
getClass = getClass[0]
5
getClass[0] = getClass // Error - no $_set function available
6
7
class ClassWithSet {
8
$_set (index: number, value: ClassWithSet) { }
9
}
10
(continuesonnextpage)
17.5. IndexableTypes 277
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
let setClass = new ClassWithSet
11
setClass = setClass[0] // Error - no $_get function available
12
setClass[0] = setClass
13
Typestringcanbeusedasatypeoftheindexparameter:
class SomeClass {
1
$_get (index: string): SomeClass { return this }
2
$_set (index: string, value: SomeClass) { }
3
}
4
let x = new SomeClass
5
x = x["index string"]
6
// This notation implies a call: x = x.$_get ("index string")
7
x["index string"] = x
8
// This notation implies a call: x.$_set ("index string", x)
9
Functions$_getand $_setareordinaryfunctionswithcompiler-knownsignatures. Thefunctionscanbeusedlike
any other function. The functions can be abstract, or defined in an interface and implemented later. The functions
canbeoverriddenandprovideadynamicdispatchfortheindexingexpressionevaluation(seeIndexingExpressions).
Thefunctionscanbeusedingenericclassesandinterfacesforbetterflexibility. Acompile-timeerroroccursifthese
functionsaremarkedasasync.
interface ReadonlyIndexable<K, V> {
1
$_get (index: K): V
2
}
3
4
interface Indexable<K, V> extends ReadonlyIndexable<K, V> {
5
$_set (index: K, value: V)
6
}
7
8
class IndexableByNumber<V> implements Indexable<number, V> {
9
private data: V[] = []
10
$_get (index: number): V { return this.data [index] }
11
$_set (index: number, value: V) { this.data[index] = value }
12
}
13
14
class IndexableByString<V> implements Indexable<string, V> {
15
private data = new Map<string, V>
16
$_get (index: string): V { return this.data [index] }
17
$_set (index: string, value: V) { this.data[index] = value }
18
}
19
20
class BadClass extends IndexableByNumber<boolean> {
21
override $_set (index: number, value: boolean) { index / 0 }
22
}
23
24
let x: IndexableByNumber<boolean> = new BadClass
25
x[42] = true // This will be dispatched at runtime to the overridden
26
// version of the $_set method
27
x.$_get (15) // $_get and $_set can be called as ordinary
28
// methods
29
278 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
### 17.6 Iterable Types

AclassoraninterfaceisiterableifitimplementstheinterfaceIterabledefinedintheStandardLibrary,andthushas
anaccessibleparameterlessmethodwiththename$_iteratorandareturntypethatisasubtype(seeSubtyping)of
typeIteratorasdefinedintheStandardLibrary. Itguaranteesthatanobjectreturnedbythe$_iteratormethod
isofthetypewhichimplementsIterator,andthusallowstraversinganobjectoftheiterabletype.
Aunionofiterabletypesisalsoiterable. Itmeansthatinstancesofsuchtypescanbeusedinfor-ofstatements(see
for-ofStatements).
AniterableclassCisrepresentedintheexamplebelow:
class C implements Iterable<string> {
1
data: string[] = ['a', 'b', 'c']
2
$_iterator() { // Return type is inferred from the method body
3
return new CIterator(this)
4
}
5
}
6
7
class CIterator implements Iterator<string> {
8
index = 0
9
base: C
10
constructor (base: C) {
11
this.base = base
12
}
13
next(): IteratorResult<string> {
14
return {
15
done: this.index >= this.base.data.length,
16
value: this.index >= this.base.data.length ? undefined : this.base.data[this.
17
index++]
˓→
}
18
}
19
}
20
21
let c = new C()
22
for (let x of c) {
23
console.log(x)
24
}
25
In the example above, class C method $_iterator returns CIterator<string> that implements
Iterator<string>. Ifexecuted,thiscodeprintsoutthefollowing:
"a"
"b"
"c"
Themethod$_iteratorisanordinarymethodwithacompiler-knownsignature. Thismethodcanbeusedlikeany
othermethod. Itcanbeabstractordefinedinaninterfacetobeimplementedlater. Acompile-timeerroroccursifthis
methodismarkedasasync.
Note. To support the code compatible with TypeScript, the name of the method $_iterator can be written as
[Symbol.iterator]. Inthiscase,theclassiterablelooksasfollows:
17.6. IterableTypes 279
ArkTSSpecification,Release1.2.0
class C {
1
data: string[] = ['a', 'b', 'c'];
2
[Symbol.iterator]() {
3
return new CIterator(this)
4
}
5
}
6
Theuseofthename[Symbol.iterator]isconsidereddeprecated. Itcanberemovedinthefutureversionsofthe
language.
### 17.7 Callable Types

Atypeiscallableifthenameofthetypecanbeusedinacallexpression. Acallexpressionthatusesthenameofa
typeiscalledatypecallexpression. Onlyclasstypecanbecallable. Tomakeatypecallable,astaticmethodwiththe
name$_invokeor$_instantiatemustbedefinedorinherited:
class C {
1
static $_invoke() { console.log("invoked") }
2
}
3
C() // prints: invoked
4
C.$_invoke() // also prints: invoked
5
In the above example, C() is a type call expression. It is the short form of the normal method call C.$_invoke().
Usinganexplicitcallisalwaysvalidforthemethods$_invokeand$_instantiate.
Note. Onlyaconstructor—notthemethods$_invokeor$_instantiate—iscalledinanewexpression:
class C {
1
static $_invoke() { console.log("invoked") }
2
constructor() { console.log("constructed") }
3
}
4
let x = new C() // constructor is called
5
Themethods$_invokeand$_instantiatearesimilarbuthavedifferencesasdiscussedbelow.
Acompile-timeerroroccursifacallabletypecontainsbothmethodsinvokeand$_instantiate.
#### 17.7.1 Callable Types with $_invoke Method

Thestaticmethod$_invokecanhaveanarbitrarysignature. Themethodcanbeusedinatypecallexpressionineither
caseabove. Ifthesignaturehasparameters,thenthecallmustcontaincorrespondingarguments.
class Add {
1
static $_invoke(a: number, b: number): number {
2
return a + b
3
}
4
(continuesonnextpage)
280 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
5
console.log(Add(2, 2)) // prints: 4
6
Thatatypecontainstheinstancemethod$_invokedoesnotmakethetypecallable.
#### 17.7.2 Callable Types with $_instantiate Method

Thestaticmethod$_instantiatecanhaveanarbitrarysignaturebyitself. Ifitistobeusedinatypecallexpression,
thenitsfirstparametermustbea factory(i.e.,itmustbeaparameterlessfunctiontypereturningsomeclasstype).
Themethodcanhaveornothaveotherparameters,andthoseparameterscanbearbitrary.
Inatypecallexpression,theargumentcorrespondingtothefactoryparameterispassedimplicitly:
class C {
1
static $_instantiate(factory: () => C): C {
2
return factory()
3
}
4
}
5
let x = C() // factory is passed implicitly
6
7
8
// Explicit call of '$_instantiate' requires explicit 'factory':
let y = C.$_instantiate(() => { return new C()})
9
Ifthemethod$_instantiatehasadditionalparameters,thenthecallmustcontaincorrespondingarguments:
class C {
1
name = ""
2
static $_instantiate(factory: () => C, name: string): C {
3
let x = factory()
4
x.name = name
5
return x
6
}
7
}
8
let x = C("Bob") // factory is passed implicitly
9
Acompile-timeerroroccursinatypecallexpressionwithtypeT,if:
• Thasneithermethod$_invokenormethod$_instantiate;or
• Thasthemethod$_instantiatebutitsfirstparameterisnotafactory.
class C {
1
static $_instantiate(factory: string): C {
2
return factory()
3
}
4
}
5
6
let x = C() // compile-time error, wrong '$_instantiate' 1st parameter
Thatatypecontainstheinstancemethod$_instantiatedoesnotmakethetypecallable.
17.7. CallableTypes 281
ArkTSSpecification,Release1.2.0
### 17.8 Statements

#### 17.8.1 For-of Explicit Type Annotation

AnexplicittypeannotationisallowedforaForVariable(seefor-ofStatements):
// explicit type is used for a new variable,
1
let x: number[] = [1, 2, 3]
2
for (let n: number of x) {
3
console.log(n)
4
}
5
Typeofelementsinafor-ofexpressionmustbeassignable(seeAssignability)tothetypeofthevariable. Otherwise,
acompile-timeerroroccurs.
### 17.9 Overload Declarations

ArkTSsupportsboththeconventionaloverloadingandaninnovativeformofmanagedoverloadingthatallowsade-
velopertofullycontroltheorderofselectingaspecificentitytocallfromseveraloverloadedentitiesOverloading.
Theactualentitytobecalledisdeterminedatcompiletime. Thus,overloadingisrelatedtothecompile-timepolymor-
phismbyname. ThesemanticdetailsarediscussedinOverloading.
Anoverloaddeclarationisusedinmanagedoverloadingtodefineasetandanorderoftheoverloadedentities(func-
tions,methods,orconstructors).
Anoverloaddeclarationcanbeusedfor:
• Functions(seeFunctionDeclarations),includingfunctionsinnamespaces;
• Classorinterfacemethods(seeMethodDeclarationsandInterfaceMethodDeclarations);and
• AmbientDeclarations.
Anoverloaddeclarationstartswiththekeywordoverloadanddeclaresanoverloadaliasforasetofexplicitlylisted
entitiesasfollows:
function max2(a: number, b: number): number {
1
return a > b ? a : b
2
}
3
function maxN(...a: number[]): number {
4
// return max element
5
}
6
7
8
// declare 'max' as an ordered set of functions max2 and maxN
overload max { max2, maxN }
9
10
(continuesonnextpage)
282 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
max(1, 2) // max2 is called
11
max(3, 2, 4) // maxN is called
12
max("a", "b") // compile-time error, no function to call
13
14
maxN(1, 2) // maxN is explicitly called
15
Thesemanticsofanentityincludedintoanoverloadsetdoesnotchange. Suchentitiesfollowtheordinaryaccessibility
rules,andcanbeusedseparatelyfromanoverloadalias,e.g.,calledexplicitlyasfollows:
maxN(1, 2) // maxN is explicitly called
1
max2(2, 3) // max2 is explicitly called
2
Whencallinganoverloadalias,entitiesfromanoverloadset arecheckedinthelistedorder,andthefirstentitywith
anappropriatesignatureiscalled(seeOverloadResolutionfordetail). Acompile-timeerroroccursifnoentitywith
anappropriatesignatureisavailable:
max(1) // maxN is called
1
max(1, 2) // max2 is called, as is the first in order
2
3
max("a", "b") // compile-time error, no function to call
4
Itmeansthatexactlyoneentityisselectedforacallatthecallsite. Otherwise,acompile-timeerroroccurs.
Anoverloadedentityinanoverloaddeclarationcanbegeneric(seeGenerics).
IfduringOverloadResolutiontypeargumentsareprovidedexplicitlyinacallofanoverloadalias(seeExplicitGeneric
Instantiations),thenconsiderationisgivenonlytotheentitiesthathaveanequalnumberoftypeparametersandtype
arguments.
If type arguments are not provided explicitly (see Implicit Generic Instantiations), then consideration is given to all
entitiesasrepresentedintheexamplebelow:
function foo1(s: string) {}
1
function foo2<T>(x: T) {}
2
3
overload foo { foo1, foo2 }
4
5
foo("aa") // foo1 is called
6
foo(1) // foo2 is called, implicit generic instantiation
7
foo<string>("aa") // foo2 is called
8
Anentitycanbelistedinseveraloverloaddeclarations:
function max2i(a: int, b: int): int {
1
return a > b ? a : b
2
}
3
function maxNi(...a: int[]): int {
4
// return max element
5
}
6
function maxN(...a: number[]): number {
7
// return max element
8
}
9
10
overload maxi { max2i, maxNi }
11
overload max { max2i, maxNi, maxN }
12
17.9. OverloadDeclarations 283
ArkTSSpecification,Release1.2.0
#### 17.9.1 Function Overload Declarations

Functionoverloaddeclarationallowsdeclaringanoverloadaliasforasetoffunctions(seeFunctionDeclarations).
Thesyntaxispresentedbelow:
overloadFunctionDeclaration:
'overload' identifier '{' qualifiedName (',' qualifiedName)* ','? '}'
;
Acompile-timeerroroccurs,ifaqualifiednamedoesnotrefertoanaccessiblefunction.
Acompile-timeerroroccurs,ifanoverloadaliasisexportedbutanoverloadedfunctionisnot:
export function foo1(p: string) {}
1
function foo2(p: number) {}
2
3
export overload foo { foo1, foo2 } // compile-time error, 'foo2' is not exported
4
overload bar { foo1, foo2 } // ok, as 'bar' is not exported
All overloaded functions must be in the same module or namespace scope (see Scopes). Otherwise, a compile-time
erroroccurs. Theerroneousoverloaddeclarationsarerepresentedintheexamplebelow:
import {foo1} from "something"
1
2
function foo2() {}
3
overload foo {foo1, foo2} // compile-time error
4
5
namespace N {
6
export function fooN() {}
7
namespace M {
8
export function fooM() {}
9
}
10
overload goo {M.fooM, fooN} // compile-time error
11
}
12
overload bar {foo2, N.fooN} // compile-time error
13
#### 17.9.2 Class Method Overload Declarations

Methodoverloaddeclarationallowsdeclaringanoverloadaliasasaclassmember(seeClassMembers)forasetof
staticorinstancemethods(seeMethodDeclarations). Thesyntaxispresentedbelow:
overloadMethodDeclaration:
overloadMethodModifier*
'overload' identifier '{' identifier (',' identifier)* ','? '}'
;
overloadMethodModifier: 'static' | 'async';
Usingmethodoverloaddeclarationandcallinganoverloadaliasarerepresentedintheexamplebelow:
284 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
class Processor {
1
overload process { processNumber, processString }
2
processNumber(n: number) {/*body*/}
3
processString(s: string) {/*body*/}
4
}
5
6
let c = new C()
7
c.process(42) // calls processNumber
8
c.process("aa") // calls processString
9
Staticoverloadaliasisrepresentedintheexamplebelow:
class C {
1
static one(n: number) {/*body*/}
2
static two(s: string) {/*body*/}
3
static overload foo { one, two }
4
}
5
Acompile-timeerroroccursif:
• Methodmodifierisusedmorethanonceinanmethodoverloaddeclaration;
• Identifier intheoverloadedmethodlistdoesnotrefertoanaccessiblemethod(eitherdeclaredorinherited)of
thecurrentclass;
• Overloadaliasis:
– Staticbuttheoverloadedmethodisnot;
– Non-staticbuttheoverloadedmethodisnot;
– Markedasyncbuttheoverloadedmethodisnot;or
– Notasyncbuttheoverloadedmethodis.
Overloadaliasandoverloadedmethodscanhavedifferentaccessmodifiers. Acompile-timeerroroccursiftheoverload
aliasis:
• publicbutatleastoneoverloadedmethodisnotpublic;
• protectedbutatleastoneoverloadedmethodisprivate.
Validandinvalidoverloaddeclarationsarerepresentedintheexamplebelow:
class C {
1
private foo1(x: number) {/*body*/}
2
protected foo2(x: string) {/*body*/}
3
public foo3(x: boolean) {/*body*/}
4
foo4() {/*body*/} // implicitly public
5
6
public overload foo { foo3, foo4 } // ok
7
protected overload bar { foo2, foo3 } // ok
8
private overload goo { foo1, foo2, foo3 } // ok
9
10
public overload err1 {foo2, foo3} // compile-time error, foo2 is not public
11
protected overload err2 {foo2, foo1} // compile-time error, foo1 is private
12
}
13
Someoralloverloadedfunctionscanbenativeasfollows:
17.9. OverloadDeclarations 285
ArkTSSpecification,Release1.2.0
class C {
1
native foo1(x: number)
2
foo2(x: string) {/*body*/}
3
overload foo { foo1, foo2 }
4
}
5
Ifasuperclasshasanoverloaddeclaration,thenthisdeclarationcanbeoverriddeninasubclass. Ifasubclassdoesnot
overrideanoverloaddeclaration,thenthedeclarationfromthesuperclassisinherited.
Ifasubclassoverridesanoverloaddeclaration,thenthisdeclarationmustlistallmethodsoftheoverloaddeclaration
inasuperclass. Otherwise,acompile-timeerroroccurs.
In addition, overriding an overload declaration in a subclass can include new methods and change the order of all
methodsintheoverloaddeclaration.
Anoverloadaliasisusedlikeanordinaryclassmethodexceptthatitisreplacedinacallatcompiletimeforoneof
overloadedmethodsthatusethetypeofobjectreference. Theoverloaddeclarationinsubtypesisrepresentedinthe
examplebelow:
class Base {
1
overload process { processNumber, processString }
2
processNumber(n: number) {/*body*/}
3
processString(s: string) {/*body*/}
4
}
5
6
class D1 extends Base {
7
// method is overridden
8
override processNumber(n: number) {/*body*/}
9
// overload declaration is inherited
10
}
11
12
class D2 extends Base {
13
// method is added:
14
processInt(n: int) {/*body*/}
15
// new order for overloaded methods is specified:
16
overload process { processInt, processNumber, processString }
17
}
18
19
new D1().process(1) // calls processNumber from D1
20
21
new D2().process(1) // calls processInt from D2 (as it is listed earlier)
22
new D2().process(1.0) // calls processNumber from Base (first appropriate)
23
Methodswithspecialnames(seeIndexableTypes,IterableTypes,andCallableTypes)canbeoverloadedlikeordinary
methods:
class C {
1
getByNumber(n: number): string {...}
2
getByString(s: string): string {...}
3
overload $_get { getByNumber, getByString }
4
}
5
6
let c = new C()
7
8
(continuesonnextpage)
286 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
c[1] // getByNumber is used
9
c["abc"] // getByString is used
10
Ifaclassimplementssomeinterfaceswithoverloaddeclarationsforthesamealias,thenanewoverloaddeclaration
mustincludealloverloadedmethods. Otherwise,acompile-timeerroroccurs.
interface I1 {
1
overload foo {f1, f2}
2
// f1 and f2 are declared in I1
3
}
4
interface I2 {
5
overload foo {f3, f4}
6
// f3 and f4 are declared in I2
7
}
8
class C implements I1, I2 {
9
// compile-time error as no new overload is defined
10
}
11
class D implements I1, I2 {
12
overload foo { f2, f3, f1, f4 } // OK, as new overload is defined
13
}
14
class E implements I1, I2 {
15
overload foo { f2, f4 } // compile-time error as not all methods are used
16
}
17
18
const i1: I1 = new D
19
i1.foo(<arguments>) // call is valid if arguments fit first signature of {f1, f2} set
20
21
const i2: I2 = new D
22
i2.foo(<arguments>) // call is valid if arguments fit first signature of {f3, f4} set
23
24
const d: D = new D
25
d.foo(<arguments>) // call is valid if arguments fit first signature of {f2, f3, f1, f4}
26
set
˓→
#### 17.9.3 Interface Method Overload Declarations

Interfacemethodoverloaddeclarationallowsdeclaringanoverloadaliasasaninterfacemember(seeInterfaceMem-
bers)forasetofinterfacemethods(seeInterfaceMethodDeclarations).
Thesyntaxispresentedbelow:
overloadInterfaceMethodDeclaration:
'overload' identifier '{' identifier (',' identifier)* ','? '}'
;
Theuseofamethodoverloaddeclarationisrepresentedintheexamplebelow:
interface I {
1
foo(): void
2
(continuesonnextpage)
17.9. OverloadDeclarations 287
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
bar(n?: string): void
3
overload goo { foo, bar }
4
}
5
6
function example(i: I) {
7
i.goo() // calls i.foo()
8
i.goo("hello") // calls i.bar("hello")
9
i.bar() // explicit call: i.bar(undefined)
10
}
11
Anoverloadaliasisusedlikeanordinaryinterfacemethod,exceptthatinacallitisreplacedatcompiletimebyone
ofoverloadedmethodsbyusingthetypeofobjectreference.
A class that implements an interface with an overload alias usually implements all interface methods, except those
havingadefaultbody(seeDefaultInterfaceMethodDeclarations):
// Using interface overload declaration
1
class C implements I {
2
foo(): void {/*body*/}
3
bar(n?: string): void {/*body*/}
4
}
5
6
let c = new C()
7
c.goo() // calls c.foo()
8
Aninterfaceoverloadaliascanbeoverriddeninaclass. Inthiscase,theoverloaddeclarationintheclassmustcontain
allmethodsoverloadedintheinterface. Otherwise,acompile-timeerroroccurs.
class D implements I {
1
foo(): void {/*body*/}
2
bar(n?: string): void {/*body*/}
3
overload goo( bar, foo) // order is changes
4
}
5
6
let d = new D()
7
d.goo() // d.bar(undefined) is used, as it is the first appropriate method
8
Anoverloadaliasdefinedinasuperinterfacecanbeoverriddeninasubinterface. Inthiscase,theoverloaddeclaration
ofthesubinterfacemustcontainallmethodsoverloadedinsuperinterface. Otherwise,acompile-timeerroroccurs.
Theoverloadaliasdefinedinsuperinterfacesmustbeoverriddeninasubinterfaceifseveraloverloaddeclarationsfor
thesamealiasareinheritedintotheinterface,otherwiseacompile-timeerroroccurs.
interface I1 {
1
overload foo {f1, f2}
2
// f1 and f2 are declared in I1
3
}
4
interface I2 {
5
overload foo {f3, f4}
6
// f3 and f4 are declared in I2
7
}
8
interface I3 extends I1, I2 {
9
10
// compile-time error as no new overload for 'foo' is defined
}
11
(continuesonnextpage)
288 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
interface I4 extends I1, I2 {
12
overload foo { f4, f1, f3, f2 } // OK, as new overload is defined
13
}
14
interface I5 extends I1, I2 {
15
overload foo { f1, f3 } // compile-time error as not all methods are included
16
}
17
#### 17.9.4 Constructor Overload Declarations

Constructoroverloaddeclarationallowsdeclaringanoverloadaliasandsettinganorderofconstructorsforacallina
newexpression.
Thesyntaxispresentedbelow:
overloadConstructorDeclaration:
'overload' 'constructor' '{' identifier (',' identifier)* ','? '}'
;
Thisfeaturecanbeusediftherearemorethenoneconstructorsdeclaredintheclass, andmaximumoneofthemis
anonymous(seeConstructorNames).
Onlyasingleconstructoroverloaddeclarationisallowedinaclass. Otherwise,acompile-timeerroroccurs.
Overloadaliasforconstructorsisusedthesamewayasanonymousconstructor(seeNewExpressions).
Theuseofaconstructoroverloaddeclarationisrepresentedintheexamplebelow:
class BigFloat {
1
constructor fromNumber(n: number) {/*body1*/}
2
constructor fromString(s: string) {/*body2*/}
3
4
overload constructor { fromNumber, fromString }
5
}
6
7
new BigFloat(1) // fromNumber is used
8
new BigFloat("3.14") // fromString is used
9
Ifaclasshasananonymousconstructoritisimplicitlyplacedatfirstpositioninalistofoverloadedconstructors:
class C {
1
constructor () {/*body*/}
2
constructor fromString(s?: string) {/*body*/}
3
4
overload constructor { fromString }
5
}
6
7
new C() // anonymous constructor is used
8
new C("abc") // fromString is used
9
new C.fromString("aa") // fromString is explicitly used
10
17.9. OverloadDeclarations 289
ArkTSSpecification,Release1.2.0
#### 17.9.5 Overload Alias Name Same As Function Name

Anameofatop-leveloverloaddeclarationcanbethesameasthenameofanoverloadedfunction. Thissituationis
representedinthefollowingexample:
function foo(n: number): number {/*body1*/}
1
function fooString(s: number): string {/*body2*/}
2
3
overload foo {foo, fooString}
4
5
6
foo(1) // overload alias is used to call 'foo'
7
foo("aa") // overload alias is used to call 'fooString'
Using an overload alias causes no ambiguity for it is considered at the call site only, i.e., an overload alias is not
consideredinthefollowingsituations:
• Listoftheoverloadedentities(seeFunctionOverloadDeclarations);
• FunctionReference.
function foo(n: number): number {/*body1*/}
1
function fooString(s: number): string {/*body2*/}
2
overload foo {foo, fooString}
3
4
5
let func1 = foo // function 'foo' is used, not overload alias
Ifthenameofanoverloadaliasisthesameasthenameofafunctionthatisnotlistedasanoverloadedfunction,then
acompile-timeerroroccursasfollows:
function foo(n: number) {/*body1*/}
1
function fooString(s: number) {/*body2*/}
2
function fooBoolean(b: boolean) {/*body3*/}
3
4
overload foo { // compile-time error
5
fooBoolean, fooString
6
}
7
#### 17.9.6 Overload Alias Name Same As Method Name

A name of a class or interface overload declaration can be the same as the name of an overloaded method. As one
example,amethoddefinedinasuperclasscanbeusedasoneofoverloadedmethodsinasame-namesubclassoverload
declaration. Thisimportantcaseisrepresentedbythefollowingexample:
class C {
1
foo(n: number): number {/*body*/}
2
}
3
class D implements C {
4
fooString(s: number): string {/*body*/}
5
(continuesonnextpage)
290 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
6
overload foo {
7
8
foo, // method 'foo' from C
fooString
9
}
10
}
11
12
let d = new D()
13
let c: C = d
14
15
16
d.foo(1) // overload alias is used to call 'foo' from C
17
d.foo("aa") // overload alias is used to call 'fooString' from D
18
c.foo(1) // method 'foo' from is called (no overload)
Ifnamesofamethodandofanoverloadaliasarethesame,thenthemethodcanbeoverriddenasusual:
class C {
1
foo(n: number): number {/*body*/}
2
}
3
class D implements C {
4
foo(n: number): number {/*body*/} // method is overridden
5
fooString(s: number): string {/*body*/}
6
7
overload foo { foo, fooString }
8
}
9
Thisfeatureisalsovalidininterfaces,orinaninterfaceandaclassthatimplementstheinterface:
interface I {
1
foo(n: number): number {/*body*/}
2
}
3
interface J extends I {
4
fooString(s: number): string
5
overload foo { foo, fooString }
6
}
7
8
class K implements I {
9
foo(n: number): number {/*body*/}
10
fooString(s: number): string {/*body*/}
11
12
overload foo { foo, fooString }
13
}
14
Usinganoverloadaliascausesnoambiguityforitisconsideredatthecallsiteonly. Anoverloadaliasisnotconsidered
inthefollowingsituations:
• Overriding;
• Listoftheoverloadedentities(seeClassMethodOverloadDeclarationsandInterfaceMethodOverloadDecla-
rations);
• MethodReference.
17.9. OverloadDeclarations 291
ArkTSSpecification,Release1.2.0
class C {
1
foo(n: number): number {/*body*/}
2
}
3
4
class D implements C {
5
fooString(s: number): string {/*body*/}
6
7
overload foo { foo, fooString }
8
}
9
10
let d = new D()
11
let c: C = d
12
13
14
let func1 = c.foo // method 'foo' is used
15
let func2 = d.foo // method 'foo' is used, not overload alias
Acompile-timeerroroccursifthenameofanoverloadaliasisthesameasthenameofamethod(withthesamestatic
ornon-staticmodifier)thatisnotlistedasanoverloadedmethodasfollows:
class C {
1
foo(n: number) {/*body*/}
2
fooString(s: number) {/*body*/}
3
fooBoolean(b: boolean) {/*body*/}
4
5
overload foo { // compile-time error
6
fooBoolean, fooString
7
}
8
}
9
### 17.10 Native Functions and Methods

#### 17.10.1 Native Functions

Nativefunctionisafunctionmarkedwiththekeywordnative(seeFunctionDeclarations).
Nativefunctionimplementedinaplatform-dependentcodeistypicallywritteninanotherprogramminglanguage(e.g.,
C).Acompile-timeerroroccursifanativefunctionhasabody.
292 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
#### 17.10.2 Native Methods

Nativemethod isamethodmarkedwiththekeywordnative(seeMethodDeclarations).
Nativemethodsarethemethodsimplementedinaplatform-dependentcodewritteninanotherprogramminglanguage
(e.g.,C).
Acompile-timeerroroccursif:
• Methoddeclarationcontainsthekeywordabstractalongwiththekeywordnative.
• Nativemethod hasabody(seeMethodBody)thatisablockinsteadofasimplesemicolonoremptybody.
#### 17.10.3 Native Constructors

Nativeconstructorisaconstructormarkedwiththekeywordnative(seeConstructorDeclaration).
Nativeconstructorsaretheconstructorsimplementedinaplatform-dependentcodewritteninanotherprogramming
language(e.g.,C).
Acompile-timeerroroccursifanativeconstructorhasanon-emptybody(seeConstructorBody).
### 17.11 Classes Experimental

#### 17.11.1 Final Classes

Aclasscanbedeclaredfinaltopreventextension,i.e.,aclassdeclaredfinalcanhavenosubclasses. Nomethod
ofafinalclasscanbeoverridden.
IfaclasstypeFexpressionisdeclaredfinal,thenonlyaclassFobjectcanbeitsvalue.
Acompile-timeerroroccursiftheextendsclauseofaclassdeclarationcontainsanotherclassthatisfinal.
#### 17.11.2 Final Methods

Amethodcanbedeclaredfinaltopreventitfrombeingoverridden(seeOverridingMethods)insubclasses.
Acompile-timeerroroccursif:
• Themethoddeclarationcontainsthekeywordabstractorstaticalongwiththekeywordfinal.
• Amethoddeclaredfinalisoverridden.
17.11. ClassesExperimental 293
ArkTSSpecification,Release1.2.0
#### 17.11.3 Constructor Names

AConstructorDeclarationallowsadevelopertosetanameusedtoexplicitlyspecifyconstructortocallinNewEx-
pressions:
class Temperature{
1
// use specified scale:
2
constructor Celsius(n: double) {/*body1*/}
3
constructor Fahrenheit(n: double) {/*body2*/}
4
}
5
6
new Temperature.Celsius(0)
7
new Temperature.Fahrenheit(32)
8
Ifaconstructorhasaname,thenusingtheconstructordirectlyinanewexpressionimpliesusingtheconstructorname
explicitly:
class X{
1
constructor ctor1(p: number) {/*body1*/}
2
constructor ctor2(p: string) {/*body2*/}
3
}
4
5
new X(1) // compile-time error
6
new X("abs") // compile-time error
7
new X.ctor1(1) // OK
8
new X.ctor2("abs") // OK
9
Acompile-timeerroroccursifaconstructornameisusedasanamedreference(seeNamedReference)inanyexpres-
sion.
class X{
1
constructor foo() {}
2
}
3
const func = X.foo // Compile-time error
4
ThefeatureisalsoimportantforConstructorOverloadDeclarations.
### 17.12 Default Interface Method Declarations

Thesyntaxofinterfacedefaultmethod ispresentedbelow:
interfaceDefaultMethodDeclaration:
'private'? identifier signature block
;
Adefaultmethodcanbeexplicitlydeclaredprivateinaninterfacebody.
Ablockofcodethatrepresentsthebodyofadefaultmethodinaninterfaceprovidesadefaultimplementationforany
classifsuchaclassdoesnotoverridethemethodthatimplementstheinterface.
294 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
### 17.13 Adding Functionality to Existing Types

ArkTSsupportsaddingfunctionsandaccessorstoalreadydefinedtypes. Theusageoffunctionssoaddedlooksthe
same as if they are methods and accessors of these types. The mechanism is called Functions with Receiver and
AccessorswithReceiver. Thisfeatureisoftenusedtoaddnewfunctionalitytoaclassoraninterfacewithouthaving
toinheritfromtheclassortoimplementtheinterface. However,itcanbeusednotonlyforclassesandinterfacesbut
alsoforothertypes.
Moreover,FunctionTypeswithReceiver andLambdaExpressionswithReceiver canbedefinedandusedtomakethe
codemoreflexible.
#### 17.13.1 Functions with Receiver

Functionwithreceiver declarationisatop-leveldeclaration(seeTop-LevelDeclarations)thatlooksalmostthesame
asFunctionDeclarations,exceptthatthefirstmandatoryparameteruseskeywordthisasitsname.
Thesyntaxoffunctionwithreceiverispresentedbelow:
functionWithReceiverDeclaration:
'function' identifier typeParameters? signatureWithReceiver block
;
signatureWithReceiver:
'(' receiverParameter (', ' parameterList)? ')' returnType?
;
receiverParameter:
annotationUsage? 'this' ':' type
;
Functionwithreceivercanbecalledinthefollowingtwowaysbymaking:
• Ordinaryfunctioncall(seeFunctionCallExpression)whenthefirstargumentisthereceiverobject;
• Methodcall(seeMethodCallExpression)whenthereceiverisanobjectReferencebeforethefunctionname
passedasthefirstargumentofthecall.
Allotherargumentsarehandledinanordinarymanner.
Note. Derivedclassesorinterfacescanbeusedasreceivers.
class C {}
1
2
function foo(this: C) {}
3
function bar(this: C, n: number): void {}
4
5
let c = new C()
6
7
// as a function call:
8
(continuesonnextpage)
17.13. AddingFunctionalitytoExistingTypes 295
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
foo(c)
9
bar(c, 1)
10
11
// as a method call:
12
c.foo()
13
c.bar(1)
14
15
interface D {}
16
function foo1(this: D) {}
17
function bar1(this: D, n: number): void {}
18
19
function demo (d: D) {
20
// as a function call:
21
foo1(d)
22
bar1(d, 1)
23
24
// as a method call:
25
d.foo1()
26
d.bar1(1)
27
}
28
29
class E implements D {}
30
const e = new E
31
32
// derived class is used as a receiver for a method call:
33
e.foo1()
34
e.bar1(1)
35
36
// the same as a function call:
37
foo1(e)
38
bar1(e, 1)
39
The keyword this can be used inside a function with receiver. It corresponds to the first parameter. Otherwise, a
compile-timeerroroccurs. Thetypeofparameterthisiscalledthereceivertype(seeReceiverType).
Ifthereceivertypeisaclassorinterfacetype,thenprivateorprotectedmembersarenotaccessible(seeAccessible)
withinthebodyofafunctionwithreceiver. Onlypublicmemberscanbeaccessed:
class A {
1
foo () { ... this.bar() ... }
2
// function bar() is accessible here
3
protected member_1 ...
4
private member_2 ...
5
}
6
function bar(this: A) { ...
7
this.foo() // Method foo() is accessible as it is public
8
this.member_1 // Compile-time error as member_1 is not accessible
9
this.member_2 // Compile-time error as member_2 is not accessible
10
...
11
}
12
let a = new A()
13
a.foo() // Ordinary class method is called
14
a.bar() // Function with receiver is called
15
296 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
A compile-time error occurs if the name of a function with receiver is the same as the name of an accessible (see
Accessible)instancemethodorfieldofthereceivertype:
class A {
1
foo () { ... }
2
}
3
function foo(this: A) { ... } // Compile-time error to prevent ambiguity below
4
(new A).foo()
5
Acompile-timeerroroccursifanattemptismadetocallafunctionwithreceiverfromaderivedclassvariable:
class B extends A {}
1
const b = new B
2
b.foo() // Compile-time error
3
foo (b) // OK
4
Functionwithreceivercannothavethesamenameasaglobalfunction. Otherwise,acompile-timeerroroccurs.
function foo(this: A) { ... }
1
function foo() { ... } // Compile-time error
2
Functionwithreceivercanbegenericasinthefollowingexample:
function foo<T>(this: B<T>, p: T) {
1
console.log (p)
2
}
3
function demo (p1: B<SomeClass>, p2: B<BaseClass>) {
4
p1.foo(new SomeClass())
5
// Type inference should determine the instantiating type
6
p2.foo<BaseClass>(new DerivedClass())
7
// Explicit instantiation
8
}
9
Functionswithreceiveraredispatchedstatically. Whatfunctionisbeingcalledisknownatcompiletimebasedonthe
receivertypespecifiedinthedeclaration. Afunctionwithreceiver canbeappliedtothereceiverofanyderivedclass
untilitisoverriddenwithinthederivedclass:
class Base { ... }
1
class Derived extends Base { ... }
2
3
function foo(this: Base) { console.log ("Base.foo is called") }
4
5
let b: Base = new Base()
6
7
b.foo() // `Base.foo is called` to be printed
b = new Derived()
8
9
b.foo() // `Base.foo is called` to be printed
Afunctionwithreceivercanbedefinedinamoduleotherthantheonethatdefinesthereceivertype. Thisisrepresented
inthefollowingexamples:
// file a.ets
1
class A {
2
foo() { ... }
3
}
4
(continuesonnextpage)
17.13. AddingFunctionalitytoExistingTypes 297
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
5
// file ext.ets
6
7
import {A} from "a.ets" // name 'A' is imported
function bar(this: A) () {
8
this.foo() // Method foo() is called
9
}
10
#### 17.13.2 Receiver Type

Receivertypeisthetypeofthereceiverparameter inafunction,functiontype,andlambdawithreceiver. Areceiver
typemaybeaninterfacetype,aclasstype,anarraytype,oratypeparameter. Otherwise,acompile-timeerroroccurs.
Theuseofarraytypeasreceivertypeispresentedintheexamplebelow:
function addElements(this: number[], ...s: number[]) {
1
...
2
}
3
4
let x: number[] = [1, 2]
5
x.addElements(3, 4)
6
#### 17.13.3 Accessors with Receiver

Note. Accessordeclarationsatthetoplevelorinnamespacesareofthefollowingtwokinds:
• AccessorswithReceiver(asdescribedinthissubsection)thatcanbeusedmuchlikefieldsofaclass;and
Accessorwithreceiverdeclarationiseitheratop-leveldeclaration(seeTop-LevelDeclarations),oradeclarationinside
anamespace(seeNamespaceDeclarations)thatcanbeusedasclass(seeClassAccessorDeclarations)orinterface
accessor(seeInterfaceProperties)foraspecifiedreceivertype:
Thesyntaxofaccessorwithreceiverispresentedbelow:
accessorWithReceiverDeclaration:
'get' identifier '(' receiverParameter ')' returnType block
| 'set' identifier '(' receiverParameter ',' parameter ')' block
;
The keyword this can be used inside a function with receiver. It corresponds to the first parameter. Otherwise, a
compile-timeerroroccurs. Thetypeofparameterthisiscalledthereceivertype(seeReceiverType).
Ifthereceivertypeisaclasstypeoraninterfacetype,thenprivateorprotectedmembersarenotaccessible(see
Accessible)withinthebodyofafunctionwithreceiver. Onlypublicmemberscanbeaccessed:
Aget-accessor(getter)musthavethekeywordthisastheonlygetterparameter(receiverParameter)andanexplicit
returntype.
298 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
Aset-accessor(setter)musthaveakeywordthisasafirstsetterparameter(receiverparameter),oneotherparameter,
andnoreturntype.
ThekeywordthishasthesamemeaninngandcanbeusedinthesamemannerasdescribedinFunctionswithReceiver:
• Thekeywordthiscanbeusedinsideanaccessorwithreceiver. Itcorrespondstothefirstparameter. Otherwise,
acompile-timeerroroccurs.
• Thetypeofparameterthisiscalledthereceivertype(seeReceiverType).
• If the receiver type is a class or interface type, then private or protected members are not accessible (see
Accessible)withinthebodyofafunctionwithreceiver. Onlypublicmemberscanbeaccessed.
Note. If the accessor with receiver is an entity of a namespace, then the same rules apply to it when exporting and
usingqualifiednamesastherulesthatapplytoothernamespaceentities(seeNamespaceDeclarations).
Theuseofgettersandsetterslooksthesameastheuseoffields:
class Person {
1
firstName: string
2
lastName: string
3
constructor (first: string, last: string) {
4
this.firstName = first
5
this.lastName = last
6
}
7
}
8
9
get fullName(this: Person): string {
10
return this.lastName + ' ' + this.firstName
11
}
12
13
let c = new Person("John", "Doe")
14
15
// Getter - ok, top=level getter with receiver used
16
17
console.log(c.fullName) // output: 'Doe John'
18
// compile-time error, as setter is not defined
19
c.fullName = "new name"
20
Acompile-timeerroroccursifanaccessorisusedintheformofafunctionoramethodcall.
#### 17.13.4 Function Types with Receiver

Function type with receiver specifies the signature of a function or lambda with receiver. It is almost the same as
functiontype(seeFunctionTypes), exceptthatthefirstparameterismandatory, andthekeyword thisisusedasits
name:
Thesyntaxoffunctiontypewithreceiverispresentedbelow:
functionTypeWithReceiver:
'(' receiverParameter (',' ftParameterList)? ')' ftReturnType
;
Thetypeofareceiverparameteriscalledthereceivertype(seeReceiverType).
17.13. AddingFunctionalitytoExistingTypes 299
ArkTSSpecification,Release1.2.0
class A {...}
1
2
type FA = (this: A) => boolean
3
type FN = (this: number[], max: number) => number
4
Functiontypewithreceivercanbegenericasinthefollowingexample:
class B<T> {...}
1
2
type FB<T> = (this: B<T>, x: T): void
3
type FBS = (this: B<string>, x: string): void
4
Theusualruleoffunctiontypecompatibility(seeSubtypingforFunctionTypes)isappliedtofunctiontypewithreceiver,
andparameternamesareignored.
class A {...}
1
2
type F1 = (this: A) => boolean
3
type F2 = (a: A) => boolean
4
5
function foo(this: A): boolean {}
6
function goo(a: A): boolean {}
7
8
let f1: F1 = foo // ok
9
f1 = goo // ok
10
11
let f2: F2 = goo // ok
12
f2 = foo // ok
13
f1 = f2 // ok
14
Thesoledifferenceisthatonlyanentityoffunctiontypewithreceiver canbeusedinMethodCallExpression. The
declarationsfromthepreviousexamplearereusedintheexamplebelow:
let a = new A()
1
a.f1() // ok, function type with receiver
2
f1(a) // ok
3
4
a.f2() // compile-time error
5
f2(a) // ok
6
#### 17.13.5 Lambda Expressions with Receiver

Lambdaexpressionwithreceiverdefinesaninstanceofafunctiontypewithreceiver(seeFunctionTypeswithReceiver).
Itlooksalmostthesameasanordinarylambdaexpression(seeLambdaExpressions),exceptthatthefirstparameteris
mandatory,andthekeywordthisisusedasitsname:
Thesyntaxoflambdaexpressionwithreceiverispresentedbelow:
lambdaExpressionWithReceiver:
annotationUsage?
(continuesonnextpage)
300 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
'(' receiverParameter (',' lambdaParameterList)? ')'
returnType? '=>' lambdaBody
;
TheusageofannotationsisdiscussedinUsingAnnotations.
Thekeywordthiscanbeusedinsidealambdaexpressionwithreceiver,Itcorrespondstothefirstparameter:
class A { name = "Bob" }
1
2
let show = (this: A): void {
3
console.log(this.name)
4
}
5
Lambdacanbecalledintwosyntacticalwaysrepresentedbytheexamplebelow:
class A {
1
name: string
2
constructor (n: string) {
3
this.name = n
4
}
5
}
6
7
function foo(aa: A[], f: (this: A) => void) {
8
for (let a of aa) {
9
a.f() // first way
10
f (a) // second way
11
}
12
}
13
14
let aa: A[] = [new A("aa"), new A("bb")]
15
foo(aa, (this: A) => { console.log(this.name)} ) // output: "aa" "bb"
16
Note. Iflambdaexpressionwithreceiverisdeclaredinaclassorinterface,thenthisuseinthelambdabodyrefersto
thefirstlambdaparameterandnottothesurroundingclassorinterface. Anylambdacalloutsideaclasshastousethe
ordinarysyntaxofargumentsasrepresentedbytheexamplebelow:
class B {
1
foo() { console.log ("foo() from B is called") }
2
}
3
class A {
4
foo() { console.log ("foo() from A is called") }
5
bar() {
6
let lambda1 = (this: B): void => { this.foo() } // local lambda
7
new B().lambda1()
8
}
9
lambda2 = (this: B): void => { this.foo() } // class field lambda
10
}
11
12
new A().bar() // Output is 'foo() from B is called'
new A().lambda2 (new B) // Argument is to be provided in its usual place
13
14
interface I {
15
lambda: (this: B) => void // Property of the function type
16
(continuesonnextpage)
17.13. AddingFunctionalitytoExistingTypes 301
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
}
17
function foo (i: I) {
18
i.lambda(new B) // Argument is to be provided in its usual place
19
}
20
#### 17.13.6 Implicit this in Lambda with Receiver Body

Implicitthiscanbeusedinthebodyoflambdaexpressionwithreceiverwhenaccessingthefollowing:
• Instancemethods,fields,andaccessorsoflambdareceivertype(seeReceiverType);or
• Functionswithreceiver(seeFunctionswithReceiver)ofthesamereceivertype.
Inotherwords,prefixthis.insuchcasescanbeomitted. ThisfeatureisaddedtoArkTStoimproveDSLsupport. It
isrepresentedinthefollowingexamples:
class C {
1
name: string = ""
2
foo(): void {}
3
}
4
5
function process(context: (this: C) => void) {}
6
7
process(
8
(this: C): void => {
9
this.foo() // ok - normal call
10
11
foo() // ok - implicit 'this'
12
name = "Bob" // ok - implicit 'this'
}
13
)
14
Thesameappliesiflambdaexpressionwithreceiverisdefinedastrailinglambda(seeTrailingLambdas). Inthiscase,
lambdasignatureisinferredfromthecontext:
process() {
1
this.foo() // ok - normal call
2
3
foo() // ok - implicit 'this'
}
4
Theexampleaboverepresentstheuseofimplicitthiswhencallingafunctionwithreceiver:
function bar(this: C) {}
1
function otherBar(this: OtherClass) {}
2
3
process() {
4
5
bar() // ok - implicit 'this'
6
otherBar() // compile-time error, wrong type of implicit 'this'
}
7
If a simple name used in a lambda body can be resolved as instance method, field, or accessor of the receiver type,
andasanotherentityinthecurrentscopeatthesametime,thenacompile-timeerroroccurstopreventambiguityand
302 Chapter17. ExperimentalFeatures
ArkTSSpecification,Release1.2.0
improvereadability.
### 17.14 Trailing Lambdas

Thetrailinglambdaisaspecialformofnotationforfunctionormethodcallwhenthelastparameterofafunctionor
amethodisoffunctiontype, andtheargumentispassedasalambdausingtheBlock notation. Thetrailinglambda
syntacticallylooksasfollows:
class A {
1
foo (f: ()=>void) { ... }
2
}
3
4
let a = new A()
5
a.foo() { console.log ("method lambda argument is activated") }
6
// method foo receives last argument as the trailing lambda
7
Thesyntaxoftrailinglambdaispresentedbelow:
trailingLambdaCall:
( objectReference '.' identifier typeArguments?
| expression ('?.' | typeArguments)?
)
arguments block
;
Currently,noparametercanbespecifiedforthetrailinglambda,exceptareceiverparameter(seeLambdaExpressions
withReceiver). Otherwise,acompile-timeerroroccurs.
Ablockimmediatelyafteracallisalwayshandledastrailinglambda. Acompile-timeerroroccursifthelastparameter
ofthecalledentityisnotofafunctiontype.
Thesemicolon‘;’separatorcanbeusedbetweenacallandablocktoindicatethattheblockdoesnotdefineatrailing
lambda. Whencallinganentitywiththelastoptionalparameter(seeOptionalParameters),itmeansthatthecallmust
usethedefaultvalueoftheparameter.
function foo (f: ()=>void) { ... }
1
2
foo() { console.log ("trailing lambda") }
3
4
// 'foo' receives last argument as the trailing lambda
5
function bar(f?: ()=>void) { ... }
6
7
bar() { console.log ("trailing lambda") }
8
9
// function 'bar' receives last argument as the trailing lambda,
bar(); { console.log ("that is the block code") }
10
11
// function 'bar' is called with parameter 'f' set to 'undefined'
12
function goo(n: number) { ... }
13
14
goo() { console.log("aa") } // compile-time error as goo() requires an argument
15
goo(); { console.log("aa") } // compile-time error as goo() requires an argument
16
17.14. TrailingLambdas 303
ArkTSSpecification,Release1.2.0
Ifthereareoptionalparametersinfrontofanoptionalfunctiontypeparameter,thencallingsuchafunctionormethod
canskipoptionalargumentsandkeepthetrailinglambdaonly. Thisimpliesthatthevalueofallskippedargumentsis
undefined.
function foo (p1?: number, p2?: string, f?: ()=>string) {
1
console.log (p1, p2, f?.())
2
}
3
4
foo() // undefined undefined undefined
5
foo() { return "lambda" } // undefined undefined lambda
6
foo(1) { return "lambda" } // 1 undefined lambda
7
foo(1, "a") { return "lambda" } // 1 a lambda
8
304 Chapter17. ExperimentalFeatures
CHAPTER
EIGHTEEN
ANNOTATIONS
Annotationisaspeciallanguageelementthatchangesthesemanticsofthedeclarationtowhichitisappliedbyadding
metadata.
Declaringandusinganannotationisrepresentedintheexamplebelow:
// Annotation declaration:
1
@interface ClassAuthor {
2
authorName: string
3
}
4
5
// Annotation use:
6
@ClassAuthor({authorName: "Bob"})
7
class MyClass {/*body*/}
8
TheannotationClassAuthorintheexampleaboveaddsmetadatatotheclassdeclaration.
An annotation must be placed immediately before the declaration to which it is applied. An annotation can include
argumentsasintheexampleabove.
Foranannotationtobeused,thenameoftheannotationmustbeprefixedwiththecharacter‘@’(e.g.,@MyAnno). No
whitespaceandlineseparatorisallowedbetweenthecharacter‘@’andthename:
ClassAuthor({authorName: "Bob"}) // compile-time error, no '@'
1
@ ClassAuthor({authorName: "Bob"}) // compile-time error, space is forbidden
2
Acompile-timeerroroccursiftheannotationnameisnotaccessible(seeAccessible)attheplaceofuse. Anannotation
declarationcanbeexportedandusedinothermodules.
Multipleannotationscanbeappliedtoasingledeclaration:
@MyAnno()
1
@ClassAuthor({authorName: "John Smith"})
2
class MyClass {/*body*/}
3
### 18.1 Declaring Annotations

Declaringanannotationissimilartodeclaringaninterfacewherethekeywordinterfaceisprefixedwiththecharacter
‘@’.
305
ArkTSSpecification,Release1.2.0
Thesyntaxofannotationdeclarationispresentedbelow:
annotationDeclaration:
'@interface' identifier '{' annotationField* '}'
;
annotationField:
identifier ':' type constInitializer?
;
constInitializer:
'=' constantExpression
;
Asanyotherdeclaredentity,anannotationcanbeexportedbyusingthekeywordexport.
Typeintheannotationfieldisrestricted(seeTypesofAnnotationFields).
Thedefaultvalueofanannotationfield canbespecifiedbyusinginitializer asconstantexpression. Acompile-time
erroroccursifthevalueofthisexpressioncannotbeevaluatedatcompiletime.
Annotationmustbedefinedatthetoplevel. Otherwise,acompile-timeerroroccurs.
Annotationcannotbeextendedasinheritanceisnotsupported.
Thenameofanannotationcannotcoincidewiththenameofanotherentity:
@interface Position {/*properties*/}
1
2
class Position {/*body*/} // compile-time error: duplicate identifier
3
Anannotationdeclarationdefinesnotype,andnotypealiascanbeappliedtotheannotationorusedasaninterface:
@interface Position {}
1
type Pos = Position // compile-time error
2
3
class A implements Position {} // compile-time error
4
#### 18.1.1 Types of Annotation Fields

Thechoiceoftypesforannotationfieldsislimitedtothefollowing:
• NumericTypes;
• Typeboolean(seeTypeboolean);
• Typestring;
• Enumerationtypes(seeEnumerations);
• Arrayoftheabovetypes(e.g.,string[]),includingarraysofarrays(e.g.,string[][]).
Acompile-timeerroroccursifanyothertypeisusedasthetypeofanannotationfield.
306 Chapter18. Annotations
ArkTSSpecification,Release1.2.0
### 18.2 Using Annotations

Thefollowingsyntaxisusedtoapplyanannotationtoadeclaration,andtodefinethevaluesofannotationfields:
annotationUsage:
'@' qualifiedName annotationValues?
;
annotationValues:
'(' (objectLiteral | constantExpression)? ')'
;
Anannotationdeclarationisrepresentedintheexamplebelow:
@interface ClassPreamble {
1
authorName: string
2
revision: number = 1
3
}
4
@interface MyAnno{}
5
Ingeneral,annotationfieldvaluesaresetbyanobjectliteral. Inaspecialcase,annotationfieldvaluesaresetbyusing
anexpression(seeUsingSingleFieldAnnotations).
Allvaluesinanobjectliteralmustbeconstantexpressions. Otherwise,acompile-timeerroroccurs.
Theuseofannotationispresentedintheexamplebelow. Theannotationsinthisexampleareappliedtoclassdeclara-
tions:
@ClassPreamble({authorName: "John", revision: 2})
1
class C1 {/*body*/}
2
3
@ClassPreamble({authorName: "Bob"}) // default value for revision = 1
4
class C2 {/*body*/}
5
6
@MyAnno()
7
class C3 {/*body*/}
8
Annotationscanbeappliedtothefollowing:
• Top-LevelDeclarations;
• Classmembers(seeClassMembers)orinterfacemembers(seeInterfaceMembers);
• Typeusage(seeUsingTypes);
• Parameters(seeParameterListandOptionalParameters);
• Lambdaexpression(seeLambdaExpressionsandLambdaExpressionswithReceiver);
• LocalDeclarations.
Otherwise,acompile-timeerroroccurs:
function foo () @MyAnno() {} // wrong target for annotation
1
Repeatableannotationsarenotsupported,i.e.,anannotationcanbeappliedtoanentitynomorethanonce:
@ClassPreamble({authorName: "John"})
1
@ClassPreamble({authorName: "Bob"}) // compile-time error
2
class C {/*body*/}
3
18.2. UsingAnnotations 307
ArkTSSpecification,Release1.2.0
Whenusinganannotation,theorderofvalueshasnosignificance:
@ClassPreamble({authorName: "John", revision: 2})
1
// the same as:
2
@ClassPreamble({revision: 2, authorName: "John"})
3
Whenusinganannotation,allfieldswithoutdefaultvaluesmustbelisted. Otherwise,acompile-timeerroroccurs:
@ClassPreamble() // compile-time error, authorName is not defined
1
class C1 {/*body*/}
2
Ifafieldofanarraytypeforanannotationisdefined,thenitsvalueissetbyusingthearrayliteralsyntax:
@interface ClassPreamble {
1
authorName: string
2
revision: number = 1
3
reviewers: string[]
4
}
5
6
@ClassPreamble(
7
{authorName: "Alice",
8
reviewers: ["Bob", "Clara"]}
9
)
10
class C3 {/*body*/}
11
Ifsettingannotationpropertiesisnotrequired,thenparenthesescanbeomittedaftertheannotationname:
@MyAnno
1
class C4 {/*body*/}
2
#### 18.2.1 Using Single Field Annotations

Ifannotationdeclarationdefinesonlyonefield,thenitcanbeusedwithashortnotationtospecifyjustoneexpression
insteadofanobjectliteral:
@interface deprecated{
1
fromVersion: string
2
}
3
4
@deprecated("5.18")
5
function foo() {}
6
7
@deprecated({fromVersion: "5.18"})
8
function goo() {}
9
Ashortnotationandanotationwithanobjectliteralbehaveinexactlythesamemanner.
308 Chapter18. Annotations
ArkTSSpecification,Release1.2.0
### 18.3 Exporting and Importing Annotations

Anannotationcanbeexportedandimported. However,afewformsofexportandimportdirectivesaresupported.
Anannotationdeclarationtobeexportedmustbemarkedwiththekeywordexportasfollows:
// a.ets
1
export @interface MyAnno {}
2
Ifanannotationisimportedasapartofanimportedmodule,thentheannotationisaccessedbyitsqualifiedname:
// b.ets
1
import * as ns from "./a"
2
3
@ns.MyAnno
4
class C {/*body*/}
5
Unqualifiedimportisalsoallowed:
// b.ets
1
import { MyAnno } from "./a"
2
3
@MyAnno
4
class C {/*body*/}
5
Anannotationisnotatype. Usingexport typeor import typenotationstoexportorimportannotationsisfor-
bidden:
import type { MyAnno } from "./a" // compile-time error
1
Annotationsareforbiddeninthefollowingcases:
• Exportdefault,
• Importdefault,
• Renameinexport,and
• Renameinimport.
import {MyAnno as Anno} from "./a" // compile-time error
1
### 18.4 Ambient Annotations

Thesyntaxofambientannotationsispresentedbelow:
ambientAnnotationDeclaration:
'declare' annotationDeclaration
;
Suchadeclarationdoesnotintroduceanewannotationbutprovidestypeinformationthatisrequiredtousethean-
notation. Theannotationitselfmustbedefinedelsewhere. Aruntimeerroroccursifnoannotationcorrespondstothe
ambientannotationusedintheprogram.
18.3. ExportingandImportingAnnotations 309
ArkTSSpecification,Release1.2.0
Anambientannotationandtheannotationthatimplementsitmustbeexactlyidentical,includingfieldinitialization:
// a.d.ets
1
export declare @interface NameAnno{name: string = ""}
2
3
// a.ets
4
export @interface NameAnno{name: string = ""} // ok
5
Thecodeintheexamplebelowisincorrectbecausetheambientdeclarationisnotidenticaltotheannotationdeclaration:
// a.d.ets
1
export declare @interface VersionAnno{version: number} // initialization is missing
2
3
// a.ets
4
export @interface VersionAnno{version: number = 1}
5
Anambientdeclarationcanbeimportedandusedinexactlythesamemannerasaregularannotation:
// a.d.ets
1
export declare @interface MyAnno {}
2
3
// b.ets
4
import { MyAnno } from "./a"
5
6
@MyAnno
7
class C {/*body*/}
8
Ifanannotationisappliedtoanambientdeclarationinthe.d.etsfile(seetheexamplebelow),thentheannotationis
tobeappliedtotheimplementationdeclarationmanually, becausetheannotationisnotautomaticallyappliedtothe
declarationthatimplementstheambientdeclaration:
// a.d.ets
1
export declare @interface MyAnno {}
2
3
@MyAnno
4
declare class C {}
5
### 18.5 Standard Annotations

StandardannotationisanannotationthatisdefinedinStandardLibrary,orimplicitlydefinedinthecompiler(built-in
annotation). Standardannotationisusuallyknowntothecompiler. Itmodifiesthesemanticsofthedeclarationitis
appliedto.
Anannotationthatannotatesadeclarationofanotherannotationiscalledmeta-annotation.
310 Chapter18. Annotations
ArkTSSpecification,Release1.2.0
#### 18.5.1 Retention Annotation

@Retentionisastandardmeta-annotationthatisusedtoannotateadeclarationofanotherannotation. Acompile-time
erroroccursifitisusedinotherplaces.
Theannotationhasasinglefieldpolicyoftypestring. Itistypicallyusedasfollows:
@Retention({policy: "RUNTIME"})
1
@interface MyAnno {} // this annotation uses "RUNTIME" policy
2
3
@MyAnno //
4
class C {}
5
Thevalueofthisfielddeterminesatwhichpointanannotationisused,anddiscardedafteruse. Theretentionpolicies
canbeofthreetypes:
• “SOURCE”
Annotationsthatuse“SOURCE”policyareprocessedatcompiletime,andarediscardedaftercompilation;
• “BYTECODE”
Metadata specified in annotations that use “BYTECODE” policy are saved into the bytecode file, but are dis-
cardedatruntime.
• “RUNTIME”
Metadataspecifiedinannotationsthatuse“RUNTIME”policyaresavedintothebytecodefile,areretainedand
canbeaccessedatruntime.
Thedefaultretentionpolicyis“BYTECODE”.
Acompile-timeerroroccursifanyotherstringliteralisusedasthevalueof policyfield.
As@Retentionhasasinglefield,itcanbeusedwithashortnotation(seeUsingSingleFieldAnnotations)asfollows:
@Retention("SOURCE")
1
@interface Author {name: string} // this annotation uses "SOURCE" policy
2
### 18.6 Runtime Access to Annotations

Foranannotationwithretentionpolicy (seeRetentionAnnotation)BYTECODEor RUNTIMEanabstractclasswiththe
nameoftheannotationisimplicitlydeclared. Allfieldsofthisclassarereadonly. Ifafieldisofanarraytype,the
arraytypeisalsoreadonly.
Forthefollowingannotation:
@Retention("RUNTIME")
1
@interface MyAnno {
2
name: string
3
attrs: number[]
4
}
5
–theabstractclassisdeclared:
18.6. RuntimeAccesstoAnnotations 311
ArkTSSpecification,Release1.2.0
abstract class MyAnno {
1
readonly name: string
2
readonly attrs: readonly number[]
3
}
4
Theuseofsuchaclassisrepresentedinfollowingexample:
@MyAnno({name: "someName", attr: [1, 2]})
1
class A {}
2
3
let my: MyAnno = // call of reflection library to get instance of annotation for type A
4
console.log(my.name) // output: someName
5
312 Chapter18. Annotations
CHAPTER
NINETEEN
STANDARD LIBRARY
The Standard Library of the ArkTS language defines the required set of types, variables, constants, functions, and
annotationsthatprovideAPIsforeffectiveandconvenientprogramming.
TheStandardLibraryhastwoparts: thecommonpartprovidesTypeScriptcompatibility,andtheArkTS-specificpart
addsmoreadvancedfeatures.
A detailed description of all elements of the standard library is covered in a separate document that is a part of the
ArkTSdistributionpackage.
313
ArkTSSpecification,Release1.2.0
314 Chapter19. StandardLibrary
CHAPTER
TWENTY
IMPLEMENTATION DETAILS
Importantimplementationdetailsarediscussedinthissection.
### 20.1 Import Path Lookup

Ifanimportpath<some path>/nameisresolvedtoapathinthefolder‘name’,thenthecompilerexecutesthefollowing
lookupsequence:
• Ifthefoldercontainsthefileindex.ets,thenthisfileisimportedasamodulewritteninArkTS;
• Ifthefoldercontainsthefileindex.ts,thenthisfileisimportedasamodulewritteninTypeScript.
### 20.2 Modules in Host System

Modulesarecreatedandstoredinamannerthatisdeterminedbythehostsystem. Theexactmannermodulesarestored
inafilesystemisdeterminedbyaparticularimplementationofthecompilerandothertools.
Asimpleimplementationstoreseverymoduleinasinglefile.
### 20.3 Getting Type Via Reflection

TheArkTSstandardlibrary(seeStandardLibrary)providesapseudogenericstaticmethod Type.from<T>()tobe
processedbythecompilerinaspecificwayduringcompilation. Acalltothismethodallowsgettingavalueoftype
TypethatrepresentstypeTatruntime.
let type_of_int: Type = Type.from<int>()
1
let type_of_string: Type = Type.from<string>()
2
let type_of_number: Type = Type.from<number>()
3
let type_of_Object: Type = Type.from<Object>()
4
5
class UserClass {}
6
let type_of_user_class: Type = Type.from<UserClass>()
7
8
(continuesonnextpage)
315
ArkTSSpecification,Release1.2.0
(continuedfrompreviouspage)
interface SomeInterface {}
9
let type_of_interface: Type = Type.from<SomeInterface>()
10
IftypeTusedastypeargumentisaffectedbyTypeErasure,thenthefunctionreturnsvalueoftypeTypeforeffective
typeof TbutnotforTitself:
let type_of_array1: Type = Type.from<int[]>() // value of Type for Array<>
1
let type_of_array2: Type = Type.from<Array<number>>() // the same Type value
2
### 20.4 Ensuring Module Initialization

TheArkTSstandardlibrary(seeStandardLibrary)providesatop-levelfunctioninitModule()withoneparameter
of string type. A call to this function ensures that the module referred by the argument is available, and that its
initialization(seeStaticInitialization)isperformed. Anargumentmustbeastringliteral. Otherwise,acompile-time
erroroccurs.
Thecurrentmodulehasnoaccesstotheexporteddeclarationsofthemodulereferredbytheargument. Ifsuchmodule
isnotavailableoranyotherruntimeissueoccursthenaproperexceptionisthrown.
initModule ("@ohos/library/src/main/ets/pages/Index")
1
### 20.5 Generic and Function Types Peculiarities

Thecurrentcompilerandruntimeimplementationsusetypeerasure. Typeerasureaffectsthebehaviorofgenericsand
functiontypes. Itisexpectedtochangeinthefuture. Aparticularexampleisprovidedinthelastbulletpointinthelist
ofcompile-timeerrorsinInstanceOfExpression.
### 20.6 Keyword struct and ArkUI

ThecurrentcompilerreservesthekeywordstructbecauseitisusedinlegacyArkUIcode. Thiskeywordcanbeused
asareplacementforthekeywordclassinClassDeclarations. Classdeclarationsmarkedwiththekeywordstruct
areprocessedbytheArkUIpluginandreplacedwithclassdeclarationsthatusespecificArkUItypes.
316 Chapter20. ImplementationDetails
ArkTSSpecification,Release1.2.0
### 20.7 OutOfMemoryError for Primitive Type Operations

The execution of some primitive type operations (e.g., increment, decrement, and assignment) can throw
OutOfMemoryError (see Error Handling) if allocation of a new object is required but the available memory is not
sufficienttoperformit.
### 20.8 Make a Bridge Method for Overriding Method

Situations are possible where the compiler must create an additional bridge method to provide a type-safe call for
theoverridingmethodinasubclassofagenericclass. Overridingisbasedonerasedtypes(seeTypeErasure). The
situationisrepresentedinthefollowingexample:
class B<T extends Object> {
1
foo(p: T) {}
2
}
3
class D extends B<string> {
4
foo(p: string) {} // original overriding method
5
}
6
Intheexampleabove,thecompilergeneratesabridgemethodwiththenamefooandsignature(p: Object). The
bridgemethodactsasfollows:
• Behavesasanordinarymethodinmostcases,butisnotaccessiblefromthesourcecode,anddoesnotparticipate
inoverloading;
• Appliesnarrowingtoargumenttypesinsideitsbodytomatchtheparametertypesoftheoriginalmethod,and
invokestheoriginalmethod.
Theuseofthebridgemethodisrepresentedbythefollowingcode:
let d = new D()
1
2
d.foo("aa") // original method from 'D' is called
let b: B<string> = d
3
b.foo("aa") // bridge method with signature (p: Object) is called
4
// its body calls original method, using (p as string) to check the type of the argument
5
Moreformally,abridgemethodm(C1, ..., Cn)iscreatedinD,inthefollowingcases:
• ClassBcomprisestypeparametersB<T1extends C1, ..., Tnextends Cn>;
• SubclassDisdefinedasclass D extends B<X1, ..., Xn>;
• MethodmofclassDoverridesmfromBwithtypeparametersinsignature,e.g.,(T1, ..., Tn);
• Signatureoftheoverriddenmethodmisnot(C1, ..., Cn).
20.7. OutOfMemoryErrorforPrimitiveTypeOperations 317
ArkTSSpecification,Release1.2.0
318 Chapter20. ImplementationDetails
CHAPTER
TWENTYONE
GRAMMAR SUMMARY
literal: Literal;
identifier: Identifier;
indexType: 'number';
type:
annotationUsage?
( typeReference
| 'readonly'? arrayType
| 'readonly'? tupleType
| functionType
| functionTypeWithReceiver
| unionType
| keyofType
| StringLiteral
)
| '(' type ')'
;
typeReference:
typeReferencePart ('.' typeReferencePart)*
;
typeReferencePart:
identifier typeArguments?
;
arrayType:
type '[' ']'
;
319
ArkTSSpecification,Release1.2.0
320 Chapter21. GrammarSummary
CHAPTER
TWENTYTWO
CONTRIBUTORS
Languagedesignlead:
• NedoriaAleksei
Contributors:
• BronnikovGeorgy
• GavrinEvgeny
• HuoQingyi
• KanatovAlexey
• NedoriaAleksei
• OlshevskyVladimir
• PavlyukAlexander
• PeiJiajun
• PolyakovAlexander
• PukhovVsevolod
• QiuYu
• RubanovVladimir
• SoldatovAnton
• SolomennikovDmitry
• TrubenkovDmitrii
• VelikanovMichael
• XianYuqiang
• ZouevEvgeniy
Technicalwriter:
• BaranovDmitry
321
ArkTSSpecification,Release1.2.0
322 Chapter22. Contributors
INDEX
A 190,195,200–202,254,295,299,302,303
abrupt completion, 90–92, 95, 102, 106, 111, 113, accessor declaration,100,106,177,184,217,299
122,123,141–144,148,153,164,165,276 accessor modifier,189,190
abstract,186 accessor with receiver,217,295,299
abstract class,98,168,169,172,186,312 accessor with receiver declaration,299
abstract concept,2
addition,13,130
abstract data structure,2 additive expression,29,83,130,150
abstract declaration,3,202 additive operator,29,30,130,131,150
abstract function,268,278
alias,23,24,27,38,41,45,55,56,169,198,216,287,
288
abstract keyword,293
abstract method,98,108,169,171,172,186,187,195
alignment,137,264
abstract method call,108
allocation,148,317
abstract modifier,168,169,185–187,189 alpha-numeric character,214
abstract notion,2
ambient,229
abstract symbol,3 ambient accessor declaration,232
abstraction,2 ambient annotation,310
access,36,38,40,47,53,54,65,78,79,91,105,106, ambient call signature,233
110, 111, 113, 141, 144, 164, 176–182, 191, ambient call signature declaration,233
194, 195, 198, 202, 203, 211, 212, 216, 217, ambient class,233–235
219, 221–223, 226, 227, 235, 236, 253, 254, ambient class declaration,232,233
260, 261, 263, 273, 275, 279, 284, 296, 297, ambient constant,230
302,305,309,311,316,317 ambient constructor,229
access constructor,88 ambient constructor declaration,232
access expression,142 ambient context,230,233,234,236
access modifier, 54, 167, 177, 178, 189, 191, 194, ambient declaration,217,229,282,310
202,254,285 ambient field declaration,232
accessibility,51,53,54,65,74,79,99,106,148,159, ambient function,229,230
169, 171, 176–178, 180, 191, 194, 195, 198, ambient function declaration,230
202, 203, 212, 216–218, 221–223, 226, 236, ambient indexer,234
254,275,279,283,296,297,305 ambient indexer declaration,233
accessible,260 ambient interface,234
accessible constructor,178,194 ambient interface declaration,234,235
accessible declaration,217,222,236 ambient iterable,234
accessible entity,54 ambient iterable declaration,234,235
accessible function,284 ambient method,229,232
accessible interface type,171 ambient method declaration,232
accessible member,195 ambient namespace,222,235,236
accessible member field,99,106 ambient namespace declaration,235,236
accessible method,285 ambient overload function,231
accessible scope,53 ambient overload function declaration,231
accessible type,178 AND operator,138
accessor, 46, 100, 101, 106, 167, 173, 175–177, 184,
annotation,26,35,57–59,147,155,159,176,188,200,
323
ArkTSSpecification,Release1.2.0
217,238,268,282,301,305–312 73,76,77,82,96,99,117,141,142,163,165,
annotation declaration,305–310 197,238,240,249,251,273,275,279,282
annotation field,306,307 assignable type,65,73,76,77,251
annotation name,308 assignment, 33, 38–40, 42, 47, 49, 57, 61, 81, 84, 89–
anonymous class,100,102 92,96,103,113,141–144,159,163,180–182,
anonymous type,27,55,56 204,238,249,263,275,317
any,24 assignment context,28,81
Any type,45 assignment expression,58,141–144
any type,68 assignment operator,57,91,141,143
API,269 assignment-like context,81,84,238–240
arbitrary large integer,36 assignment-like contexts,58
arbitrary signature,281 associativity,91,126,130,138,140
argument, 42, 60–64, 88, 92, 103, 104, 109, 114, 194, asymmetric relationship,249
227, 239, 269, 274, 281, 287, 295, 302, 304, async function,75,268,269,278
305,316 async lambda,268
argument expression,83 async mark,147
argument type,70,177,251,317 async method,186,268,279
arithmetic operator,83 async modifier,186,230,268,271
ArkUI code,316 async type,66
ArkUI plugin,316 asynchronous API,269
ArkUI type,316 asynchronous launch,271
array,24,27,32,38,39,55,58,61,67,68,71,73,90, asynchronous operation,269
92, 95–97, 104, 111, 114, 141, 143, 158, 240, asynchronous programming,267
247,251,271,274–276,306,316 automatic transition,2
array access,111 available memory,317
array access expression,90 await expression,269
array argument,63 await operator,91
array bounds checking,207 awaited,75
array creation,271,276
array creation expression,114,275,276 B
array declaration,38,273 backslash,19
array dimension,275 backslash character,214
array element,32,38,40,56,81,90,95–97,110,142– backspace,19
144,247,273,275 backtick,20,145
array element type,90,247 backward compatibility,268
array indexing,110 balanced braces,154
array indexing expression,90,110,111,142,143 base,129,250
array initialization,96 base class,169,183,194,207,249,256
array initializer,95 base type,84,249,257
array instance,37,114,274,275 base URL,214
array length,3,37–39,90,95,111,142,143,273 basic coroutine,270
array literal, 45, 47, 81, 89, 95–97, 103, 116, 117, BigInt,28
237,252,271,273,275,308 bigint,24,28,29,131
array literal expression,95 bigint comparison,133
array of arrays,276 bigint literal,18,36
array operation,38 bigint operand,133
array reference expression,90,110,142 bigint type,32,36,83,125,131,133,135,139
array reference subexpression,143 binary,14
array size,271 binary expression,121
array type,3,23,25,26,32,37,38,61–63,72,95,103, binary numeric expression,239
110,240,249,251,271,273,298,308,311 binary operation,143,144
array value,37 binary operator,30,82,91,126–131,239
assign,238,273 bind all,54
assignability, 28, 38, 40, 41, 57, 58, 62, 63, 65, 68, binding,210–213,215,216,224

---

# 324 Index

# 324 Index
ArkTSSpecification,Release1.2.0
bitwise AND operand,139 call parameter type,96
bitwise complement,125 call site,104,260,283,291
bitwise complement expression,125,126 callable class type,280
bitwise complement operator,29,30,125 callable type,233,280,281,286
bitwise exclusive OR operand,139 callback,269
bitwise expression,83,138,139 callee,109
bitwise inclusive OR operand,139 caller scope,165
bitwise logical AND operator,132 candidate,260
bitwise operator,91,138,150 captured by lambda,148,149
block, 54, 60, 107, 108, 148, 154, 156, 161, 163, 164, captured variable,148,149
187,188,293,294,303 carriage return character,10
block notation,303 case sensitivity,214
block of code,191 cast,29,31,116
block scope,54,155,156 cast conversion,118
block statement,154 cast expression,48,90,96,116,117,150,261
body,54,60,185,202 cast operator,29,30,91,116
Boolean,31 casting conversion,4,86,96,150,254
boolean,29,31,49,66,82,115,246 catch clause,163–165
boolean comparison,134 catch identifier,164
Boolean literal,18 chaining,91
boolean logic,264 chaining operator,88,107–110,113,144
boolean logical expression,139 char,14,49
boolean operand,139,140 char literal,272
boolean operator,139 char type,272
boolean relational operator,134 character,3,9,35,36,272
boolean type,28,30,31,65,125,132,134,135,138– character literal,272
140,145,155,157,264,306 character type,28
boolean value,145 check,117,182,251
bound,245 circular dependency,181
bound entity,212,215 circular reference,43
bounded instance,137 class,27,32,40,47,51,53,67–71,73,74,76,88,93–
bounded object,137 95, 97–99, 102, 104–108, 110, 114, 115, 135,
brace,95 161, 168–173, 175–182, 184, 185, 187, 188,
bracket,95,110 190, 193–195, 197–199, 201, 207, 217, 245,
break,162 254, 256, 257, 262, 263, 271, 275, 277, 279,
break statement,156,159,160,162 280, 287–289, 291, 293–295, 297, 301, 302,
bridge method,254,317 307
built-in annotation,310 class accessor,184,188
built-in array,27 class accessor declaration,175,188
built-in getter,76 class body,167,176–179,192,194
built-in setter,76 class constructor,167,180,255
built-in type,36,38,273 class declaration, 27, 55, 167, 168, 171, 176, 179,
byte,28,29,49,84,86 181,184,195,293,305,307,316
bytecode,311 class declaration body,184
bytecode file,311 class declaration scope,177
class extension,169,242,293
C class extension clause,169
call,63,88,91,103,107–109,184,194,212,219,226, class field,99,171,177
260, 263, 270, 274, 280, 281, 283, 288, 289, class fields,180
296,302,303,310,316 class implementation clause,171
call argument,88,109,251 class inheritance,271
call context,81 class instance, 54, 92, 97, 102, 148, 176, 177, 179–
call expression,148,280 181,191,233,234
call method,181 class instance creation expression,114,115
Index 325
ArkTSSpecification,Release1.2.0
class instance expression,114 305–308,311,316
class instance method,65 compile-time feature,2
class instantiation,191 compile-time polymorphism,259
class interface,271 compile-time warning,135,229,259
class iterator,158 compile-time-error,135
class keyword,316 compiler,23,56,66,103,112,181,182,192,213,214,
class level scope,4,54 227,253,254,278,279,310,315–317
class member,53,54,167,176–178,284 compiler environment,214
class method, 172, 176, 184, 190, 232, 261, 268, 282, compiler-known signature,278,279
284 complement expression,125
class method declaration,184 complement operator,31
class method overload declaration,291 completion,122,207
class name,168,198 completion failure,207
class type,23,25,32,43,46,73,76,77,98,99,104– compliance,85,86
106, 116, 168, 169, 171, 253, 257, 276, 280, component programming,2
281,293,298 composite literal context,81
class variable,253 compound assignment expression,143
class-composite context,99 compound assignment operator,143,144
class-level scope,167 compound-assignment operator,91
clause,169 concatenation,30,31,81,145
closure,240 concatenation operator,36
code readability,252 concrete method,186
comma,13 concurrency,267,269,271
comma-separated argument expression,92 concurrent execution,263
comma-separated list,98 conditional evaluation,139
command-line argument,228 conditional expression,125,155,253
comment,2,4,9,10,21 conditional operator,29,30,91,150
common subset,1 conditional-and expression,83,139,264,265
commutative operation,126,130 conditional-and operator,31,121,139,150
commutative operator,134,138 conditional-or expression,83,140,264,265
comparison,13,31,133–135 conditional-or operator,31,121,140,150
comparison operator,29,30 configuration file,214
compatibility, 24, 28, 36, 38, 40, 48, 68, 78, 89, 97, console,209
109, 162, 202, 204, 213, 220, 229, 233–235, const,159
251,259,263,268,273,280,282,300 const declaration,154
compatible code,280 const enum,203
compatible expression,89 const enum type,262
compilation,110,195,214,275,316 const keyword,229,235
compilation environment,214 const modifier,203
compilation tool,263 constant, 4, 29, 30, 51, 53, 58, 81, 84, 85, 103, 162,
compile time,23,89,107,118,150,180,261,263,275, 203–205,217,220,252,276
282,288,297,306,311 constant declaration, 4, 17, 58, 81, 217, 225, 230,
compile time error,273 238,252
compile type,259 constant expression,40,89,116,130,150,203,204,
compile-time error,4 237,252,275,306
compile-time warning,4 constant field,180
compile-time error,16,17,33,38–41,43,44,46,47, constant value,134
52,56,57,59–62,65,66,69–78,82,88,89,93, constant variable,218,224
94,96–110,112–118,121–125,127–134,136, constant-time operation,38,273
138–141, 144, 145, 147, 148, 155–163, 168– constraint,67,68,73,89,107,239,245,257,258,262
173, 175, 179, 181–194, 198–200, 202–204, construct,1,26,271
209–211, 214, 216–220, 223, 225, 226, 229, constructed value,77
230, 236–239, 250, 252, 254–257, 268, 274– constructor,29,30,60,62,81,102–104,106,114,115,
276, 278–290, 292–294, 296–300, 302, 303, 120, 161, 163, 167, 168, 176–178, 181, 191,

---

# 326 Index

# 326 Index
ArkTSSpecification,Release1.2.0
193–195, 229, 251, 254, 255, 259, 271, 273– D
276,280,282,289,293,294,301
data analysis,267
constructor body,115,161,191–195,229 data entity,253
constructor call,81,92,115,191–195,251,255 data member,179
constructor call statement,104 data race,269
constructor declaration,181,191,194,293,294 data type,49
constructor keyword,191 database,267
constructor name,294 deadlock,263
constructor overload,176 deallocation,2
constructor overload declaration,289,294 decimal,14,18,82
constructor overloading,271 decimal form,30
constructor parameter,191 decimal number,17
constructor type,178 declaration,21,43,51,53–55,57,59,74,93,158,159,
contained expression,104 171, 176, 177, 182–186, 188, 197, 198, 202,
container,78
211, 216–218, 220, 222–226, 229, 230, 236,
context,12,41,55,74,81,82,84,89,95–100,104,105,
238, 249, 253, 277, 285–287, 289, 295, 297,
113, 148, 155, 183, 214, 229, 237–240, 252,
305–307,310–312,316
253,255,259,269,302
declaration annotation,311
context-free grammar,4 declaration body,154
context-free grammar,2 declaration name,223
contiguous memory location,38 declaration scope,52,167,176,200,211,212,215
continue statement,156,160 declare,229
contravariance,70,246,247,249,250,258
declared class member,167
contravariance pattern,190 declared entity,52,306
contravariant,70,257
declared function,93
contravariant parameter,257 declared interface,198
contravariant parameter type,257 declared name,218
contravariant return type,247,257 declared type,104,229,235
contravariant type parameter,262 declaring class,178
control,153,188,260
decrement,113,150,317
control transfer,159–163 decrement expression,122,123
conversion, 31, 41, 44, 48, 61, 81–86, 96, 110, 122–
decrement operator,29–31,89,91,122,123,150
125, 128, 130, 131, 133, 136, 139, 142, 143,
decrementation,122,123
145,204,205,249,252,275
default,69,99,227
converted type,133,136 default constructor,194,195
convertibility,123,124,139
default export directive,217,218
convertible expression,122 default implementation,235,294
convertible type,122–125,130,133,136 default keyword,211,235
core,267
default method,294
coroutine,87,88,263,267–271
default target,218
coroutine stack,165 default type,67,69,239
covariance,70,246,247,249,250,257
default value,48,57,61,101,180,182,187,230,263,
covariance pattern,190 274–276,303
covariant,70
definite assignment assertion,182
covariant parameter type,257 delimiter,2
covariant return type,247,257 denormalizaton,31
covariant type parameter,262 denormalized number,31
creation,197
denormalized value,31
creation expression,92 derived class, 54,169, 178,207, 256, 257,271, 295,
cross-platform development,2 297
curly brace,98,145 derived class constructor,255
custom synchronization,269 derived interface,295
cyclic dependency,57 derived type,47,249
difference type,248
Index 327
ArkTSSpecification,Release1.2.0
dimension expression,275,276 entry point function,227,228
direct call expression,104 enum,204,217,271
direct extension,197 enum constant,203,204
direct implementation,197 enum declaration,55
direct subclass,169,170,263 enum member,54
direct subinterface,198 enum type,32
direct superclass,169,177,195 enumeration,27,28,169,203,205,262
direct superinstance,177 enumeration base type,204,262
direct superinterface,42,171,195,198,200,202, enumeration constant,84,134,203–205,276,277
245 enumeration constant value,134,204
direct supertype,240,245 enumeration declaration,27,203
directive,210,223,224 enumeration integer value,134,204
dispatch,107,263 enumeration method,271,276
distinct argument,73 enumeration relational operator,134
distinct generic declaration,73 enumeration string value,134
distinct type,76,77 enumeration type,23,25,28,48,82,84,85,134,135,
distinguishable functions,53 150,203–205,276,277,306
dividend,127–129 enumeration type constant,150
division,127,128 enumeration type declaration,229,235
division operator,29,127,128 environment,165
divisor,127–129,164 environment variable,214
do statement,157,160,264 equality,35,128,136
dot operator,54 equality expression,83,134,135,137,150
dot-separated name,92 equality operator,29,91,134,135,137,150,272
double,28,30,49 erased type,317
double infinity,85 error, 29, 31, 33, 90–92, 127, 129, 131, 148, 153, 154,
double NaN,85 163–165,182,195,207,208,226,275,317
double quotes,19 error handling,207
double type,85 error object,90,163
DSL support,302 error situation,208
dual semantics,35 escape character,20
dynamic dispatch,107,263,278 escape sequence,19,272
dynamically created object,2 evaluation, 87–92, 95, 102, 103, 106, 109, 111, 113,
dynamically dispatched overriding,2 115, 116, 118, 120–123, 127, 134, 135, 139–
145, 147–150, 153, 156–158, 161, 162, 180,
E 181,276,278
effective type,117,261,262 evaluation result,218
element type,38 exception,263,316
else-block,156 exclusive OR operator,138
embedded expression,145,146 executable code,184,229
embedded namespace,220,221,236 execution, 90, 95, 102, 148, 153–155, 157, 160–162,
embedded type,74 164,165,186,192,194,207,227,261
empty body,187,293 execution path,65,192
empty string,264 execution transfer,162
enclosing context,155 exit condition,160
enclosing statement,160 explicit call,280
end marker,3 explicit constructor call,194
ensure-not-nullish expression,48,120 explicit initialization,48
entity, 51, 53, 54, 63, 67, 92, 93, 173, 201, 209–212, explicit instantiation,67
215, 216, 219, 224, 229, 235, 236, 252–254, exponent,129
259, 260, 263, 282, 283, 290, 300, 303, 306, exponentiation,91,129
308 export,54,210–212,216–220,223–225,309
entity declaration,53 export annotation,309
entry point,227,228 export default,309

---

# 328 Index

# 328 Index
ArkTSSpecification,Release1.2.0
export directive,218,223,224,309 file system,315
export function,221 filesystem,214
export keyword,306,309 final class,168,271,293
export modifier,217 final keyword,293
export namespace,222 final method,187,189,271,293
export target,218 final modifier,168,169,184–186
export type,213,224,309 finally block,164
exported declaration,217,218,220,223 finally clause,163,164
exported entity,51,54,93 finite value,127,128,131,133
expression,3,4,23,35,54,61,66,78,81–84,87–92, first-match algorithm,260
95, 97–99, 101–104, 108–110, 113–116, 118, fit into(v.),4
120–126, 130, 132, 139–141, 143–145, 148, fixed array type,23
150, 154–159, 161–163, 180, 184, 191, 193, fixed-size array type,4
203, 204, 218, 226, 237–240, 251, 252, 264, fixed-size array,37,90,240,247,273
269, 275, 276, 280, 282, 289, 294, 295, 300, fixed-size array argument,64
306–308 fixed-size array type,32,64,97,247,273
expression evaluation,90 flexibility,278,295
expression statement,154,226 float,28,30,49,84
expression type, 66, 82, 85, 89, 90, 108, 114, 139, float infinity,85
162,264 float NaN,85
expression value,81,157,162 float type,85
extended conditional expression, 125, 145, 157, float zero,85
264 floating-point addition,130
extended equality,137 floating-point arithmetic,130
extended exponent,142 floating-point calculation,91
extended semantics,140,264 floating-point comparison,133
extends clause,169,198,293 floating-point division,127,128
extends graph,169,198 floating-point equality test,136
extends keyword,68 floating-point expression,31
extends Object clause,169 floating-point infinity,85,86
extension,197–199,214,293 floating-point literal,17,237
extension clause,192,242 floating-point number,30,31,124
floating-point operand,86,128,131,133,137
F floating-point operation,30,31,127,128,131
factory,281 floating-point operator,31
factory parameter,281 floating-point remainder,129
field, 46, 51, 75, 81, 99, 100, 102, 105, 106, 110, 113, floating-point remainder operation,128,129
141, 144, 167, 173, 175–177, 179–184, 188, floating-point subtraction,131
189,197,200,201,299,302,303,308,311 floating-point type,28,30,31,38,82,84,86,127,
field access,106,113,144,180,261 128,131,275
field access expression,48,105,106,113,180 floating-point value,31,124,133,137
field annotation,308 floating-type multiplication,126
field declaration,81,177,179,180 flush to zero,31
field initialization,180,183,310 folder,214,315
field initializer,168,180–182,192,194 for statement,155,158,160,264
field modifier,179 for-of loop,158
field name,79 for-of statement,155,158,160,279
field overriding,183 for-of type annotation,159
field type,99,141 for-of type statement,282
field value,182,188 for-variable,282
field with late initialization, 179, 181, 182, form feed,10,19
192 formal parameter,81,147
file,214,315 fractional part,275
file path,214
Index 329
ArkTSSpecification,Release1.2.0
function,27,33,34,40,51,55,57,60,62–69,71,73, generic type, 4, 27, 34, 35, 56, 69, 70, 73, 101, 115,
74, 81, 93, 96, 103, 104, 109, 136, 137, 155, 245,249,262
160–164, 169, 217, 220, 226, 227, 229, 230, genericity,2
238, 251–254, 259, 260, 263, 270, 271, 277, get-accessor,189,299
278, 282–284, 290, 292, 295, 298, 299, 301, getter,76,77,173,188–190,200–202,299
304,307,316 getter body,189
function body,60,65,148,161,228–230,268,292 getter parameter,190
function body declaration,54 goal symbol,2,3,4
function call, 39, 40, 48, 53, 60, 61, 65, 81, 89, 92, gradual underflow,31
108, 109, 113, 251, 261, 263, 283, 295, 297, grammar,5
299,303,304 grammar production,3
function call expression,65,108,109 grammar rule,3,88
function declaration,4,54,60,147,217,230,284,
295 H
function increment,178 hard keyword,12
function name,54,277,295 hardware,267
function object,42,137 header,185
function overload,284 hexadecimal,14,19
function overload declaration,231,284 hidden field,173,175
function overloading,271 hidden member,197
function parameter,57,65 hiding,197
function reference,93,290 high-level language,2
function return type,66,252 high-level sequence,192
function scope,4,54 horizontal tab,19
function signature,40,93 horizontal tabulation,10
Function type,42 host system,315
function type,23,25,26,32,40–42,71,72,108,135,
147, 148, 246, 257, 295, 298–300, 302–304, I
316
identifier, 2, 10–13, 26, 27, 51, 60, 61, 98, 99, 106,
function type equality operator,137 113, 156, 160, 162, 168, 179, 184, 188, 191,
function type parameter scope,4,54 198,201,211,212,224,284,285
function type with receiver,25,299–301 identity,249
function types conversion,4 identity conversion,84
function with receiver, 104, 217, 295–297, 299, IEEE 754,30,31,84–86,126–131,133,136
302
if statement,155,156,253,264
function with receiver declaration,295 immutable variable,155
functional object,109 implementation, 30, 31, 66, 136, 167, 169, 171–175,
functionality,267,271,295
183, 184, 186, 187, 190, 191, 197–199, 201,
202, 214, 233, 234, 236, 242, 254, 255, 271,
G
278,279,288,291,293–295,310,315
general import,213 implementation clause,242
generic,2,4,67,69,73,74,89,198,249,257,261,283, implementation method,187
300,316 implementing,167
generic class,27,68,70,71,168,208,245,278,317 implements clause,171
generic class declaration,171 implicit conversion,17,145,249
generic declaration,67,68,73,198 import,54,209,211,213–218,224–226,284,309,310
generic entity,71 import annotation,309
generic function,60,68,74,93,297 import binding,210–215,217
generic instantiation, 67, 68, 71, 73, 93, 94, 115, import declaration,210,215
198,252,283 import default,309
generic interface,68,70,171,198,245,278 import directive,209–211,213,215,217,223,309
generic method,74,93,94 import outcome,215
generic parameter,67 import path,210,211,213–215,225,315
generic tuple,262 import statement,213

---

# 330 Index

# 330 Index
ArkTSSpecification,Release1.2.0
import type,211,213,309 147, 148, 158, 159, 180, 181, 186, 187, 191,
import type directive,213 192,197,273–275,277,279,281,301,302
imported declaration,209 instance creation expression,97,148,191
imported entity,93 instance entity,54
imported file,214 instance field,106,179–181,183,191,192
imported function,93 instance field access,106
imported module,226,309 instance field initializer,181
in keyword,70 instance member,51,53,167
in-place type declaration,25 instance method, 94, 104, 105, 107–109, 186, 188,
in-position,70 194,202,255,281,284,293,297,303
in-variance,67 instance method call,105
inclusive OR operator,138 instance name,180
incompatibility,273 instance own field,191
increment,113,150,251,317 instance variable,197
increment expression,122,123 instanceof,253
increment operator,29–31,89,91,122,123,150 instanceof expression,115,261,316
incrementation,122 instanceof operator,115
index,78,273 instantiated generic type,115
index expression,40,78,110–113 instantiation, 27, 34, 35, 67–74, 93, 114, 115, 168,
index parameter,278 171,180,197,245,262,280,281
index subexpression,142–144 int,16,28,29,49,84
indexable type,38,110,233,277 int type,86,204,227,275
indexing,36,92,111,233 integer,14,16,18, 30,31,36,38,126,129, 130,273,
indexing expression, 48, 78, 92, 110–113, 142–144, 275
277,278 integer addition,91,130
indexing expression evaluation,278 integer arithmetic,130
indistinguishable type,249 integer bitwise operator,29,30,139
inference,57,66,302 integer conversion,252
inference type,101 integer division,90,91,127,132
inferred type,58,59,65,66,74,89,95–98,100,116, integer equality test,136
125, 148, 158, 159, 189, 190, 228, 237, 239, integer expression,228
253,263,279 integer literal,16,204,237,239
infinite operand,131 integer multiplication,91,126
infinite value,131 integer number,273
infinity,85,91,124,127–129,131,133 integer operand,127,128,133,137
infinity double,85 integer operator,29
inheritance, 2, 32, 176, 177, 179, 184–186, 190, 195, integer overflow,127
197, 198, 200, 202, 254, 271, 280, 285, 286, integer remainder,90,91,128
288,295,306 integer subtraction,131
inherited class member,167 integer type, 28, 29, 82, 84, 86, 110, 111, 125, 131,
inherited field,184 139,203,204,252,264,275
inherited member,177,195,197 integer value,18,29,124,127,131,203,204,275
initial value,39,40,81,102 interface, 27, 32, 51, 54, 67, 68, 70, 71, 73, 74, 93,
initialization,48,57,76,77,95,101,102,114,115, 94,100–102,104,106,107,169,171,173,175,
148, 155, 158, 176, 180–183, 191, 192, 226, 176, 182, 183, 186, 187, 190, 197–202, 217,
229,238,263,276,310,316 234, 245, 255, 256, 263, 271, 277–279, 287,
initialization expression,97 288,291,294,295,302,306,307
initializer,57, 59,99, 150,161, 180,181,183, 220, interface body,202,294
221,229,232,238,240,262,306 interface declaration,27,55,197,198,200
initializer block,106,161,167,176,177,180,219 interface field,81
initializer declaration,232 interface inheritance,202
initializer expression,57–59,95–97,181,230 interface keyword,306
innermost declaration,54 interface level scope,5,54
instance,32–34,54,78,92,97,102,114,115,135,137, interface member,53,54,200
Index 331
ArkTSSpecification,Release1.2.0
interface method,172,190,202,235,282,288 language element,305
interface method declaration,202,294 late initialization,182
interface name,198 launch function,271
interface property,101,200–202 lazy operator,121
interface type,23,25,27,29,32,43,46,47,51,73, left shift,132
76, 77, 98, 100, 101, 104, 116, 171, 197, 198, length property,273
200,242,253,257,296,298 let,159
interface type declaration,245 let declaration,154
interface type variable,51 lexical element,2
intersection type,248 lexical grammar,2,3
invariance,70,249,250,257 lexical input,9,10
invariant,70 lexical input element,10
invariant type parameter,262 lexical notation,2
invocation,263,280,281 lexical structure,2
iterable class,158,279,280 line separator,2,9,10,21,305
iterable class instance,234 line separator character,10
iterable interface,158,279 linearization,5,45
iterable type,158,159,279,286 linkage,90
iteration,158–160 literal,5,10,14,16,18,20,35,36,78,89,92,96,102,
iterator,159,279,280 112,113,150
literal expression,97
K literal type,20,23,25,32,36,37,44,45,48,59,102,
key,78,101,112,113,142,144 112,245,262
key type,101,102,112 literal value,18,44
key-value pair,142,144 local declaration,154,307
keyof keyword,47 local variable,84,253
keyof type,47 logical complement,125,264
keyword,2,5,10,12,13,18,21 logical complement expression,125
keyword null,35 logical complement operator,125
keyword super,54 logical expression,83,138,139
keyword this,54 logical operator,31,91,138,139,150
keyword undefined,35 long,16,28,29,49,84
long type,36,86,204
L lookup sequence,315
label,156,160
loop,156,158–160,265
label identifier,160 loop body,156,159
lambda, 34, 42, 62, 65, 66, 92, 148, 149, 156, 247, 270, loop index variable,158
299,301–304 loop iteration,158,160
lambda body,105,147,148,161,302,303 loop label,156
lambda call,81,148 loop scope,159
lambda code,253 loop statement,156,159,160,162
lambda expression, 65, 92, 104, 108, 147–149, 156, loss of information,30,82,127,128,131
252,268,271,295,301,307 loss of precision,129
lambda expression call,148 low-level representation,2
lambda expression type,148 low-order bit,126,130
lambda expression with receiver, 87, 88, 295, lowest-order bit,132
301–303,307
lvalue,89
lambda function,275
M
lambda parameter,148,302
lambda receiver type,302 magnitude,128,129,131
lambda return type,148 maintainability,2
lambda signature,147,148,302 managed overloading,259,260,271,282
lambda with receiver,298,299 mandatory call,192
lambda with receiver body,302 mandatory parameter,41

---

# 332 Index

# 332 Index
ArkTSSpecification,Release1.2.0
mantissa bit,31 module, 2, 53, 54, 74, 93, 150, 209–211, 213–215, 217,
mapped value,113 220, 222–227, 229, 236, 262, 263, 284, 297,
mask value,132 315,316
match(v.),5 module initialization,316
member,53,176,177,186,197 module level scope,5,53
member access,91 multiline comment,21
member field,106 multiline string,18,20,145,146
memory location,38,273 multiline string literal,20
meta-annotation,310,311 multimedia processing,267
metadata,305,311 multiplication,126,127,132
metasymbol,3,5 multiplication operator,127
method,5,29,30,32–34,36,38,42,46,51,54,57,60, multiplicative expression,30,83,125,150
62,64–68,71,73–77,81,88,93,94,101,103, multiplicative operator,29,30,125,150
107, 108, 110, 115, 155, 160, 161, 163, 167, multitargeting,2
171, 172, 176–180, 184–191, 197, 199, 200, mutable variable,155
202, 205, 229, 235, 250–254, 256, 257, 259,
263, 269, 271, 277, 279–282, 284, 286–288, N
291–293,295,297,302–304,307,316,317 name, 51–57, 60, 65, 93, 205, 211, 212, 215–217, 256,
method body,65,66,104,148,161,169,186,187,193, 259,277,280,286,289–291,294,297,305
202,229,279,293,294 name binding,213
method body declaration,54 name-value pair,98,99,102
method call, 39, 40, 48, 60, 61, 81, 82, 89, 92, 107, named class,102
108, 113, 163, 184, 232, 251, 261, 263, 280, named constant,203
295,299,300,303,304,316 named constructor,93
method call expression,65,92,107,108,115,184, named entity,52
263,295 named function,60
method declaration, 169, 172, 177, 184–187, 191, named reference,92–94,263,294
200,268,282,293,294 named store location,57
method member,177 named type,25,27
method modifier,108,184,189,285 named variable,144
method name,54,184,202,291 namespace, 53, 93, 217, 219–222, 235, 262, 263, 282,
method overload,176,261,284 284
method overload declaration,284,285,288 namespace declaration,53,217,219,236,262
method overload signature,256 namespace level scope,53
method overloading,271 namespace name,220,236
method overriding,254,271 namespace scope,284
method parameter,57,65 namespace variable,219
method parameter name,54 NaN,31,86,124,127–129,131,133,135,137,265
method reference,93,94,137,291 Nan,85
method return type,66,108,252 NaN value,91
method scope,5,54 narrowed type,253
method signature,94,186,188,202,254 narrowing,252,253
migration,2 narrowing conversion,5
mode of evaluation,153 native,286
modelling,267 native constructor,191,293
modification,159 native function,60,66,268,271,292
modifier,54,159,168,169,180,182,185,187,211 native keyword,292,293
modifier async,230,271 native method,187,271,292,293
modifier const,159 native modifier,186,189
modifier declare,229 nearest value,31
modifier export,218 negation,124,131
modifier let,159 negative infinity,86,133,137
modifier static,180 negative integer,127,128
modularity,2 negative integer value,275
Index 333
ArkTSSpecification,Release1.2.0
negative zero,131,133,137 non-static field declaration,181
nested literal,95 non-static member,176
nested loop,276 non-static method,186
nested multiline string,146 non-static modifier,182,292
nested namespace,236 non-string operand,82,239
nested statement,54,162 non-union type,45
nested union type,45 nonterminal,2,3,5
never,24 nonterminal symbol,3,5
never type,32,33,45,47,65,66,116 nonzero,264
new expression,280 nonzero double,85
newline character,10 nonzero operand,131
no-argument return statement,268 nonzero value,31
no-break space,10 normal completion, 90–92, 102, 111, 113, 123, 124,
non-generic,5 141–144,148,150,153,163–165,187,207
non-generic type,5 normal execution,207
non-abstract class,168,169 normal method call,280
non-abstract instance method,186 normalization,43,45,66
non-abstract method,186 normalized union type,45
non-abstract subclass,186 notation,61,177,180,201,221,303,308,309,311
non-alias,45 notion,182
non-aliased type,28 null,24,26,49,113,120,137,253
non-ambient declaration,230 null expression,162
non-ambient interface,235 null literal,20,35
non-ambient method,232 null pointer dereferencing,207
non-boolean type,264 null reference,20
non-class type,169 null safety,47
non-compatible signature,256 null type,32,35,36,75,245
non-empty body,293 null-coalescing operator,91
non-empty string,264 nullable array,26
non-exported declaration,220 nullable reference type,48
non-generic class,73,242 nullable type,5,47
non-generic entity,71 nullish expression,265
non-generic function,73 nullish object reference,106
non-generic interface,73 nullish type, 20, 35, 47, 48, 82, 108, 110, 113, 120,
non-generic method,73 121,181,264
non-generic type,27 nullish value,6,47,48,107,109,110,113,120,121
non-generic type alias,73 nullish-coalescing assignment,143
non-initialized variable,57 nullish-coalescing expression,48,121
non-interface type,198 nullish-coalescing operator,121
non-native constructor,191 nullish-safe option,47,48
non-negative integer number,38 nullish-type,68
non-nullish type,45,47,106,113,121 number,2,18,49,78,264,275,291,292
non-nullish variant,120 number type,28,30,246
non-nullish-type,68 numeric base type,84
non-numeric type,111 numeric casting,122
non-optional field,175 numeric casting conversion,85,86,122
non-optional parameter,104 numeric constant expression,203
non-optional property,101 numeric context,83
non-relative import path,214 numeric conversion,83,84,86,135,136
non-relative path,214 numeric equality,136,137
non-standalone expression,89 numeric equality operator,29,30,135,136
non-static class,171,177 numeric expression,265
non-static entity,176 numeric literal,2,230
non-static field,168,179–181,190,194 numeric literal type,45

---

# 334 Index

# 334 Index
ArkTSSpecification,Release1.2.0
numeric operand,130 operator precedence,91
numeric operation,31 operator sign,2
numeric operator,29,30,81,239,240 operator undefined,82
numeric operator context,239 operator validity test,28
numeric promotion,29–31 optional annotation,147
numeric relational operator,29,30,133,134 optional arbitrary code,192
numeric type, 28–31, 36, 45, 78, 83–85, 97, 110, 116, optional argument,304
122, 124, 125, 127–131, 133, 136, 138, 139, optional field,175,179,180,182
204,239,306 optional identifier,191
numeric type operand,131 optional name,191
numeric types conversion, 31, 83, 110, 122, 124, optional parameter, 41, 60, 61, 63, 147, 189, 230,
125,127,128,130,133,136,139 246,275,303,304,307
numeric value,84,86,135 optional property,76,101,200–202
numeric widening,124 ordinary function,278
numeric widening conversion,130 ordinary method,279,286,288,317
original variable,149
O out keyword,70
Object, 24, 28, 164, 169, 177, 194, 197, 198, 200, 242, out-variance,67
245,251 overflow,29,31,124,126–132
object,2,32,35,38,40,58,68,89,105,106,114,130, overlap,54
162,186,191,197,199,240,275,279,293,317 overlapping,135
object field,192 overload,176,217,232,283,285,286,291
Object literal,252 overload alias,94,212,282–286,288–292
object literal, 76–78, 81, 97–102, 104, 116, 237, overload alias name,291
307,308 overload declaration,107,109,176,212,217,259–
object literal expression,98 261,271,282–291,294
object orientation,2 overload keyword,282
object reference,105–107,261,286,288,295 overload resolution,107,109,261,283
object reference expression,106,110,111,113 overload set,283
object reference subexpression,144 overload signature, 187, 202, 217, 256, 259, 260,
Object type,45 282,284,285
object type,254 overloaded constructor,289
object-oriented,2 overloaded entity,282,283,291
object-oriented programming(OOP),263,271 overloaded function,212,284,286,290
octal,14 overloaded interface,287
OOP(object-orientedprogramming),2,271 overloaded method,285–288,291,292
operand, 6, 29–31, 82, 83, 86, 91, 115, 116, 122, 124– overloading,6,227,240,254,259,282,317
137,139–145,237,239,272 overloading signature,184
operand expression,126,130,138,144,145 overridden field,183
operand null,82 overridden member,197
operand string,130 overridden method,188,291,293,317
operand type,132,237 override,183,184,288
operand value,124–126,130,139 override compatibility,257,258
operation,6,30,36,124,130,261,263,317 override keyword,182
operation overflow,131 override method,250
operation sign,6 override modifier,169,185,187
operation type,37 override-compatibility,254–256
operational function,304 override-compatible,256
operator, 10, 13, 20, 29, 30, 38, 40, 90, 91, 110, 115, override-compatible signature, 172, 190, 195,
118, 120, 121, 123–125, 128, 130, 132–134, 199,202,249,254–257
136,138,141,162,251 overriding, 2, 88, 167, 172, 182–184, 186–188, 190,
operator(inprogramminglanguages),6 195, 197, 202, 239, 240, 245, 250, 254–256,
operator context,130 258,259,278,286,291,293,294,317
operator evaluation,90 overriding entity,249
Index 335
ArkTSSpecification,Release1.2.0
overriding field,182–184 predefined reference type,18
overriding method,187,189,317 predefined type,23,24,27,28,42,44,83,123
own(adj.),6 predefined type declaration,47
own field,179 predefined value type,143,150
prefix, 16, 17, 29, 30, 40, 62–64, 113, 120, 123, 150,
P 229,235,302,305,306
paragraph separator character,10 prefix operator,91
parallel-run coroutine,267 prefix readonly,26,39,60,61
parameter,33,60,65,93,104,105,109,148,188,189, primary constructor,191–193
194, 201, 227, 230, 246, 247, 249, 251, 253, primary expression,105,110,113
257, 258, 263, 275, 281, 295, 296, 299, 301, primary name,24
303,304,307,316 primitive type,317
parameter constraint,239 primitive type operation,317
parameter declaration,147 primordial class,194
parameter list,40,60,62 private,177,178,195,285,286
parameter name,41,54,60,62,300 private field,79,173,175,190
parameter type,41,61,190,246,247,250,252,259, private member,169,178,296
262 private method,170,202,254–256,294
parameter with default value,61 private modifier,186
parameterization,67,68,73 production,2,3,6
parameterized class type,171 program completion,270
parameterized declaration,73 program entity,2,67
parameterized interface,198 program entry point,226,227
parameterized type,198 promise,75
parameterless constructor,99,102,275,276 promise object,269
parameterless function type,281 promoted operand value,124
parameterless method,279 promoted type,130,132
parent class,254 promoted value,124
parenthesis,13,26,91,92,115,142,308 promoting,130
parenthesized expression,104,150 promotion,124,125,132
path,207,315 propagation,165
path component,214 property,42,76,77,100,101,173–175,179,197,200–
path mapping,214 202,308
path rule,214 property length,38
pattern,88 property type,200
performance,267 protected,177,178,285
permutation,249 protected member,296
platform API,235 protected modifier,178
platform-dependent code,293 provably distinct instantiation,73
point of declaration,54,263 proxy,269
policy,311 pseudogeneric static method,316
polymorphism,282 public,177,178,255,285,286
polymorphism by name,259,282 public member,296
positive infinity,86,133,137 public method,200
positive zero,131,133,137 public modifier,178,194
postfix,29,30,113,120,122 punctuator,6,10,13
postfix operator,91
Q
precedence,26,54,91,134
predefined constant,29,31,272 qualification,179,203,269
predefined constructor,29,31,272 qualified access,51,54
predefined method,29,31,272 qualified form,210
predefined numeric types conversion, 29–31, qualified import,53
125,133 qualified name,6,51,53,92,93,109,176,177,179,
predefined operator,90 180,211,216,219,221,284,309

---

# 336 Index

# 336 Index
ArkTSSpecification,Release1.2.0
qualified type name,27,29 repeatable annotation,308
qualifier,219 replacement,28
required parameter,60
R required property,77,200,201
radix,14,17,18 reserved word,12
re-assignment,47 resizable array,38,92,114,240,273,275
re-export,223–225 resizable array type,6,37,38
re-export declaration,225 resolution,136,214,269
re-export directive,209,225 resolution process,260
re-exported declaration,225 resolving,214
re-exporting declaration,223 rest parameter,41,60,62–64,104,246,251
read permission,207 restriction,78,112,181,233,234
readability,17,18,303 retention annotation,311
readonly, 40, 45, 70, 90, 97, 106, 173, 174, 180, 193, retention policy,311
201,202 return,33,154,164
readonly array,141,142 return expression,161
readonly array type,39 return statement, 65, 66, 148, 154, 161, 187, 193,
readonly field,102,106,174,180,183,311 226,227,268
readonly modifier,180 return type,33,34,40,60,65,66,108,109,147,148,
readonly name,312 154, 161, 177, 187–191, 201, 227, 230, 234,
readonly parameter,61 246,252,257,258,268,279,299
readonly tuple,141,142 right shift,132
readonly type,26,77 root coroutine,269
reassignment,77 round to nearest,31
receiver,253,295,297 round toward zero,31
receiver body,302 round-to-nearest mode,84,127,128,131
receiver parameter,298,299,303 round-toward-zero,86
receiver type,296–299,302,303 rounding,84,127,128,131
record,110 rounding mode,31
record access expression,142,144 rounding rule,85,86
record element,144 rounding rules,86
record indexing expression,93,113,142,144 rounding toward zero,31
record instance,113,142,144 routine,128,262
Record type,78 runtime, 36, 38, 47, 90, 103, 105, 106, 111, 116, 117,
record type,101,110,112,116 122, 123, 125, 130, 132, 135, 139–143, 148,
record utility type,78 149, 164, 165, 180–182, 254, 263, 271, 273,
recursive reference,56 276,311,316
recursive replacement,28 runtime check,117,247
reference,32,197 runtime error,42,84–86,90,110,116–118,207,235,
reference expression,110,111 273,275,310
reference subexpression,142 runtime evaluation,148,263,276
reference type,32,35,36,40,43,47,48,51,82,106, runtime expression,271
110,113,142,143,167,168,197 runtime implementation,316
reflexive closure,240 runtime polymorphism,254
rejected promise,270 runtime system,208,247
rejection handler,270 runtime type,263
relational expression,83,132
S
relational operator,31,35,91,132,134,150
relative import path,214 safe field access,48,106
relative location,214 safe function call,48
relative path,214 safe indexing expression,48
remainder operation,128,129 safe method call,48,107
remainder operator,29,31,90,128,129 safe operation,48
renaming,223,309 safety,263
Index 337
ArkTSSpecification,Release1.2.0
scope,51,53–55,67,147,156,165,167,168,176,198, simulation,267
200,211,215,216,225,263,284,303 single quote,19,272
scope of a name,6 slash character,214
secondary constructor,191,193 smart cast,115,118,253,261
selective binding,212,223 smart compiler,252
selective export,223 smart type,252–254,261
selective export directive,223 smart typing,253
selective import,211 soft keyword,12,13
semantic check, 108, 109, 115, 195, 202, 213, 224, source,214,311
251,253,255,256 source code,10,23,317
semantic correctness check,109 source file,315
semantic equivalent,200 source-level compatibility,203
semantic rule,237,239 space,10,305
semantic term,237 space allocation,276
semantics, 47, 135, 137, 140, 180, 191, 193, 203, 226, special character,2
231, 232, 239, 240, 257, 261, 264, 265, 269, specified type,263
282,283,305,310 spread,104
semi-automatic transition,2 spread expression,63,64,88,103,251
semicolon,13,21,187,293,303 spread operator,62–64,251
separator,3,51,145,303 square bracket,13,40
sequence,3,35 standalone expression,89,145,237–239
set,260 standard annotation,310,311
set of functions,284 standard library,30,38,128,207–209,216
set of methods,284 state,28,32
set of values,272 statement, 21, 90, 153–158, 160, 161, 163, 165, 225–
set-accessor,189,299 227
setter, 76, 77, 100, 144, 173, 174, 188–190, 200–202, statement execution,153
299 static,180
setter parameter,190 static block,176,177,262
shadow,184 static class,171
shadow parameter,147 static data member,179
shadowing,65,147,185,195,197,198 static dispatch,263,297
shared memory,267 static entity,54,176
shift,131,132 static field,106,179,180,262,263
shift distance,131,132 static field access,106
shift expression,30,83,131,132,150 static initialization,219,262,263,316
shift operation,132 static initializer,268
shift operator,91,131,150 static keyword,293
short,28,29,49,84,86 static member,7,51,53,54,88,167,176,177
shortcut notation,221 static member declaration,54
side effect,89,126,130,134,138–140 static method, 36, 94, 107–109, 184–186, 189, 276,
sign-extension,132 280,281,284,316
signature,40,46,52,60,186–188,202,228,249,254, static method call,108
256, 257, 259–261, 277–279, 281, 283, 287, static modifier,182,185–187,292
299,317 static overload alias,285
signature resolution,260 static override field,183
signed infinity,31,127,128,131 static type,65,253,254
signed integer comparison,133 statically typed language,23
signed right shift,131 sting concatenation,130
signed shift operator,29,30 sting literal,316
signed zero,31 sting type,130
simple assignment operator,91,141 storage,211,225,315
simple name,7,51,53,92,93,212,216,303 storage management,2,315
simple type name,27,29

---

# 338 Index

# 338 Index
ArkTSSpecification,Release1.2.0
string, 18, 24, 26, 28–32, 35–37, 42, 45, 66, 73, 81, superinstance,177
89,110–113,130,135,143,145,158,162,173, superinterface, 167, 171–173, 175, 179, 182–184,
201, 220, 246, 251, 262, 264, 278, 291, 292, 195, 197, 198, 202, 240, 242, 245, 254, 256,
299,304 257,288
string comparison,133 supertype,34, 37,48,59,97, 240,242,245,247, 250,
string concatenation,30,36,130,143,239 254,259,261
string concatenation operator,29–31,145,146 surrounding class,302
string context,82,83 surrounding context,252
string conversion,82,83,130,239 surrounding function,155,160,161
string element,111 surrounding interface,302
string indexing,111 surrounding method,155,160,161
string interpolation,20 surrounding scope,165
string interpolation expression,145 surrounding type,148
string length,111 switch expression,161,162
string literal,18–20,35,36,145,214,230,245,311 switch statement,159–162
string literal type,78,135 sybtyping,117
string object,36,130 synchronization,263,267
string operand,82 syntactic grammar,3,10,21
string operator,239,240 syntactic notation,2
string operator context,239 syntactic structure,2
string relational operator,133,134 syntactical form,114
string type,32,36,78,82,85,111,113,118,130,135, syntax, 1, 38–41, 62, 65, 67, 68, 88, 92, 95, 102–105,
145,150,203–205,227,239,245,278,306,311 107, 108, 114, 115, 118, 125, 130–132, 134,
string value,36,111,133,134,205 138–141, 145, 150, 154–164, 169, 171, 176,
strong typing,252 179, 184, 191, 197, 200, 202, 203, 209, 210,
struct keyword,316 213, 217, 219, 223–225, 229–235, 269, 272,
structured concurrency,267 275, 284, 288, 289, 294, 299, 301–303, 306–
structured coroutine,270 308,310
structuring rule,3 syntax production,21
subclass, 105, 168–170, 177, 187, 188, 208, 240, 254,
255,263,286,291,293,317 T
subclasssubinterface,242 target type,82,83,85,86,89,90,116,117,237,239,
subcomponent(derivedcomponent,childcomponent),7 261
subexpression,90,110,142,143 template,2
subinterface,171,177,198,240,254,256,288 terminal,3,7
subset,189,214 terminal symbol,3,7,9,10
substitution,171,198 termination,161
subtraction,13,122–124,131 ternary conditional expression,31,145,264
subtype, 32, 68, 73, 90, 115, 117, 239, 240, 242, 245– ternary conditional operator,29–31,145,150
250,257,259,269,279 ternary operator,91
subtyping, 37, 41, 45, 59, 68, 70, 105, 115, 239, 240, then-block,156
245–249,257,279,300 third-party library API,235
super,88,181,192,195 this,181,192,302
super call,255 this keyword, 65, 104, 105, 148, 180, 185, 186, 188,
super keyword,148,180,185,194 192,194,295,296,299,301,302
superclass, 88, 99, 105–107, 167–169, 171, 179, 180, this method,181
182–184, 187, 193–195, 197, 240, 242, 245, this statement,188
254,255,257,286,291 throw,31,33
superclass constructor,183,194 throw statement,163,208
superclass constructor call,194 thrown object,163
superclass property,106 thrown value,163
supercomponent (base component, parent component), token,2,7,9,10,13,51
7 tokenization,7,10
superconstructor,192
Index 339
ArkTSSpecification,Release1.2.0
top-level declaration,209,217,218,223,236,295, type import,213
299,307 type in parentheses,25
top-level function,316 type inference,23,45,47,58,59,65,66,74,81,89,
top-level overload declaration,290 95–100,116,125,147,148,189,190,238–240,
top-level statement, 60, 161, 209, 222, 225–227, 252,279
236,262 type instantiation,69
top-level statements,227 type int,83,84,203,275
top-level type,217 type Iterator,279
top-level variable,65,217 type mapping,261,262
trailing comma,95,98 type modifier,211,213
trailing lambda,107,302–304 type name,27,29,36,115,280
trailing lambda call,107,108 type null,20
transitive closure,170,198,240 type of expression,237
traversing,279 type parameter,23,25,27,32,34,48,54,56,60,67–
treemap,214 71,73,107,115,120,147,177,239,245,249,
truncated number,31 257,258,262,276,283,296,298,317
truncation,31,36,125,128,131,132,139 type parameter declaration,27
truthiness,264 type parameter scope,7
try block,163,165 type parameterized entity,2
try statement,163,165,208 type preservation,262
try-catch,164 type property,101
tuple,40,95,97,104,141,251 type readonly,77
tuple argument,63 type reference,7,25,27–29,68,115
tuple type, 23, 25, 26, 40, 61–63, 72, 103, 240, 249, type safety,45,247,252
262 type string,35,204
two’s-complement format,126,130 type structure,26
two’s-complement integer,132 type undefined,21
two’s-complement representation,124 type void,65
two’s-complement value,124 type-safe call,317
type,24,28,44,49,51,58–60,63,73,76–79,81,89,90, typed catch clause,163
92, 96, 97, 99, 104, 107, 110–113, 115, 117, typeof expression,118
120–122, 132, 135, 155, 157, 158, 163, 169, typeof operator,91
171, 176, 182, 188, 204, 205, 211, 224, 237– types conversion,139
240, 245–247, 249, 252, 253, 257, 261–263,
275, 277, 278, 281, 288, 295, 298, 306, 307, U
309,310,316 unary bitwise complement expression,125
type alias, 25, 27–29, 38, 41, 45, 55, 56, 67, 68, 71, unary expression,83,122
73,249,306 unary logical complement expression,125
type alias declaration,27,56,249 unary minus,124,150
type annotation, 34–36, 57–59,65, 89, 96, 108, 109, unary minus operator,30
147,201,230,252,282 unary negation operation,124
type argument, 27, 29, 34, 35, 56, 68, 69, 71–74, 93, unary numeric expression,239
94,171,198,262,283,316 unary numeric promotion,124
type boolean,138 unary operator,29,30,91,122,124,125,150
type call expression,280,281 unary plus,124,150
type cast,115 unary plus expression,124
type char,272 unary plus operator,30,124
type checking,259 undefined,24,61,109,113,120,137,180
type declaration,23,40,43,47,55,85,154,217,226 undefined literal,21,35
type enum,203 undefined type,32,34–36,41,48,49,75,245
type enumeration,204 undefined value,47,101
type erasure,115,117,261,262,316,317 underflow,29,31,127–129,131
type for annotation field,306 underscore character,16–18
type identity,38,249 unhandled promise,270

---

# 340 Index

# 340 Index
ArkTSSpecification,Release1.2.0
unhandled rejection,270 W
Unicode character,9,11 well-formed instantiation,73
Unicode code point,9,11,272 well-formed parameterized type,198
Unicode code unit,35 while statement,157,160,264
Unicode escape sequence,19 white space,2,7,9,10,305
Unicode input character,10 widening,29,31,84,136,239
Unicode Standard,11 widening conversion,7,110,136
uninitialized field,181 widening numeric conversion, 83, 125, 127, 128,
union,32,43,44,71,107,169,279
130,136,139
union component type,98
union type, 23, 25–27, 32, 43–45, 47, 55, 66, 72, 78, Z
97,98,101,102,112,120,121,136,246,249,
zero-extension,132
253,258,264
zero-width joiner,11
union type normalization,68,97,145,246
zero-width no-break space,10
unqualified form,210
zero-width non-joiner,11
unqualified identifier,67
unqualified import,309
unqualified name,51,53
unsigned right shift,131
unsigned shift operator,29,30
user-defined entity,74
user-defined getter,76
user-defined setter,76
user-defined type,23,25,28,47,203
user-defined type declaration,47
utility type, 67, 74, 75, 77–79, 101, 110, 112, 116,
169
V
value, 13, 16, 23, 24, 28, 30, 33–36, 38, 40, 42–44, 54,
57, 58, 78, 81, 84, 85, 89–92, 95, 99, 101–
105, 111–113, 116, 118, 122–126, 128, 132–
135, 137, 141–144, 163, 180, 188, 192, 193,
197, 202–205, 218, 230, 249, 252, 263, 272,
274,276,277,306–308,311,316
value equality,136,137,272
value equality operator,272
value name,36
value set,131,142
value set conversion,124
value type,28,36,45,78,101,150,264,316
variable, 7, 28, 32, 33, 37, 38, 48, 51, 53, 57, 58, 76–
78,81,84,88,89,91,93,96,97,106,110,111,
122–126, 141–144, 149, 158, 159, 197, 217,
220,238,253,262,263,277,282,316
variable declaration, 7, 57, 81, 96, 179, 217, 225,
252
variance,67,70,71,245,249,250
variance interleaving,71
variance modifier,70,71
vertical tab,19
virtual machine,90
void,24
void type,32,34,65,66,161,227
Index 341

---

