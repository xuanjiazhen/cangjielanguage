..
    Copyright (c) 2021-2025 Huawei Device Co., Ltd.
    Licensed under the Apache License, Version 2.0 (the "License");
    you may not use this file except in compliance with the License.
    You may obtain a copy of the License at
    http://www.apache.org/licenses/LICENSE-2.0
    Unless required by applicable law or agreed to in writing, software
    distributed under the License is distributed on an "AS IS" BASIS,
    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
    See the License for the specific language governing permissions and
    limitations under the License.

.. _Introduction:

介绍
############

本文档提供了关于名为 |LANG| 的新通用多范式编程语言的完整信息。

|

.. _Common Description:

通用描述
******************

|LANG| 语言结合并支持许多知名编程语言中使用的特性，这些特性已被证明是有用且强大的。

|LANG| 支持命令式、面向对象、函数式和泛型编程范式，并以安全一致的方式将它们结合起来。

同时，|LANG| 不支持允许软件开发人员编写危险、不安全或低效代码的特性。特别是，该语言使用强静态类型原则。它不允许动态类型更改，因为对象类型由其声明确定。它们的语义正确性在编译时进行检查。

以下主要方面体现了 |LANG| 语言的整体特征：

-  面向对象

   |LANG| 语言支持基于类和接口的*面向对象编程*（OOP）方法。该方法的主要概念如下：

   -  单继承的类，
   -  作为抽象概念由类实现的接口，以及
   -  具有重写和动态分派机制的方法（类实例或接口方法）。

   面向对象在许多（如果不是全部）现代编程语言中都很常见，它能够实现强大、灵活、安全、清晰和适当的软件设计。

.. index::
   object
   object orientation
   object-oriented
   OOP (object-oriented programming)
   inheritance
   overriding
   abstraction
   dynamically dispatched overriding

-  模块化

   |LANG| 语言支持*组件编程方法*。它假设软件是作为*编译单元*的组合来设计和实现的。编译单元通常表示为*模块*或*包*。

   |LANG| 中的模块是一个独立的、可独立编译的单元，它组合了各种编程资源（类型、类、函数等）。模块可以通过将其全部或部分资源导出到其他模块，或从其他模块导入来与其他模块通信。

   此特性提供了高水平的软件开发过程和软件可维护性，支持灵活的模块重用和高效的版本控制。

.. index::
   modularity
   compilation unit
   component programming
   maintainability
   module
   package

-  泛型

   |LANG| 中的某些程序实体可以是*类型参数化的*。这意味着实体可以表示非常高级（抽象）的概念。提供更具体的类型信息使实体为特定用例实例化。

   一个经典的例子是表示抽象数据结构"概念"的列表概念。通过提供附加信息（即列表元素的类型），可以将此抽象概念转换为具体列表。

   许多编程语言都支持类似特性（*泛型*或*模板*），它作为泛型编程范式的基础。它使程序和程序结构更加通用和可重用。

.. index::
   abstract concept
   abstract notion
   abstract data structure
   genericity
   type parameterized entity
   compile-time feature
   program entity
   generic
   template

-  多目标

   |LANG| 为各种设备提供高效的应用程序开发解决方案。该语言生态系统是一系列流行平台（称为*跨平台开发*）的开发者友好且统一的编程环境。它可以生成能够在轻量级设备的限制下运行，或实现任何特定目标硬件全部潜力的优化应用程序。

.. index::
   multitargeting
   cross-platform development

|LANG| 被设计为现代语言流形的一部分。为了提供高效且安全可执行的代码，该语言从 |TS| 及其前身 |JS| 中汲取灵活性和强大功能，并从 Java 和 Kotlin 中汲取静态类型原则。整体设计使 |LANG| 的语法风格与这些语言相似，其一些重要构造出于目的几乎与它们相同。

换句话说，|LANG| 与 |TS|、|JS|、Java 和 Kotlin 之间存在显著的*共同子集*特性。因此，|LANG| 的风格和构造对于 |TS| 和 Java 用户来说并不难理解，他们即使不完全理解，也能感知新语言大多数构造的含义。

.. index::
   construct
   syntax
   common subset

这种风格和语义上的相似性允许将最初用 |TS|、Java 或 Kotlin 编写的应用程序平滑迁移到 |LANG|。

与其前身一样，|LANG| 是一种相对高级的语言。这意味着该语言不提供对低级机器表示的访问。作为高级语言，|LANG| 支持自动存储管理。这意味着动态创建的对象在不再可用后会自动释放，不需要显式释放它们。

|LANG| 不仅仅是一种语言，而是一个全面的软件开发生态系统，有助于在各种应用领域创建软件解决方案。

|LANG| 生态系统包括语言及其编译器、配套文档、指南、教程、标准库（参见 :ref:`Standard Library`），以及一组执行从其他语言（目前为 |TS| 和 Java）到 |LANG| 的自动或半自动转换的附加工具。

.. index::
   high-level language
   low-level representation
   storage management
   dynamically created object
   deallocation
   migration
   automatic transition
   semi-automatic transition

|

.. _Lexical and Syntactic Notation:

词法和句法表示法
******************************

本节介绍称为*上下文无关语法*的表示法。它在本规范中用于定义程序的词法和句法结构。

.. index::
   context-free grammar
   lexical structure
   syntactic structure

|LANG| 词法表示法定义了一组产生式（规则），这些规则指定称为*标记*的基本语言部分的结构。所有标记都在 :ref:`Lexical Elements` 中定义。标记集合（标识符、关键字、数字/数字字面量、运算符符号、分隔符）、特殊字符（空白和行分隔符）和注释构成了语言的*字母表*。

.. index::
   lexical notation
   production
   token
   lexical element
   identifier
   keyword
   number
   numeric literal
   operator sign
   line separator
   delimiter
   special character
   white space
   comment

词法语法定义的标记是句法表示法的终结符。句法表示法定义了一组从目标符号 *compilationUnit*（参见 :ref:`Compilation Units`）开始的产生式。它是一个由单个区分非终结符组成的句子，描述了标记序列如何形成语法正确的程序。

.. index::
   production
   nonterminal
   lexical grammar
   syntactic notation
   goal symbol
   compilation unit
   module
   nonterminal

词法和句法语法被定义为一组产生式。每个产生式：

- 由抽象符号（*非终结符*）作为其左侧，以及一个或多个*非终结符*和*终结符*符号的序列作为其*右侧*组成。
- 包含字符 '``:``' 作为左右两侧之间的分隔符，以及字符 '``;``' 作为结束标记。

.. index::
   lexical grammar
   syntactic grammar
   abstract symbol
   nonterminal symbol
   terminal symbol
   character
   separator
   end marker

语法从固定宽度形式中提取终结符。从目标符号开始，语法指定语言本身，即通过重复替换左侧序列中的任何非终结符为产生式右侧而可能产生的终结符序列集合。

.. index::
   goal symbol
   nonterminal
   terminal symbol
   sequence
   production

语法可以在语法产生式的右侧与终结符和非终结符一起使用以下附加符号（有时称为*元符号*）：

-  竖线 '``|``' 用于指定备选项。

-  问号 '``?``' 用于指定前置终结符或非终结符的可选（零次或一次）出现。

-  星号 '``*``' 用于标记可以出现零次或多次的*终结符*或*非终结符*。

-  括号 '``(``' 和 '``)``' 用于括起任何用 '``?``' 或 '``*``' 元符号标记的终结符和/或非终结符序列。

.. index::
   terminal
   terminal symbol
   nonterminal
   goal symbol
   metasymbol
   grammar production

这些附加符号指定了终结符和非终结符序列的结构规则。但是，它们不是构成结果程序文本的终结符序列的一部分。

下面的产生式是指定表达式列表的示例：

.. code-block:: abnf

    expressionList:
      expression (',' expression)* ','?
      ;

此产生式引入了由非终结符 *expressionList* 定义的以下结构。表达式列表必须由用终结符 '``,``' 符号分隔的 *expression* 序列组成。序列必须至少有一个 *expression*。列表可选地以终结符 '``,``' 符号终止。

所有语法规则都在本规范的语法部分（参见 :ref:`Grammar Summary`）中呈现。

.. index::
   structuring rule
   sequence
   terminal symbol
   expression
   grammar rule

|

术语和定义
*********************

本节包含规范中发现的重要术语的字母顺序列表，以及它们的 |LANG| 特定定义。这些定义不是通用的，可能与在其他语言、应用领域或行业中使用的相同术语的定义有很大不同。

.. glossary::
   :sorted:

   expression
     -- 用于计算值的公式。表达式具有由运算符和括号组成的语法形式，其中括号用于改变计算顺序。默认情况下，计算顺序由运算符优先级确定。

   operator (in programming languages)
     -- 该术语可以有多种含义。

     (1) 表示要对值执行的操作的标记（加法、减法、比较等）。
     
     (2) 表示表达式中基本计算的语法构造。通常，运算符由运算符符号和一个或多个操作数组成。

     在具有单个操作数的一元运算符中，运算符符号可以放在操作数前面（*前缀*一元运算符）或操作数后面（*后缀*一元运算符）。

     如果两个操作数都可用，则运算符符号可以放在两者之间（*中缀*二元运算符）。具有三个操作数的条件运算符称为*三元*运算符。

     某些运算符具有特殊表示法。例如，索引运算符虽然形式上是一个二元运算符，但具有像 a[i] 这样的常规形式。

     某些语言将运算符视为*语法糖*——更常见构造（即*函数调用*）的常规版本。因此，像 ``a+b`` 这样的运算符在概念上被视为调用 ``+(a,b)``，其中运算符符号充当函数名，操作数是函数调用参数。

   operation sign
     -- 表示运算符的语言标记，通常表示常见的数学运算符，例如，'``+``' 表示加法运算符，'``/``' 表示除法等。但是，某些语言允许使用标识符表示运算符，和/或任意组合不是该语言字母表中标记的字符，即运算符符号。

   operand
     -- 操作的参数。在语法上，操作数具有引用变量或结构化对象成员的简单或限定标识符的形式。反过来，操作数可以是优先级（'优先级'）高于给定运算符优先级的运算符。

   operation
     -- 一个非正式概念，表示运算符求值的动作或过程。

   metasymbol
     -- 可以在语法产生式右侧与终结符和非终结符一起使用的附加符号 '``|``'、'``?``'、'``*``'、'``(``' 和 '``)``'。

   goal symbol
     -- 由单个区分非终结符（*compilationUnit*）组成的句子。*目标符号*描述了标记序列如何形成语法正确的程序。

   token
     -- 编程语言的基本部分：标识符、关键字、运算符和标点符号，或字面量。标记是形成语言词汇的词汇输入元素，可以作为语言句法语法的终结符。

   tokenization
     -- 在机器读取代码库的过程中，找到形成有效标记的最长字符序列（即建立标记）。

   punctuator
     -- 用于分隔、完成或以其他方式组织程序元素和部分的标记：逗号、分号、括号、方括号等。

   literal
     -- 某种值类型的表示。

   comment
     -- 对句法语法无关紧要的文本片段，添加到流中以便记录和补充源代码。

   primitive type
      -- 数值类型、字符和布尔值类型，其名称是保留的，不能用于用户定义的类型名称。

   generic type
     -- 具有类型参数的命名类型（类或接口）。

   generic
     -- 参见 *generic type*。

   non-generic type
     -- 没有类型参数的命名类型（类或接口）。

   non-generic
     -- 参见 *non-generic type*。

   type reference
     -- 通过指定类型名称和类型参数（如果适用）来引用命名类型的引用，以替代命名类型的类型参数。

   nullable type 
     -- 声明为具有值 ``null`` 的变量，或 ``type T | null``，可以保存类型 ``T`` 及其派生类型的值。

   nullish value
     -- 为 null 或 undefined 的引用。

   simple name
     -- 由单个标识符组成的名称。
     
   qualified name
     -- 由用标记 '``.``' 分隔的标识符序列组成的名称。

   scope of a name
     -- 程序代码的一个区域，在该区域内，实体（由该名称声明）可以通过其简单名称访问或引用，无需任何限定。

   function declaration
     -- 在引入命名函数时指定名称、签名和函数体的声明。

   terminal symbol
     -- 语法上不可变的标记（即由词法语法的不可变形式直接定义的句法表示法，该词法语法定义了一组从 :term:`goal symbol` 开始的产生式）。

   terminal
     -- 参见 *terminal symbol*。

   nonterminal symbol
     -- 通过连续应用产生式规则产生的语法可变标记。

   context-free grammar
      -- 每个产生式规则的左侧仅由单个非终结符组成的语法。

   nonterminal
     -- 参见 *nonterminal symbol*。

   keyword
     -- 在语言中永久预定义其含义的*保留字*之一。

   variable
     -- 参见 *variable declaration*。

   variable declaration
     -- 引入新的命名变量的声明，可以为其分配可修改的初始值。

   constant
     -- 参见 *constant declaration*。

   constant declaration
     -- 引入新变量的声明，只能在实例化时为其分配一次不可变的初始值。

   grammar
     -- 描述编程语言解释为正确的终结符和非终结符的可能序列的规则集合。

     语法是一组产生式。每个产生式由一个抽象符号（非终结符）作为其左侧，以及一个非终结符和终结符符号序列作为其右侧组成。
     每个产生式都有字符 '``:``' 作为左右两侧之间的分隔符，以及字符 '``;``' 作为结束标记。

   production
     -- 编程语言解释为正确的终结符和非终结符序列。

   white space
     -- 将标记彼此分开的词汇输入元素之一，以提高源代码可读性并避免歧义。

   widening conversion
     -- 不会导致数值整体大小信息丢失的转换。

   narrowing conversion
     -- 可能导致数值整体大小信息丢失，并可能丢失精度和范围的转换。

   function types conversion
     -- 一种函数类型到另一种函数类型的转换。

   casting conversion
     -- 将强制转换表达式的操作数转换为显式指定类型的转换。

   method
     -- 由类型参数、参数类型和返回类型组成的有序三元组。

   abstract declaration
     -- 指定方法名称和签名的普通接口方法声明。


   overloading
     -- 在同一类、接口、函数或构造函数中继承或声明的不同方法具有相同名称，且它们的签名不是重载等价的情况。

   shadowing
     -- 派生类引入与其基类同名字段的情况。

   package level scope
      -- 在包级别声明的名称，可在整个包中访问，如果导出，也可在其他包中访问。

   module level scope
     -- 仅适用于单独模块的名称。它可在整个模块中访问，如果导出，也可在其他包中访问。

   class level scope
     -- 在类内部声明的名称。它可在类内部访问，有时（通过访问修饰符或通过派生类）也可在类外部访问。
  
   interface level scope
     -- 在接口内部声明的名称。它可在接口内部和外部访问。

   function parameter scope
     -- 函数声明中类型参数名称的作用域。它与整个声明相同。

   method scope
     -- 在方法（函数）声明体内立即声明的名称的作用域。方法作用域与方法（函数）声明体从声明位置到体结束的部分相同。

   function scope
     -- 与 *method scope* 相同。

   type parameter scope
     -- 在类或接口中声明的类型参数的名称。类型参数作用域与整个声明相同（静态成员声明除外）。

   static member
     -- 与特定类实例无关的类成员。可以通过使用限定名称表示法（限定是类的名称）在整个程序中使用静态成员。

   linearization
     -- 对联合类型中所有嵌套类型进行去嵌套，以不包含更多联合类型的扁平线形式呈现它们。

   fit into (v.)
     -- 属于实体，或可隐式转换（参见 :ref:`Widening Numeric Conversions`）为实体。

   match (v.)
     -- 对应于实体。

   own (adj.)
     -- 在类、接口、类型等中文本声明的成员，与从基类（超类）、基接口（超接口）、基类型（超类型）等继承的成员相对。

   supercomponent (base component, parent component)
     -- 从中派生另一个组件的组件。

   subcomponent (derived component, child component)
     -- 由另一个组件产生、继承和依赖的组件。

.. raw:: pdf

   PageBreak
