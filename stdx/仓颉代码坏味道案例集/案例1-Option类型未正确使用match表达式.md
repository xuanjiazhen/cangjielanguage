# 案例1：Option类型未正确使用getOrThrow，使用默认异常而非自定义异常

## 1、问题代码

```cangjie
public func getUserName(userId: Int64): String {
    let user = findUser(userId)  // 返回 Option<User>
    // 错误：使用默认的getOrThrow()，没有指定自定义异常
    // 会抛出默认的NoSuchElementException，异常信息不够具体
    return user.getOrThrow().name
}

public func processConfig(config: Option<Config>): Unit {
    // 错误：使用默认的getOrThrow()，异常信息不友好
    let cfg = config.getOrThrow()  // 抛出默认异常，无法提供上下文信息
    cfg.apply()
}

public func getValue(opt: Option<Int>): Int {
    // 错误：使用默认的getOrThrow()，无法提供业务相关的错误信息
    return opt.getOrThrow()
}

public func loadUserData(userId: Int64): UserData {
    let user = findUser(userId)
    // 错误：使用默认异常，调试时难以定位问题
    return user.getOrThrow().getData()
}
```

## 2、代码说明

代码使用默认的 `getOrThrow()` 方法（不指定任何参数）来获取 `Option` 的值。当值为 `None` 时，会抛出默认的 `NoSuchElementException`，这种异常信息不够具体，无法提供业务上下文，不利于调试和错误处理。

**推荐做法**：使用 `getOrThrow({ => CustomException(...) })` 指定自定义异常，可以提供更具体的错误信息和业务上下文。

## 3、问题影响

- **异常信息不友好**：默认的 `NoSuchElementException` 无法提供业务相关的错误信息
- **调试困难**：无法从异常信息中了解具体的业务场景和失败原因
- **错误处理不便**：调用者难以根据异常类型进行精确的错误处理
- **不符合仓颉最佳实践**：应该使用自定义异常提供更具体的错误信息

## 4、修改方案

```cangjie
// 方案1：使用getOrThrow指定自定义异常（推荐）
public func getUserName(userId: Int64): String {
    let user = findUser(userId)
     // 使用自定义异常，提供具体的错误信息和业务上下文
    return user.getOrThrow({ => UserNotFoundException("用户不存在: ${userId}") }).name
}

public func processConfig(config: Option<Config>): Unit {
    // 使用自定义异常，提供配置相关的错误信息
    let cfg = config.getOrThrow({ => IllegalStateException("配置不能为空，请先初始化配置") })
    cfg.apply()
}

public func getValue(opt: Option<Int>): Int {
    // 使用自定义异常，提供业务相关的错误信息
    return opt.getOrThrow({ => IllegalArgumentException("值不能为空，请提供有效的整数值") })
}

public func loadUserData(userId: Int64): UserData {
    let user = findUser(userId)
    // 使用自定义异常，包含用户ID等上下文信息
    return user.getOrThrow({ => UserNotFoundException("无法加载用户数据，用户ID不存在: ${userId}") }).getData()
}

// 方案2：先判断再使用getOrThrow（如果需要在判断时做额外处理）
public func processWithValidation(opt: Option<Data>): String {
    if (opt.isNone()) {
        // 可以在判断时进行额外的验证或日志记录
        log.warn("数据为空，无法处理")
        throw BusinessException("数据验证失败：数据不能为空")
    }
    // 此时可以安全使用getOrThrow，因为已经明确判断不为空
    // 但即使如此，也推荐使用自定义异常
    return opt.getOrThrow({ => BusinessException("数据验证失败：数据不能为空") }).process()
}

// 方案3：使用match表达式（适用于需要处理None情况的场景）
public func getValueWithDefault(opt: Option<Int>, defaultValue: Int): Int {
    match (opt) {
        case Some(v) => v
        case None => defaultValue
    }
}

// 方案4：使用if-let语法（适用于需要处理None情况的场景）
public func processIfPresent(config: Option<Config>): Unit {
    if (let Some(cfg) <- config) {
        cfg.apply()
    } else {
        // 明确处理None情况，提供友好的错误信息
        throw IllegalStateException("配置未初始化，无法执行操作")
    }
}
```

**总结**：
- **不推荐**：使用 `opt.getOrThrow()`（默认异常）
- **推荐**：使用 `opt.getOrThrow({ => CustomException("具体错误信息") })`（自定义异常）
- **替代方案**：使用 `match` 或 `if-let` 处理 `None` 情况（适用于需要特殊处理的场景）
