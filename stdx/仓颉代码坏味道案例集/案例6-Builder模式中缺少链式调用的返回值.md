# 案例6：Builder模式缺少参数验证和不可变设计

## 1、问题代码

```cangjie
public class SecurityConfigBuilder {
    var port: Int32 = 8080
    var timeout: Int64 = 5000
    var maxConnections: Int64 = 100
    var sslEnabled: Bool = false

    public func port(p: Int32): SecurityConfigBuilder {
        this.port = p  // 错误：没有验证端口范围
        return this
    }

    public func timeout(t: Int64): SecurityConfigBuilder {
        this.timeout = t  // 错误：没有验证超时值
        return this
    }

    public func maxConnections(max: Int64): SecurityConfigBuilder {
        this.maxConnections = max  // 错误：没有验证连接数
        return this
    }

    public func build(): SecurityConfig {
        // 错误：构建时没有进行最终验证
        return SecurityConfig(port, timeout, maxConnections, sslEnabled)
    }
}
```

## 2、代码说明

Builder模式虽然支持链式调用，但缺少参数验证，可能导致构建出无效或不安全的配置对象。同时，构建过程中直接修改内部状态，违反了不可变设计原则。

## 3、问题影响

- **安全风险**：无效参数可能导致安全漏洞（如端口号超出范围）
- **运行时错误**：配置错误在运行时才被发现，难以调试
- **违反防御性编程原则**：应该在构建时就验证参数有效性
- **代码可维护性差**：缺少验证逻辑，难以保证配置的正确性

## 4、修改方案

```cangjie
public class SecurityConfigBuilder {
    private var port: Int32 = 8080
    private var timeout: Int64 = 5000
    private var maxConnections: Int64 = 100
    private var sslEnabled: Bool = false

    const MIN_PORT = 1
    const MAX_PORT = 65535
    const MIN_TIMEOUT = 1000
    const MAX_TIMEOUT = 300000
    const MIN_CONNECTIONS = 1
    const MAX_CONNECTIONS = 100000

    public func port(p: Int32): SecurityConfigBuilder {
        if (p < MIN_PORT || p > MAX_PORT) {
            throw IllegalArgumentException("端口号必须在 [${MIN_PORT}, ${MAX_PORT}] 范围内，当前值: ${p}")
        }
        this.port = p
        return this
    }

    public func timeout(t: Int64): SecurityConfigBuilder {
        if (t < MIN_TIMEOUT || t > MAX_TIMEOUT) {
            throw IllegalArgumentException("超时时间必须在 [${MIN_TIMEOUT}, ${MAX_TIMEOUT}] 毫秒范围内，当前值: ${t}")
        }
        this.timeout = t
        return this
    }

    public func maxConnections(max: Int64): SecurityConfigBuilder {
        if (max < MIN_CONNECTIONS || max > MAX_CONNECTIONS) {
            throw IllegalArgumentException("最大连接数必须在 [${MIN_CONNECTIONS}, ${MAX_CONNECTIONS}] 范围内，当前值: ${max}")
        }
        this.maxConnections = max
        return this
    }

    public func sslEnabled(enabled: Bool): SecurityConfigBuilder {
        this.sslEnabled = enabled
        return this
    }

    public func build(): SecurityConfig {
        // 构建时进行最终验证，确保配置完整且有效
        if (sslEnabled && port == 80) {
            throw IllegalStateException("启用SSL时不能使用HTTP默认端口80，建议使用443")
        }
        return SecurityConfig(port, timeout, maxConnections, sslEnabled)
    }
}

// 使用示例
let config = SecurityConfigBuilder()
    .port(8443)
    .timeout(30000)
    .maxConnections(1000)
    .sslEnabled(true)
    .build()  // 链式调用，且所有参数都经过验证
```