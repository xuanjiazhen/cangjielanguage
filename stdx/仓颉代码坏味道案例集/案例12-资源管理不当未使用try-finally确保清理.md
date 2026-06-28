# 案例12：资源管理不当，未使用try-finally确保清理

## 1、问题代码

```cangjie
public func readFile(path: String): String {
    let file = File.open(path)  // 打开文件
    let content = file.readAll()  // 读取内容
    file.close()  // 错误：如果readAll()抛出异常，文件不会被关闭
    return content
}

public func processWithLock(lock: Mutex, action: () -> Unit): Unit {
    lock.lock()  // 获取锁
    action()  // 执行操作
    lock.unlock()  // 错误：如果action()抛出异常，锁不会被释放
}
```

## 2、代码说明

代码在获取资源（文件、锁等）后，如果后续操作抛出异常，资源可能不会被正确释放，应该使用 `try-finally` 确保资源清理。

## 3、问题影响

- **资源泄漏**：文件句柄、锁等资源可能泄漏
- **死锁风险**：锁未释放可能导致死锁
- **不符合仓颉资源管理规范**：应该使用try-finally或自动资源管理

## 4、修改方案

```cangjie
public func readFile(path: String): String {
    let file = File.open(path)
    try {
        return file.readAll()
    } finally {
        file.close()  // 确保文件总是被关闭
    }
}

public func processWithLock(lock: Mutex, action: () -> Unit): Unit {
    lock.lock()
    try {
        action()
    } finally {
        lock.unlock()  // 确保锁总是被释放
    }
}

// 或者使用synchronized（更推荐）
public func processWithLock(lock: Mutex, action: () -> Unit): Unit {
    synchronized(lock) {
        action()
    }  // synchronized自动管理锁的获取和释放
}
```
