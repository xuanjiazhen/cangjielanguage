# 代码审查报告

- **提交**: `58a855d` feat: add Package, CustomTypeDef and update Type
- **作者**: kangyi <kangyi9@h-partners.com>
- **日期**: 2026-03-03
- **审查范围**: 31 个文件，+16,088 / -1,093 行

---

## 一、严重问题（Bug）

### 1.1 ClassLikeDef.printTitle() 中 StringBuilder 自引用导致输出内容翻倍

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/class_def.cj` |
| **行号** | 第 95–103 行 |
| **问题描述** | `superClassStr.append(superClassStr)` 将 StringBuilder 追加到自身，导致输出内容翻倍。例如当 `superClass` 为 `"Foo"` 且有接口时，输出变为 `"Foo & Foo & "` 而非预期的 `"Foo & "`。这是一个明确的逻辑 Bug。 |
| **关联坏味道** | — |

**问题代码：**

```cangjie
protected override func printTitle(): String {
    let superClassStr = StringBuilder()
    if (let Some(superClass) <- _superClass) {
        superClassStr.append(superClass.toString())
        superClassStr.append(if (implementedInterfaceTypes.isEmpty()) { " <: " } else { " & " })
        superClassStr.append(superClassStr)  // ← BUG: 自引用
    }
    return super.printTitle() + superClassStr.toString()
}
```

**建议修改：** 移除第三行 `append(superClassStr)` 或替换为正确的追加目标。根据语义分析，此方法意图是在父类 `printTitle()` 结果后追加 `" <: superClassName"` 格式的继承关系。建议重写为：

```cangjie
protected override func printTitle(): String {
    let result = StringBuilder()
    result.append(super.printTitle())
    if (let Some(superClass) <- _superClass) {
        if (implementedInterfaceTypes.isEmpty()) {
            result.append(" <: ")
        } else {
            result.append(" & ")
        }
        result.append(superClass.toString())
    }
    return result.toString()
}
```

---

### 1.2 Attribute 枚举中 AttrBegin 和 Static 共享相同位索引

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/attribute.cj` |
| **行号** | 第 125–126 行 |
| **问题描述** | `toUInt64()` 中 `AttrBegin` 和 `Static` 均映射到位索引 `0`。在 `setAttr` 中通过位移操作设置属性时，`AttrBegin` 和 `Static` 会互相干扰。虽然 `AttrBegin` 注释为 "just a placeholder"，但作为哨兵值与实际属性共享位空间是危险的。 |
| **关联坏味道** | 案例13（魔法数字和硬编码值） |

**问题代码：**

```cangjie
case AttrBegin              => 0  // just a placeholder
case Static                 => 0  // ← 与 AttrBegin 冲突！
```

**建议修改：** 方案一：将 `AttrBegin` 的 `toUInt64()` 返回 `ATTR_SIZE`（与 `AttrEnd` 同理，使其永远不会被 `setAttr` 接受）；方案二：在 `setAttr` 中显式拒绝 `AttrBegin` 和 `AttrEnd`。

---

## 二、重要问题

### 2.1 公开 API 拼写错误：`getSuperTypesRecusively` 应为 `getSuperTypesRecursively`

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/custom_type_def.cj`（第 569、573 行）、`src/stdx/chir/type.cj`（第 652、654、807、1742 行） |
| **问题描述** | 公开方法名 `getSuperTypesRecusively` 缺少字母 `r`，正确拼写应为 `getSuperTypesRecursively`。此为公开 API，一旦发布将难以在不破坏兼容性的情况下修改。 |
| **关联坏味道** | — |

**建议修改：** 全局搜索替换 `Recusively` → `Recursively`，涉及方法名、注释和文档。

---

### 2.2 中文文档 VArrayType 链接锚点错误

| 项目 | 内容 |
|------|------|
| **文件** | `doc/libs_stdx/chir/chir_package_overview.md` |
| **行号** | 第 54 行 |
| **问题描述** | VArrayType 行链接目标为 `#class-vartype`，但实际锚点为 `#class-varraytype`。点击该链接将无法跳转到正确位置。英文版文档中该链接是正确的。 |
| **关联坏味道** | — |

**问题代码：**

```markdown
| [VArrayType](./chir_package_api/chir_package_classes.md#class-vartype) | 定长 VArray 类型。 |
```

**建议修改：**

```markdown
| [VArrayType](./chir_package_api/chir_package_classes.md#class-varraytype) | 定长 VArray 类型。 |
```

---

### 2.3 大量无参 `getOrThrow()` 调用缺少上下文异常信息

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/type.cj`、`src/stdx/chir/custom_type_def.cj`、`src/stdx/chir/class_def.cj`、`src/stdx/chir/struct_def.cj`、`src/stdx/chir/enum_def.cj`、`src/stdx/chir/utils/utils.cj` |
| **行号** | 共计约 60+ 处 |
| **问题描述** | 全部使用无参 `getOrThrow()` 形式，当类型转换失败或 Option 为 None 时，仅抛出默认 `NoSuchElementException`，没有任何业务上下文信息，极难定位问题根源。 |
| **关联坏味道** | **案例1** — Option 未正确使用 `getOrThrow`，使用默认异常而非自定义异常 |

**典型问题代码示例（class_def.cj:43）：**

```cangjie
public prop classType: ClassLikeType {
    get() {
        return (_type.getOrThrow() as ClassLikeType).getOrThrow()
    }
}
```

**建议修改：** 对关键的公开 API 属性和方法中的 `getOrThrow()`，使用带 lambda 的形式提供上下文信息：

```cangjie
public prop classType: ClassLikeType {
    get() {
        let ty = _type.getOrThrow({ => Exception("ClassLikeDef '${_identifier}' has no associated type") })
        return (ty as ClassLikeType).getOrThrow({ => Exception("Type of '${_identifier}' is not ClassLikeType") })
    }
}
```

**需优先处理的高风险位置：**

| 文件 | 行号 | 说明 |
|------|------|------|
| `class_def.cj` | 43 | `classType` 属性的双重 `getOrThrow()` |
| `struct_def.cj` | 41 | `structType` 属性 |
| `enum_def.cj` | 131 | `enumType` 属性 |
| `custom_type_def.cj` | 449 | `ty` 属性 |
| `custom_type_def.cj` | 359, 363 | `genericTypeParams` 属性内部转换 |
| `type.cj` | 1804, 1854–1855 | `classLikeDef` 属性和 `getSuperClassType()` |
| `type.cj` | 2052 | `FuncType.returnType` 属性 |
| `utils/utils.cj` | 107 | `meetClosureType` 中连续两次 `getOrThrow()` |

---

### 2.4 使用通用 `Exception` 而非特定异常类型

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/attribute.cj`（第 266、273 行）、`src/stdx/chir/utils/utils.cj`（第 59、76、165、184 行）、`src/stdx/chir/type.cj`（第 1721 行） |
| **问题描述** | 所有异常均使用基类 `Exception`，调用方无法按类型精细化 `catch`。例如 `attribute.cj` 中的越界检查应抛出 `IllegalArgumentException`，`type.cj` 中成员变量查找失败应抛出 `NoSuchElementException` 或自定义异常。 |
| **关联坏味道** | **案例2** — 异常处理不完整，缺少具体异常类型；**案例11** — 异常信息不够具体 |

**建议修改示例（attribute.cj）：**

```cangjie
// 修改前
throw Exception("set failed, Attribute index out of range")

// 修改后
throw IllegalArgumentException(
    "Cannot set attribute ${attr.toString()}: bit index ${bitIndex} exceeds ATTR_SIZE ${ATTR_SIZE}")
```

---

### 2.5 静态可变 CACHE 无并发同步保护

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/type.cj` |
| **行号** | 第 877、1309、1371、1436、1522、1796、1872、1931、1990、2111、2235 行 |
| **问题描述** | 共有 11 个 `private static var CACHE = HashMap<...>()` 用于类型缓存（CPointerType、RefType、BoxType、RawArrayType、VArrayType、ClassLikeType、StructType、EnumType、FuncType、GenericType、TupleType）。这些 HashMap 既无 `synchronized` 保护也无原子操作，多线程并发调用 `get()` 工厂方法时会发生数据竞争。 |
| **关联坏味道** | **案例8** — 并发访问共享状态缺少同步机制 |

**建议修改：** 若类型系统确定为单线程使用场景，应在文档中明确标注线程安全约束。若需支持多线程，使用 `Mutex` 或 `synchronized` 保护所有 CACHE 的读写操作。

---

## 三、一般问题

### 3.1 多个新文件缺少末尾换行符

| 项目 | 内容 |
|------|------|
| **文件** | `attribute.cj`、`chir_anno.cj`、`class_def.cj`、`struct_def.cj`、`extend_def.cj`、`enum_def.cj`、`custom_type_def.cj`、`CMakeLists.txt` 等共 14 个文件 |
| **问题描述** | POSIX 规范要求文本文件以换行符结尾。缺少末尾换行符可能在某些工具（diff、cat、编译器警告）中产生额外噪音。 |
| **关联坏味道** | — |

**建议修改：** 为所有新增文件添加末尾换行符。

---

### 3.2 attribute.cj 中 `setAttr` 的异常消息重复

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/attribute.cj` |
| **行号** | 第 266 行和第 273 行 |
| **问题描述** | `setAttr` 方法中 `enable=true` 和 `enable=false` 两个分支抛出完全相同的异常消息 `"set failed, Attribute index out of range"`，无法区分是设置还是清除操作失败。 |
| **关联坏味道** | **案例11** — 异常信息不够具体难以调试 |

**建议修改：** 区分操作类型：

```cangjie
throw IllegalArgumentException(
    "${if (enable) {"Enable"} else {"Disable"}} attribute ${attr.toString()} failed: bit index ${bitIndex} >= ATTR_SIZE")
```

---

### 3.3 局部变量可用 `let` 替代 `var`

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/base.cj`（第 20、31 行）、`src/stdx/chir/custom_type_def.cj`（第 195、622、647 行）、`src/stdx/chir/utils/to_string_utils.cj`（第 31 行） |
| **问题描述** | 多处使用 `var result = ArrayList<String>()` 声明局部变量，但变量自身引用在初始化后从未重新赋值（仅调用 `.add()` 等方法修改集合内容）。根据仓颉不可变优先原则，应使用 `let`。 |
| **关联坏味道** | **案例10** — 错误使用可变变量应该使用不可变变量 |

**建议修改：** 将这些位置的 `var` 改为 `let`，例如：

```cangjie
// 修改前
var result = ArrayList<String>()

// 修改后
let result = ArrayList<String>()
```

---

### 3.4 `printMemberVars` 使用 while 循环而非 for 循环

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/custom_type_def.cj` |
| **行号** | 第 666–676 行 |
| **问题描述** | `printMemberVars` 使用手动维护索引的 `while` 循环遍历 `_instanceVars`，而仓颉提供了更简洁的 `for-in` 语法。 |
| **关联坏味道** | — |

**问题代码：**

```cangjie
protected open func printMemberVars(indent: UInt64): String {
    let result = StringBuilder()
    var index = 0
    while (index < _instanceVars.size) {
        result.append("\n")
        result.append(indentToString(indent))
        result.append(_instanceVars[index].toString())
        index += 1
    }
    return result.toString()
}
```

**建议修改：**

```cangjie
protected open func printMemberVars(indent: UInt64): String {
    let result = StringBuilder()
    for (v in _instanceVars) {
        result.append("\n")
        result.append(indentToString(indent))
        result.append(v.toString())
    }
    return result.toString()
}
```

---

### 3.5 多个公开方法缺少文档注释

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/type.cj` |
| **行号** | 第 486–526 行 |
| **问题描述** | `isClosureType()`、`isClosureBaseType()`、`isClosureGenericBaseType()`、`isClosureInstBaseType()`、`isAnyTypeInStd()`、`isCTypeInStd()`、`isValueType()`、`isReferenceType()`、`isGenericRelated()` 等公开方法缺少文档注释（KDoc），与同文件中其他公开方法的注释风格不一致。 |
| **关联坏味道** | — |

**建议修改：** 为所有公开方法添加 `/** ... */` 文档注释，包括功能说明和返回值说明。

---

### 3.6 `attribute.cj` 注释中存在语法错误

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/attribute.cj` |
| **行号** | 第 48 行、第 53 行 |
| **问题描述** | 注释中 `is't` 应为 `isn't`，`does't` 应为 `doesn't`。 |
| **关联坏味道** | — |

**问题代码：**

```cangjie
NoReflectInfo | ///< Mark a `Value` is't used by `reflect` feature.
NoSideEffect |  ///< Mark a Func does't have side effect.
```

**建议修改：**

```cangjie
NoReflectInfo | ///< Mark a `Value` isn't used by `reflect` feature.
NoSideEffect |  ///< Mark a Func doesn't have side effect.
```

---

### 3.7 `Imported` 属性注释中混用中文标点

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/attribute.cj` |
| **行号** | 第 40 行 |
| **问题描述** | 注释中使用了中文顿号 `、`（`variable、func、enum、struct、class`），英文注释应使用英文逗号。 |
| **关联坏味道** | — |

**建议修改：**

```cangjie
// 修改前
Imported |  ///< Mark whether variable、func、enum、struct、class is imported from other package.

// 修改后
Imported |  ///< Mark whether variable, func, enum, struct, class is imported from other package.
```

---

### 3.8 `attribute.cj` 中 `SkipAnalysis` 注释拼写错误

| 项目 | 内容 |
|------|------|
| **文件** | `src/stdx/chir/attribute.cj` |
| **行号** | 第 57 行 |
| **问题描述** | 注释中 `skiped` 应为 `skipped`。 |
| **关联坏味道** | — |

---

## 四、构建配置相关

### 4.1 AddCangjieSource.cmake 中新增 SOURCES 参数仅做简单 glob 判断

| 项目 | 内容 |
|------|------|
| **文件** | `build/common/modules/AddCangjieSource.cmake` |
| **行号** | 第 68–81 行 |
| **问题描述** | 新增的 `SOURCES` 参数通过 `MATCHES "[*?]"` 判断是否为 glob 模式，但未处理 `**` 递归匹配和其他 glob 特殊字符（如 `[...]`）。当前实现可满足本次新增的 `"*.cj"` 和 `"utils/*.cj"` 模式，但不够健壮。 |
| **关联坏味道** | — |

**建议修改：** 如果仅需要支持简单的 `*.cj` 和 `subdir/*.cj` 模式，当前实现可接受，但建议添加注释说明支持的模式范围。

---

## 五、问题汇总统计

| 严重级别 | 数量 | 关联坏味道案例 |
|----------|------|---------------|
| **严重（Bug）** | 2 | 案例13 |
| **重要** | 5 | 案例1、案例2、案例8、案例11 |
| **一般** | 8 | 案例10、案例11 |
| **合计** | **15** | |

---

## 六、审查结论

本次提交新增了 CHIR 的 Package、CustomTypeDef 等核心类型系统代码，整体架构设计合理（密封层次结构、类型缓存池模式、泛型约束体系）。但存在以下需要关注的问题：

1. **必须修复**：`ClassLikeDef.printTitle()` 中的 StringBuilder 自引用 Bug（问题 1.1）和 `AttrBegin`/`Static` 位索引冲突（问题 1.2）为确定性的逻辑错误。
2. **建议尽快修复**：公开 API 方法名拼写错误 `getSuperTypesRecusively`（问题 2.1）发布后将无法无损修改；文档链接错误（问题 2.2）影响用户体验。
3. **建议逐步改进**：`getOrThrow()` 上下文信息、异常类型细化、线程安全标注等，可在后续迭代中逐步完善。

---

## 附录：中英文文档与实现一致性专项审查

> 以下为针对中英文文档（classes/enums/structs/overview/summary）的补充审查。

### D1. 文档签名与代码不一致

#### D1.1 `Type.operator==` 文档错误标注 `open` 关键字（中英双版）

| 项目 | 内容 |
|------|------|
| **文件** | `doc/libs_stdx/chir/chir_package_api/chir_package_classes.md` 第 6587 行；`doc/libs_stdx_en/chir/chir_package_api/chir_package_classes.md` 第 6587 行 |
| **问题描述** | 文档签名为 `public open operator func==(other: Type): Bool`，但源码 `type.cj` 第 164 行为 `public operator func ==(other: Type): Bool`，无 `open` 关键字。同文件中 `toString()` 确实标记了 `open`，对比可知 `==` 不应有 `open`。 |
| **严重级别** | 高 — 会误导用户认为可在子类中 override 该操作符 |

**建议修改：** 中英文文档均移除 `open`：

```cangjie
public operator func==(other: Type): Bool
```

---

#### D1.2 `CustomTypeDef.operator==` 功能描述与实现不符（中英双版+源码注释）

| 项目 | 内容 |
|------|------|
| **文件** | CN 类文档第 2276 行；EN 类文档第 2276 行；源码 `custom_type_def.cj` 第 590 行 |
| **问题描述** | 文档（CN）说"按种类、标识、源码名与包名比较"；文档（EN）说 "Compares by kind, identifier, source name, and package name"；源码 KDoc 也说 "same kind, identifier, source code identifier, and package name"。但实际实现 `isSameDef()` 只比较 `this.identifier == other.identifier`（第 692–693 行），仅按 identifier 一个字段比较。 |
| **严重级别** | 高 — 文档、源码注释、实际行为三者不一致 |

**建议修改：**

- **方案 A**（修文档+注释）：将描述改为 "按全局唯一标识符（identifier）比较" / "Compares by globally unique identifier."
- **方案 B**（修实现）：若语义要求按四字段比较，则修改 `isSameDef` 实现。

---

#### D1.3 `CustomTypeDef` 签名暴露了 internal 类型 `Base`（中英双版）

| 项目 | 内容 |
|------|------|
| **文件** | CN/EN 类文档第 1422 行 |
| **问题描述** | 文档签名写为 `sealed abstract class CustomTypeDef <: Base & Equatable<CustomTypeDef> & Hashable`，但 `Base` 是 `internal abstract class`（`base.cj` 第 11 行），不属于公开 API。用户无法引用、继承或了解 `Base`。 |
| **严重级别** | 中 |

**建议修改：** 签名中移除 `Base &`：

```cangjie
sealed abstract class CustomTypeDef <: Equatable<CustomTypeDef> & Hashable
```

---

### D2. 文档描述与实际行为不一致

#### D2.1 `DebugLocation.toString()` 描述称包含 `start`/`end`，实际只输出 `start`

| 项目 | 内容 |
|------|------|
| **文件** | CN 类文档第 5561 行；EN 类文档第 2561 行 |
| **问题描述** | CN 文档："否则输出文件名、`start`/`end` 的紧凑形式及可选 scope 链"。EN 文档："Returns empty string when invalid; otherwise prints file name, compact `start`/`end`, and optional scope chain"。但源码 `debug_location.cj` 第 127–143 行的 `toString()` 实际**仅输出 `filePath.fileName` + `start.toString()`**，不包含 `end` 位置。 |
| **严重级别** | 中 |

**建议修改：**

- CN：改为 "否则输出文件名与 `start` 位置的紧凑形式及可选 scope 链"
- EN：改为 "Returns empty string when invalid; otherwise prints file name, compact `start` position, and optional scope chain."

---

#### D2.2 `RawArrayType.toString()` 描述称 `[[[T]]]` 风格，实际为 `RawArray<>` 嵌套风格

| 项目 | 内容 |
|------|------|
| **文件** | CN 类文档第 5371 行；EN 类文档第 5371 行 |
| **问题描述** | CN 文档："如多维 `[[[T]]]` 风格"。EN 文档："e.g. multi-dimensional `[[[T]]]` style"。但源码 `type.cj` 第 1465–1475 行生成的格式是 `RawArray<RawArray<Int32>>`，文档自身的运行结果示例也正确显示了此格式。描述文字与示例输出自相矛盾。 |
| **严重级别** | 中 |

**建议修改：**

- CN：改为 "如多维 `RawArray<RawArray<T>>` 嵌套风格"
- EN：改为 "e.g. nested `RawArray<RawArray<T>>` for multi-dimensional arrays"

---

### D3. 中英文档差异

#### D3.1 英文目录（summary）缺少整个 `stdx.syntax` 包条目

| 项目 | 内容 |
|------|------|
| **文件** | `doc/summary_cjnative_EN.md` |
| **问题描述** | 中文目录 `doc/summary_cjnative.md` 第 166–174 行包含完整的 `stdx.syntax` 包及其子页面链接（函数、类、枚举、结构体、示例教程共 9 行），但英文目录中完全缺失。 |
| **严重级别** | 高 — 整个包的入口缺失 |

**建议修改：** 在英文目录中补充 `stdx.syntax` 条目：

```markdown
- [stdx.syntax](libs_stdx_en/syntax/syntax_package_overview.md)
    - [Functions](libs_stdx_en/syntax/syntax_package_api/syntax_package_funcs.md)
    - [Classes](libs_stdx_en/syntax/syntax_package_api/syntax_package_classes.md)
    - [Enums](libs_stdx_en/syntax/syntax_package_api/syntax_package_enums.md)
    - [Structs](libs_stdx_en/syntax/syntax_package_api/syntax_package_structs.md)
```

---

#### D3.2 英文 struct 文档多出 "Note" 段落，中文版缺失

| 项目 | 内容 |
|------|------|
| **文件** | `doc/libs_stdx_en/chir/chir_package_api/chir_package_structs.md` 第 15 行 |
| **问题描述** | 英文版在 `struct Position` 下有一段 "**Note:** There is no public constructor..."，中文版无此段落。两版本应保持一致。 |
| **严重级别** | 低 |

**建议修改：** 在中文版添加相同说明，或从英文版移除。

---

#### D3.3 英文目录中的 "aspecjCJ" 拼写错误

| 项目 | 内容 |
|------|------|
| **文件** | `doc/summary_cjnative_EN.md` 第 10 行 |
| **问题描述** | `[aspecjCJ Usage]` 应为 `[aspectCJ Usage]`。中文对应条目为 `[AOP 开发示例]`，无此问题。 |
| **严重级别** | 低 |
| **备注** | 此为 pre-existing 问题，非本次提交引入，但出现在本次提交的 diff 上下文中 |

---

### D4. 文档缺失公开 API

#### D4.1 `Type` 类缺少 29 个 public 方法的文档（中英双版）

| 项目 | 内容 |
|------|------|
| **文件** | CN/EN 类文档的 `class Type` 章节 |
| **问题描述** | `type.cj` 中有大量 public 方法未出现在任何一版文档中。包含 15 个类型判断方法（如 `isBuiltinType`、`isCustomType`、`isClassLikeType`、`isEnumType`、`isStructType`、`isTupleType`、`isCPointerType`、`isCStringType`、`isRawArrayType`、`isVArrayType`、`isGenericType`、`isBoxType`、`isThisType`、`isFuncType`、`isCFuncType`），2 个值/引用分类方法（`isValueType`、`isReferenceType`），4 个闭包相关方法，2 个标准库类型检查方法，6 个子类型/泛型关系方法。 |
| **严重级别** | 中 — 其中 `is*Type()` 系列是插件开发者最常用的 API |

**建议修改：** 至少补充 15 个 `is*Type()` 和 2 个 `isValueType()`/`isReferenceType()` 的文档。其余进阶方法可酌情标注为"高级用法"。

---

### D5. 文档格式一致性

#### D5.1 `operator func==` 签名中 `func==` vs `func ==` 空格不一致

| 项目 | 内容 |
|------|------|
| **文件** | CN/EN 类文档中几乎所有类的 `operator func==` 签名 |
| **问题描述** | 源码中大部分 operator 写为 `func ==(other`（`func` 与 `==` 之间有空格），但文档中绝大部分写为 `func==(other`（无空格）。仅 `BoxType` 文档使用了 `func ==` 格式。 |
| **严重级别** | 低 — 格式一致性问题 |

---

### D6. 文档专项汇总统计

| 严重级别 | 数量 | 主要问题 |
|----------|------|----------|
| **高** | 3 | Type.== 签名错误(D1.1)、CustomTypeDef.== 描述不符(D1.2)、EN summary 缺 syntax 包(D3.1) |
| **中** | 4 | 暴露 internal Base(D1.3)、DebugLocation.toString 描述错(D2.1)、RawArrayType.toString 描述错(D2.2)、29 个 API 未文档化(D4.1) |
| **低** | 3 | CN/EN struct Note 不一致(D3.2)、aspecjCJ 拼写(D3.3)、空格格式(D5.1) |
| **合计** | **10** | |
