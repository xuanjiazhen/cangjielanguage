# 案例3：unsafe块使用不当，缺少资源释放

## 1、问题代码

```cangjie
public func processData(data: Array<Byte>): Int32 {
    unsafe {
        let ptr = acquireArrayRawData(data)
        // 直接使用指针，但忘记释放
        let result = nativeFunction(ptr.pointer, data.size)
        return result  // 错误：没有释放资源
    }
}
```

## 2、代码说明

在 `unsafe` 块中获取了原始指针资源，但忘记在 `finally` 块中释放，可能导致资源泄漏。

## 3、问题影响

- **资源泄漏**：内存或文件句柄等资源未正确释放
- **潜在崩溃风险**：长时间运行可能导致资源耗尽
- **不符合仓颉安全编程规范**：仓颉强调资源安全管理

## 4、修改方案

```cangjie
public func processData(data: Array<Byte>): Int32 {
    unsafe {
        let handle: CPointerHandle<Byte> = acquireArrayRawData(data)
        try {
            return nativeFunction(handle.pointer, data.size)
        } finally {
            releaseArrayRawData(handle)  // 确保资源释放
        }
    }
}
```
