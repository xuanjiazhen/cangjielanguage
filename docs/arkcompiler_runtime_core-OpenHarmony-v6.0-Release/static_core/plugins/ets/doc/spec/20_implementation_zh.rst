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

.. _Implementation Details:

实现细节
######################

.. meta:
    frontend_status: Partly
    todo: Implement Type.from in stdlib

本节讨论重要的实现细节。

.. _Import Path Lookup:

导入路径查找
******************

.. meta:
    frontend_status: Done

如果导入路径 ``<some path>/name`` 被解析为文件夹 '*name*' 中的路径，则编译器执行以下查找序列：

-   如果文件夹包含文件 ``index.ets``，则此文件作为用 |LANG| 编写的单独模块导入；

-   如果文件夹包含文件 ``index.ts``，则此文件作为用 |TS| 编写的单独模块导入；

-   否则，编译器导入由文件 ``name/*.ets`` 构成的包。

.. index::
   implementation
   import path
   path
   folder
   file
   compiler
   lookup sequence
   module
   separate module
   package

|

.. _Compilation Units in Host System:

主机系统中的编译单元
********************************

.. meta:
    frontend_status: Done

模块和包以主机系统确定的方式创建和存储。模块和包在文件系统中的确切存储方式由编译器和其他工具的特定实现决定。

一个简单的实现总结在以下示例中：

-  模块（包模块）存储在单个文件中。

-  所有包模块都存储在同一个文件夹的文件中。

-  可以存储多个单独模块的文件夹（一个源文件包含一个单独模块或包模块）。

-  存储单个包的文件夹不得包含来自其他包的单独模块文件或包模块。

.. index::
   compilation unit
   host system
   storage
   storage management
   module
   package
   separate module
   file system
   implementation
   package module
   file
   folder
   source file

|

.. _How to get type via reflection:

如何通过反射获取类型
******************************

.. meta:
    frontend_status: None

|LANG| 标准库（参见 :ref:`Standard Library`）提供了一个伪泛型静态方法 ``Type.from<T>()``，编译器在编译期间以特定方式处理该方法。调用此方法允许获取表示运行时类型 ``T`` 的类型 ``Type`` 的值。

.. code-block:: typescript
   :linenos:

    let type_of_int: Type = Type.from<int>()
    let type_of_string: Type = Type.from<String>()
    let type_of_array_of_int: Type = Type.from<int[]>()
    let type_of_number: Type = Type.from<number>()
    let type_of_Object: Type = Type.from<Object>()

    class UserClass {}
    let type_of_user_class: Type = Type.from<UserClass>()

    interface SomeInterface {}
    let type_of_interface: Type = Type.from<SomeInterface>()

.. index::
   pseudogeneric static method
   static method
   compiler
   method call
   call
   method
   variable
   runtime

对类型 ``T`` 有一些限制，详细信息请参见 :ref:`Standard Library`。

|

.. _Generic and Function Types Peculiarities:

泛型和函数类型的特性
****************************************

当前编译器和运行时实现使用类型擦除。类型擦除影响泛型和函数类型的行为。预计将来会发生变化。在 :ref:`InstanceOf Expression` 的编译时错误列表的最后一个要点中提供了一个特定示例。

.. index::
   generic
   function type
   compiler
   runtime implementation
   type erasure
   instanceof expression

|

.. _Keyword struct and ArkUI:

关键字 ``struct`` 和 ArkUI
****************************

.. meta:
    frontend_status: Done

当前编译器保留关键字 ``struct``，因为它在旧版 ArkUI 代码中使用。此关键字可以用作 :ref:`Class declarations` 中关键字 ``class`` 的替代。用关键字 ``struct`` 标记的类声明由 ArkUI 插件处理，并替换为使用特定 ArkUI 类型的类声明。

.. index::
   compiler
   keyword struct
   keyword class
   class declaration
   ArkUI plugin
   ArkUI type
   ArkUI code

|

.. OutOfMemoryError for Primitive Type Operations:

基本类型操作的 ``OutOfMemoryError``
**************************************************

某些基本类型操作（例如，递增、递减和赋值）的执行可能会抛出 ``OutOfMemoryError``（参见 :ref:`Error Handling`），如果需要分配新对象但可用内存不足以执行该操作。

.. index::
   primitive type
   primitive type operation
   operation
   increment
   decrement
   assignment
   error
   allocation
   object
   available memory

.. raw:: pdf

   PageBreak

