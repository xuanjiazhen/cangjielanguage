# 仓颉异常对象创建时采集栈帧 PC 的实现说明

## 目标

在异常对象创建阶段，运行时直接给上层提供“当前所有托管栈帧的 PC 指针数组”，用于：

- 在异常对象上额外保存原始 PC 序列
- 后续按需延迟解码栈信息，而不是只依赖字符串化后的堆栈
- 给诊断、崩溃上报或 IDE 工具保留更低层的栈原始数据

## 现状

运行时已经在 [runtime/src/CompilerCalls.cpp](src/CompilerCalls.cpp#L493) 的 `MCC_FillInStackTraceImpl` 中做了异常初始化时的栈采集：

- `StackManager::RecordLiteFrameInfos(...)` 会对当前托管栈做一次 unwind
- 结果落到 `ExceptionWrapper::liteFrameInfos`
- `liteFrameInfos` 的每一帧按三元组编码：`{ip, startPC, funcDesc}`

对应实现可见：

- [runtime/src/StackManager.cpp](src/StackManager.cpp#L108)
- [runtime/src/UnwindStack/StackInfo.cpp](src/UnwindStack/StackInfo.cpp#L169)

这意味着“当前帧 PC 数组”其实已经隐含在 `liteFrameInfos` 里了，取每组三元组的第一个元素即可，无需重新设计新的 unwind 数据结构。

## 这次尝试修改做了什么

### 1. 在 `ExceptionWrapper` 中新增 `framePCs`

文件：

- [runtime/src/Exception/Exception.h](src/Exception/Exception.h)

新增了 `framePCs` 成员和 `GetFramePCs()` 访问器，用来缓存“纯 PC 数组”。

这样做的目的不是替代 `liteFrameInfos`，而是把“面向上层直接消费的数据”与“运行时内部栈元数据”分开。

### 2. 在 `CompilerCalls.cpp` 中抽出统一采集逻辑

文件：

- [runtime/src/CompilerCalls.cpp](src/CompilerCalls.cpp)

新增了两个内部帮助函数：

- `RecordCurrentExceptionFrames(ExceptionWrapper&)`
- `BuildInt64Array(...)`

其中 `RecordCurrentExceptionFrames` 做三件事：

1. 调用 `StackManager::RecordLiteFrameInfos(...)` 采集当前托管栈
2. 复用现有 SOF 裁剪逻辑，保证和原 `MCC_FillInStackTraceImpl` 的行为一致
3. 从 `liteFrameInfos` 中按步长 3 提取每帧的 `ip`，填入 `framePCs`

### 3. 新增运行时接口 `MCC_FillInExceptionFramePCsImpl`

文件：

- [runtime/src/CompilerCalls.h](src/CompilerCalls.h)
- [runtime/src/CompilerCalls.cpp](src/CompilerCalls.cpp)
- [runtime/src/CommonAlias.h](src/CommonAlias.h)
- [runtime/src/MacAlias.h](src/MacAlias.h)

新增接口：

```c
extern "C" ArrayRef MCC_FillInExceptionFramePCsImpl(const TypeInfo* arrayInfo);
```

用途：

- 在异常对象初始化代码里直接调用
- 传入目标 `Array<Int64>` 的类型信息
- 返回内容为当前托管栈各帧的 `ip` 数组

同时导出了 `CJ_MCC_FillInExceptionFramePCsImpl` 别名，便于编译器/标准库从统一命名空间接入。

## 推荐接入点

如果语言侧异常对象需要同时保存：

- 现有 `stackTrace` 三元组数组
- 新的 `framePCs` 原始 PC 数组

建议在异常对象初始化阶段按如下顺序接入：

1. 调用 `CJ_MCC_FillInStackTraceImpl(...)` 保存现有栈跟踪数据
2. 调用 `CJ_MCC_FillInExceptionFramePCsImpl(...)` 保存纯 PC 数组

如果只需要原始 PC，不需要完整三元组，也可以只调用新接口。

## 当前尝试的限制

这次改动是 runtime 侧的最小落地，还没有同步改编译器或标准库的异常对象定义，因此：

- 运行时已经能返回 PC 数组
- 但异常对象本身是否真正持有这个字段，还取决于上层是否新增字段并调用新接口

另外，这个实现为了保证接口单独可用，在 `MCC_FillInExceptionFramePCsImpl` 中会重新采集一次当前栈；如果后续确认异常初始化阶段一定会先调用 `MCC_FillInStackTraceImpl`，可以进一步优化成“复用同一次采集结果，不重复 unwind”。

## 后续建议

如果要继续把这条链路做完整，下一步应当是：

1. 在标准库异常基类上新增一个保存 `Array<Int64>` 的字段
2. 在异常对象初始化代码里调用 `CJ_MCC_FillInExceptionFramePCsImpl`
3. 在调试/上报工具侧优先消费这个原始 PC 数组，再决定是否做延迟解码