# 仓颉语言 (Cangjie Language)

仓颉编程语言 SDK 统一代码仓库 —— 编译器、运行时、标准库、扩展库和开发工具的完整源码。

## 仓库结构

| 目录 | 说明 |
|------|------|
| `compiler/` | 仓颉编译器 (cjc) + 调试器 (cjdb) |
| `runtime/` | 仓颉运行时库 |
| `stdlib/` | 仓颉标准库 |
| `stdx/` | 仓颉扩展库 (crypto, net, json, zlib 等) |
| `tools/` | 开发工具 (cjpm, cjfmt, hle, LSP Server) |
| `docs/` | 仓颉语言文档 |
| `test/` | 测试用例集 |
| `js_interop/` | JavaScript 互操作 |
| `ace_skills/` | ACE 技能包 |

## 快速开始

```bash
# 一键构建完整 SDK
./build_all.sh

# 验证构建
source software/cangjie/envsetup.sh
cjc -v

# Hello, Cangjie
echo 'main() { println("Hello, Cangjie") }' > hello.cj
cjc hello.cj -o hello && ./hello
```

详细构建指导请参阅 [BUILD.md](./BUILD.md)。

## 许可证

Apache-2.0 with Runtime Library Exception. 详见 [LICENSE](./LICENSE)。
