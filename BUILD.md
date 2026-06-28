# Cangjie SDK 统一构建指导书

## 概述

本项目将仓颉 SDK 的所有核心组件合并到一个单一的 Git 仓库中，支持**一次克隆、一条命令**完成完整的 SDK 构建。

### 仓库结构

```
cangjielanguage/
├── compiler/                 # 仓颉编译器 (cjc) + 调试器 (cjdb)
├── runtime/                  # 仓颉运行时库 (libcangjie-runtime)
├── stdlib/                   # 仓颉标准库 (core, std 等模块)
├── stdx/                     # 仓颉扩展库 (crypto, net, json, zlib 等)
├── tools/
│   ├── cjpm/                # 仓颉包管理器
│   ├── cjfmt/               # 仓颉代码格式化工具
│   ├── hyperlangExtension/  # 仓颉超语言扩展 (hle)
│   └── cangjie-language-server/  # LSP 语言服务器
├── docs/                     # 仓颉语言文档
├── build/                    # 构建指导文档
├── test/                     # 仓颉测试用例集
├── js_interop/               # JavaScript 互操作
├── ace_skills/               # ACE 技能包
├── build_all.sh              # 统一构建入口脚本
└── BUILD.md                  # 本文档
```

## 快速开始

### 环境要求

- **操作系统**: Ubuntu 22.04+ (推荐) / Linux x86_64 或 aarch64
- **编译器**: Clang 14+ 或 GCC 11+
- **构建工具**: CMake 3.20+, Ninja 1.10+, Python 3.8+
- **依赖库**: OpenSSL 3.x (用于 stdx 加密模块)

### 克隆仓库

```bash
git clone git@github.com:xuanjiazhen/cangjielanguage.git
cd cangjielanguage
```

### 一键构建

```bash
# 完整 SDK 构建 (release 模式)
./build_all.sh

# Debug 模式构建
./build_all.sh --build-type debug

# 清理后重新构建
./build_all.sh --clean

# 跳过工具链构建 (仅编译器和运行时)
./build_all.sh --no-tools

# 指定 OpenSSL 路径
./build_all.sh --openssl-path /usr/local/openssl
```

### 验证构建结果

```bash
# 设置环境
source software/cangjie/envsetup.sh

# 验证编译器
cjc -v

# Hello, Cangjie 程序
echo 'main() { println("Hello, Cangjie") }' > hello.cj
cjc hello.cj -o hello && ./hello
```

## 构建流程详解

```
编译器(cjc/cjdb) → 运行时(runtime) → 标准库(stdlib) → 扩展库(stdx) → 工具集 → 打包验证
```

### 1. 编译器构建 (`compiler/`)

```bash
cd compiler
python3 build.py clean
python3 build.py build -t release --build-cjdb --no-tests
python3 build.py install
source output/envsetup.sh
```

- 产物: `output/bin/cjc`, `output/bin/cjdb`, `output/include/`, `output/lib/`
- LLVM 缓存: 首次构建较慢，后续构建自动复用 `.llvm_cache/`
- 环境变量 `CANGJIE_LLVM_CACHE_PACKAGE` 可跨工作区共享 LLVM 缓存

### 2. 运行时构建 (`runtime/`)

```bash
cd ../runtime
python3 build.py build -t release -v 1.1.0
python3 build.py install
```

- 产物: `output/common/linux_release_<arch>/lib/`, `output/common/linux_release_<arch>/runtime/`

### 3. 标准库构建 (`stdlib/`)

```bash
cd ../stdlib
python3 build.py build -t release --target-lib=../runtime/output
python3 build.py install
```

- 产物: `output/modules/`, `output/runtime/`

### 4. 扩展库构建 (`stdx/`)

```bash
cd ../stdx
python3 build.py build -t release --include=../compiler/include
python3 build.py install
```

- 产物: `target/<platform>/static/stdx/`, `target/<platform>/dynamic/stdx/`
- 需要 OpenSSL: 默认使用系统 libssl，可通过 `--target-lib=<openssl_path>` 指定

### 5. 工具构建 (`tools/`)

```bash
# cjpm - 包管理器
cd tools/cjpm/build
python3 build.py build -t release --set-rpath \$ORIGIN/../../runtime/lib/<platform>
python3 build.py install

# cjfmt - 代码格式化
cd ../../cjfmt/build
python3 build.py build -t release
python3 build.py install

# hle - 超语言扩展
cd ../../hyperlangExtension/build
python3 build.py build -t release
python3 build.py install

# LSP Server - 语言服务器
cd ../../cangjie-language-server/build
python3 build.py build -t release
python3 build.py install
```

## 跨平台构建

当前版本优先支持 Linux 原生构建。各子模块的 `build.py` 支持以下目标平台:

| 平台 | 编译器 | 运行时 | 标准库 |
|------|--------|--------|--------|
| Linux x86_64 (native) | ✅ | ✅ | ✅ |
| Linux aarch64 | ✅ | ✅ | ✅ |
| Windows x86_64 (交叉) | ✅ | ✅ | ✅ |
| macOS x86_64 / aarch64 | ✅ | ✅ | ✅ |
| OpenHarmony aarch64 | ✅ | ✅ | ✅ |
| Android aarch64 | ✅ | ✅ | ✅ |
| iOS aarch64 | ✅ | ✅ | ✅ |

跨平台构建参数示例:

```bash
# 交叉编译到 Windows
cd compiler
python3 build.py build -t release --target windows-x86_64

# 交叉编译到 OpenHarmony
cd compiler
python3 build.py build -t release --target ohos-aarch64
```

## LLVM 缓存加速

编译器构建包含 LLVM 后端编译，首次耗时较长。通过 LLVM 缓存可大幅加速后续构建:

```bash
# 设置缓存路径
export CANGJIE_LLVM_CACHE_PACKAGE=/data/cangjie-cache

# 构建后执行 clean 会自动导出缓存
cd compiler
python3 build.py clean    # 保留并导出 LLVM 缓存

# 全量清理后，下次构建自动从缓存恢复
python3 build.py clean --all
python3 build.py build -t release --no-tests  # LLVM 自动恢复
```

## 故障排除

### 常见问题

1. **编译器构建失败 - 找不到 LLVM**
   - 检查网络连接，`build.py` 会自动克隆 LLVM 源码
   - 设置 `CANGJIE_LLVM_CACHE_PACKAGE` 使用预缓存

2. **STDX 构建失败 - OpenSSL 未找到**
   - 安装 OpenSSL: `sudo apt install libssl-dev`
   - 或指定路径: `--target-lib=/path/to/openssl`

3. **cjpm 构建失败 - 编译器未找到**
   - 确保已执行 `source compiler/output/envsetup.sh`
   - 检查 PATH 中是否包含 `compiler/output/bin`

4. **运行时构建失败 - 版本号缺失**
   - 确保传入版本号: `-v 1.1.0`

### 构建日志

各模块的构建日志位于各自的 `build/logs/` 目录下:
- `compiler/build/logs/cangjie.log`
- `stdlib/build/logs/cangjie.log`
- `stdx/build_temp/logs/cangjie.log`

## 输出产物

构建完成后，产物位于 `software/` 目录:

```
software/
├── cangjie/                                     # SDK 根目录
│   ├── bin/                                     # cjc, cjdb
│   ├── include/                                 # 头文件
│   ├── lib/                                     # 库文件
│   ├── modules/                                 # 标准库模块
│   ├── runtime/                                 # 运行时
│   ├── tools/bin/                               # cjpm, cjfmt, hle, LSPServer
│   └── envsetup.sh                              # 环境配置脚本
├── cangjie-sdk-linux-<arch>-<version>.tar.gz    # SDK 打包
└── cangjie-stdx-linux-<arch>-<version>.zip      # STDX 打包
```

## 开发工作流

日常开发只需重新构建修改的模块:

```bash
# 只重编编译器 (复用 LLVM 缓存)
cd compiler
python3 build.py clean   # 保留 LLVM 缓存
python3 build.py build -t release --no-tests
python3 build.py install

# 只重编标准库 (指向已有的运行时)
cd ../stdlib
python3 build.py clean
python3 build.py build -t release --target-lib=../runtime/output
python3 build.py install
```

## 许可证

本项目基于 Apache-2.0 许可证，包含运行时库例外条款。
详见 [LICENSE](./LICENSE) 和 https://cangjie-lang.cn/pages/LICENSE。
