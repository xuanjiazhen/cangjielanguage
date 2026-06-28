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

.. _Enumerations:

枚举
############

.. meta:
    frontend_status: Done

枚举类型 ``enum`` 指定一个不同的用户定义类型，具有一组定义其可能值的命名常量。

*枚举声明*的语法如下所示：

.. code-block:: abnf

    enumDeclaration:
        'const'? 'enum' identifier (':' type)? '{' enumConstantList? '}'
        ;

    enumConstantList:
        enumConstant (',' enumConstant)* ','?
        ;

    enumConstant:
        identifier ('=' constantExpression)?
        ;

.. index::
   enumeration
   type enum
   user-defined type
   constant
   named constant

支持类型 ``const enum`` 以与 |TS| 保持源代码级别的兼容性。类型 ``const`` 被跳过，因为它在 |LANG| 中对 ``enum`` 语义没有影响。

具有显式指定类型值的枚举在此处描述：:ref:`Enumeration with explicit type`。

除了枚举常量初始化表达式外，必须通过类型限定来访问枚举常量：

.. code-block:: typescript
   :linenos:

    enum Color { Red, Green, Blue }
    let c: Color = Color.Red

    enum Flags { Read, Write, ReadWrite = Read | Write }
    // No need to use Flags.Read | Flags.Write in initialization


如果枚举类型被导出，则所有枚举常量都会与必需的限定一起导出。

例如，如果 *Color* 被导出，则所有像 ``Color.Red`` 这样的常量都会与必需的限定 ``Color`` 一起导出。

.. index::
   source-level compatibility
   const enum
   semantics
   qualification
   access
   accessibility
   enumeration constant
   enumeration type
   enum constant
   const enum

枚举常量的值可以按以下方式设置：

-  显式设置为数字常量表达式（类型为 ``int`` 或 ``long`` 的表达式）或类型为 ``string`` 的常量表达式；或
-  通过省略常量表达式隐式设置。

如果省略常量表达式，则枚举常量的值隐式设置为整数值（参见 :ref:`Enumeration Integer Values`）。

如果整数或 ``string`` 类型的枚举常量组合在一个枚举中，则会发生 :index:`compile-time error`。

.. index::
   enum constant
   numeric constant expression
   type int
   constant expression
   numeric value
   enumeration constant
   integer type
   string type
   enumeration

所有枚举常量值所属的类型称为*枚举基类型*。它是 ``int``、``long`` 或 ``string`` 之一。

.. index::
   enumeration base type

任何枚举常量都是 ``enumeration`` 类型。枚举常量到整数类型或类型 ``string`` 的隐式转换（参见 :ref:`Enumeration to Constants Type Conversions`）取决于常量的类型。

此外，所有枚举常量名称必须是唯一的。否则，会发生 :index:`compile-time error`。

.. code-block:: typescript
   :linenos:

    enum E1 { A, B = "hello" }     // compile-time error
    enum E2 { A = 5, B = "hello" } // compile-time error
    enum E3 { A = 5, A = 77 }      // compile-time error
    enum E4 { A = 5, B = 5 }       // OK! values can be the same

支持空 ``enum`` 作为与 |TS| 兼容的边界情况。

.. code-block:: typescript
   :linenos:

    enum Empty {} // OK


.. index::
   enumeration constant
   type enumeration
   conversion
   type string
   constant
   expression
   enum
   compatibility

|

.. _Enumeration Integer Values:

枚举整数值
**************************

.. meta:
    frontend_status: Done

如果枚举常量未指定值，则 ``enum`` 常量的整数值会隐式设置。

可以使用类型为 ``int`` 或 ``long`` 的常量表达式显式设置值：

.. index::
   enumeration integer value
   integer value
   enum constant
   enumeration constant
   integer type
   value
   expression
   constant expression
   type int
   type long

.. code-block:: typescript
   :linenos:

    enum Background { White = 0xFF, Grey = 0x7F, Black = 0x00 }
    enum LongEnum { A = 0x7FFF_FFFF_1, B, C }

选择使用哪种类型——``int`` 或 ``long``——基于与整数字面量相同的原则（参见 :ref:`Integer Literals`）。

如果所有常量都没有值，则第一个常量被赋值为零。其他常量被赋值为紧邻的前一个常量的值加一。

如果某些但不是所有常量都显式设置了值，则常量的值按以下规则设置：

-  没有显式值的第一个常量的值被赋值为零。
-  具有显式值的常量具有该显式值。
-  不是第一个且没有显式值的常量取紧邻的前一个常量的值加一。

在下面的示例中，``Red`` 的值是 0，``Blue`` 的值是 5，``Green`` 的值是 6：

.. code-block:: typescript
   :linenos:

    enum Color { Red, Blue = 5, Green }

.. index::
   type int
   type long
   integer literal
   assignment
   constant
   value
   assignment

|

.. _Enumeration String Values:

枚举字符串值
*************************

.. meta:
    frontend_status: Done

枚举常量的字符串值必须显式设置：

.. code-block:: typescript
   :linenos:

    enum Commands { Open = "fopen", Close = "fclose" }

.. index::
   string value
   value
   enumeration
   enumeration constant

|

.. _Enumeration Operations:

枚举操作
**********************

.. meta:
    frontend_status: Done

可以使用方法 ``toString`` 将枚举常量的值转换为类型 ``string``：

.. index::
   enumeration constant
   type string
   method

.. code-block:: typescript
   :linenos:

    enum Color { Red, Green = 10, Blue }
    let c: Color = Color.Green
    console.log(c.toString()) // prints: 10

可以通过此枚举类型的值对枚举类型的名称进行索引以获取常量的名称：

.. code-block:: typescript
   :linenos:

    enum Color { Red, Green = 10, Blue }
    let c: Color = Color.Green
    console.log(Color[c]) // prints: Green

如果多个枚举常量具有相同的值，则文本上最后一个常量具有优先级：

.. code-block:: typescript
   :linenos:

    enum E { One = 1, one = 1, oNe = 1 }
    console.log(E[1 as E]) // prints: oNe


枚举类型和常量可用的其他方法在实验性特性章节的 :ref:`Enumeration Methods` 中讨论。

.. index::
   method
   enumeration type
   constant

.. raw:: pdf

   PageBreak
