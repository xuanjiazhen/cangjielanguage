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

.. _Error Handling:

错误处理
##############

.. meta:
    frontend_status: Done

|LANG| 旨在提供一流的支持，以响应程序中的不同错误情况并从中恢复。正常程序执行可能因两种情况的发生而中断：

-  运行时错误（例如，空指针解引用、数组边界检查或除以零）；

-  操作完成失败（例如，如果文件在指定路径上不存在、没有读取权限或其他情况，从磁盘读取和处理文件数据的任务可能会失败）。

本规范中的术语*错误*表示所有类型的错误情况。

.. index::
   execution
   null pointer dereferencing
   runtime error
   array bounds checking
   completion
   normal execution
   normal completion
   completion failure
   path
   read permission

|

.. _Errors:

错误
******

.. meta:
    frontend_status: Done

*Error* 是所有错误情况的基类。通常不需要定义新的错误类，因为各种情况的基本错误类（例如，``ArrayIndexOutOfBoundsError``）都在标准库中定义（参见 :ref:`Standard Library`）。

但是，开发人员可以通过使用 ``Error`` 类本身或 ``Error`` 的子类来处理新的错误情况。下面提供了一个错误处理示例：

.. index::
   error
   class
   error handling
   derived class

|

.. code-block:: typescript
   :linenos:

   class UnknownError extends Error { // User-defined error class 
      error: Error
      constructor (error: Error) {
         super()
         this.error = error
      }
    }

    function get_array_element<T>(array: T[], index: number): T|null {
        try {
          return array[index] // access array
        }
        catch (error) {
          if (error instanceof ArrayIndexOutOfBoundsError) // invalid index detected
             return null
          throw new UnknownError (error) // Unknown error occurred
        }
    }

在大多数情况下，错误由 |LANG| 运行时系统或标准库（参见 :ref:`Standard Library`）代码引发。

可以通过 ``throw`` 语句（参见 :ref:`Throw Statements`）创建和引发新的错误情况。

通过使用 ``try`` 语句（参见 :ref:`Try Statements`）来处理错误。

**注意**。并非所有错误都可以恢复。

.. index::
   runtime system
   standard libraty
   generic class
   subclass
   error situation
   throw statement
   error
   try statement

.. code-block:: typescript
   :linenos:

    function handleAll(
      actions : () => void,
      handling_actions : () => void)
    {
      try {
        actions()
      }
      catch (x) { // Type of x is Error
          handling_actions()
      }
    }

.. raw:: pdf

   PageBreak

