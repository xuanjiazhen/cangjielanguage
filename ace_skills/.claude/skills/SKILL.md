# Cangjie Compiler Skills Index

Available skills for working with the Cangjie compiler project and Anthropics official skills.

## Cangjie Skills

| Skill | Description |
|-------|-------------|
| [build-cangjie](./build-cangjie/SKILL.md) | 构建 Cangjie 编译器及其依赖（runtime, stdlib, stdx），以及工具（cjpm, cjfmt, cjlint, cjcov 等） |
| [run-cangjie-tests](./run-cangjie-tests/SKILL.md) | 运行 cangjie_test 仓库中的测试用例（HLT, LLT, cjcov, LSP） |
| [profile-cangjie](./profile-cangjie/SKILL.md) | 对 Cangjie 编译器进行性能分析和 profiling |
| [use-knowledge-base](./use-knowledge-base/SKILL.md) | 使用 6 层索引系统浏览 Cangjie 编译器知识库 |
| [cangjie_basic_concepts](./cangjie_basic_concepts/SKILL.md) | 仓颉编程语言基本概念和规则，包括关键字、标识符、程序结构、变量定义、作用域、表达式、函数等 |
| [cangjie_basic_data_type](./cangjie_basic_data_type/SKILL.md) | 仓颉语言基本数据类型：整数、浮点、布尔、字符(Rune)、字符串(String)、Unit、Nothing、元组、数组、区间等 |
| [cangjie_cffi](./cangjie_cffi/SKILL.md) | 仓颉程序与C程序互操作：foreign声明、CFunc、inout参数、unsafe块、类型映射、C回调仓颉、内存管理 |
| [cangjie_class](./cangjie_class/SKILL.md) | 仓颉语言类：类定义、抽象类、构造函数、终结器、继承、重写、重定义、成员变量、属性、访问修饰符 |
| [cangjie_collections](./cangjie_collections/SKILL.md) | 仓颉集合数据类型：Array/ArrayList/HashMap/HashSet 的使用文档 |
| [cangjie_concurrency](./cangjie_concurrency/SKILL.md) | 仓颉语言并发编程：M:N线程模型、spawn、原子操作、互斥锁、条件变量、synchronized、Future、ThreadLocal |
| [cangjie_const](./cangjie_const/SKILL.md) | 仓颉语言 const 变量与 const 函数：编译时求值、const init 构造函数 |
| [cangjie_enum](./cangjie_enum/SKILL.md) | 仓颉语言枚举类型：enum定义规则、构造器、枚举成员函数和属性、递归枚举 |
| [cangjie_error_handle](./cangjie_error_handle/SKILL.md) | 仓颉语言错误处理：异常层次、自定义异常、throw、try/catch/finally、Option类型错误处理 |
| [cangjie_extend](./cangjie_extend/SKILL.md) | 仓颉语言扩展：直接扩展、接口扩展、泛型扩展、孤儿规则、导出与导入规则 |
| [cangjie_for](./cangjie_for/SKILL.md) | 仓颉语言 for-in 迭代：Iterable/Iterator 接口、Range 区间类型、迭代控制、自定义迭代器 |
| [cangjie_full_docs](./cangjie_full_docs/SKILL.md) | 仓颉语言完整文档：语言规范、标准库、扩展标准库、工具链的原始文档 |
| [cangjie_function](./cangjie_function/SKILL.md) | 仓颉语言函数：函数定义、命名参数、默认值、函数类型、Lambda表达式、闭包、运算符重载、管道运算符 |
| [cangjie_generic](./cangjie_generic/SKILL.md) | 仓颉语言泛型：泛型函数、泛型类、泛型接口、泛型约束、型变（协变/逆变/不型变） |
| [cangjie_interface](./cangjie_interface/SKILL.md) | 仓颉语言接口：接口定义、接口实现、接口继承、默认实现、sealed接口、Any类型、菱形继承 |
| [cangjie_macro](./cangjie_macro/SKILL.md) | 仓颉语言宏与元编程：Token/Tokens类型、quote表达式、非属性宏、属性宏、std.ast包 |
| [cangjie_network](./cangjie_network/SKILL.md) | 仓颉网络编程：socket/tcp/udp/tls/http/https/websocket |
| [cangjie_option](./cangjie_option/SKILL.md) | 仓颉语言 Option 类型：?T 简写、coalescing 操作符(??)、问号操作符(?.)、if-let/while-let 解构 |
| [cangjie_package](./cangjie_package/SKILL.md) | 仓颉语言包管理：package声明、main入口、import、public import、访问修饰符 |
| [cangjie_pattern_match](./cangjie_pattern_match/SKILL.md) | 仓颉语言模式匹配：match 表达式、模式类型（常量/通配符/绑定/元组/类型/枚举）、模式守卫 |
| [cangjie_project_management](./cangjie_project_management/SKILL.md) | 仓颉项目管理工具 cjpm：项目配置(cjpm.toml)、构建、测试、交叉编译、构建脚本 |
| [cangjie_reflect_and_annotation](./cangjie_reflect_and_annotation/SKILL.md) | 仓颉语言反射与注解：整数溢出注解、自定义注解(@Annotation)、反射(TypeInfo) |
| [cangjie_regulations](./cangjie_regulations/SKILL.md) | 仓颉项目规范准则：项目结构、命名、格式化、错误处理、测试、并发、安全规范 |
| [cangjie_std](./cangjie_std/SKILL.md) | 仓颉语言标准库：类型转换、格式化字串、文件系统、IO流、命令行参数、单元测试框架 |
| [cangjie_stdx](./cangjie_stdx/SKILL.md) | 仓颉语言扩展标准库 stdx：配置构建、json编解码 |
| [cangjie_string](./cangjie_string/SKILL.md) | 仓颉标准库 String 类型：构造、搜索、替换、分割、拼接、裁剪、大小写转换、迭代 |
| [cangjie_struct](./cangjie_struct/SKILL.md) | 仓颉语言结构体：struct定义、构造函数、值语义、mut函数 |
| [cangjie_toolchains](./cangjie_toolchains/SKILL.md) | 仓颉语言工具链：cjc编译器、cjdb调试器、cjcov覆盖率、cjfmt格式化、cjlint静态检查、cjprof性能分析 |
| [cangjie_type_system](./cangjie_type_system/SKILL.md) | 仓颉语言类型系统：子类型关系、型变规则、类型转换（is/as）、Nothing/Any/Object |
| [power-gitcode](./power-gitcode/SKILL.md) | GitCode 平台全能操作：PR/Issue 管理、评论、标签、合并、模板读取、仓库 Fork/Release |
| [aceflow-chat-card](./aceflow-chat-card/SKILL.md) | 通用富文本卡片渲染：12 种 Block 类型，AI 通过 JSON 动态生成可视化卡片 |
| [aceflow-workflow-creator](./aceflow-workflow-creator/SKILL.md) | 引导用户创建 AceFlow 工作流配置，提供格式规范和校验脚本 |

## Anthropics Official Skills

| Skill | Description |
|-------|-------------|
| [algorithmic-art](./algorithmic-art/SKILL.md) | Creating algorithmic art using p5.js with seeded randomness |
| [brand-guidelines](./brand-guidelines/SKILL.md) | Applies Anthropic's official brand colors and typography |
| [canvas-design](./canvas-design/SKILL.md) | Create visual art in .png and .pdf using design philosophy |
| [claude-api](./claude-api/SKILL.md) | Build apps with the Claude API or Anthropic SDK |
| [doc-coauthoring](./doc-coauthoring/SKILL.md) | Structured workflow for co-authoring documentation |
| [docx](./docx/SKILL.md) | Create, read, edit, or manipulate Word documents (.docx) |
| [frontend-design](./frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces |
| [internal-comms](./internal-comms/SKILL.md) | Write internal communications using company formats |
| [mcp-builder](./mcp-builder/SKILL.md) | Guide for creating high-quality MCP servers |
| [pdf](./pdf/SKILL.md) | Read, create, edit, merge, split, and process PDF files |
| [pptx](./pptx/SKILL.md) | Create, read, edit PowerPoint presentations (.pptx) |
| [skill-creator](./skill-creator/SKILL.md) | Create, modify, and improve skills with eval support |
| [slack-gif-creator](./slack-gif-creator/SKILL.md) | Create animated GIFs optimized for Slack |
| [theme-factory](./theme-factory/SKILL.md) | Toolkit for styling artifacts with professional themes |
| [web-artifacts-builder](./web-artifacts-builder/SKILL.md) | Build multi-component HTML artifacts with React and shadcn/ui |
| [webapp-testing](./webapp-testing/SKILL.md) | Test web applications using Playwright |
| [xlsx](./xlsx/SKILL.md) | Create, read, edit spreadsheet files (.xlsx, .csv, .tsv) |

## Structure

Each skill follows a standard layout:

```
.claude/skills/
├── SKILL.md                          # This index file
├── build-cangjie/
│   ├── SKILL.md                      # Build instructions (multi-platform)
│   ├── REFERENCE.md                  # Platform configs, arguments, env vars
│   ├── LICENSE
│   └── scripts/
│       └── build-cangjie.py          # Automated build script
├── run-cangjie-tests/
│   ├── SKILL.md                      # Test running instructions
│   ├── REFERENCE.md                  # Test framework params, directives
│   ├── LICENSE
│   └── scripts/
│       └── run-cangjie-tests.py      # Test runner helper script
├── profile-cangjie/
│   ├── SKILL.md                      # Performance profiling guide
│   ├── REFERENCE.md                  # Profiling tools and params
│   ├── LICENSE
│   └── scripts/
│       └── profile-cangjie.py        # Profiling helper script
├── use-knowledge-base/
│   ├── SKILL.md                      # Knowledge base usage guide
│   ├── REFERENCE.md                  # Index system, domains, query types
│   ├── LICENSE
│   └── scripts/
│       └── use-knowledge-base.py     # Knowledge base navigation script
├── power-gitcode/
│   ├── SKILL.md                      # GitCode 操作指南与使用示例
│   ├── PROMPT.md                     # 系统提示词注入片段
│   ├── REFERENCE.md                  # API 接口文档与模板路径说明
│   └── scripts/
│       └── power-gitcode.py          # GitCode CLI 工具（PR/Issue/模板/仓库）
└── aceflow-chat-card/
    ├── SKILL.md                      # 通用卡片技能说明与 JSON Schema
    ├── PROMPT.md                     # 系统提示词注入片段
    ├── REFERENCE.md                  # Block 类型速查、颜色预设、图标参考
    └── scripts/
        └── validate-card.mjs         # Card JSON 校验与示例生成脚本
└── aceflow-workflow-creator/
    ├── SKILL.md                      # 工作流创建技能说明
    ├── PROMPT.md                     # 系统提示词注入片段（格式规范 + 创建流程）
    └── scripts/
        └── validate-workflow.mjs     # 工作流配置校验脚本
```

## Supported Platforms

All skills support:
- `linux_x86_64`
- `linux_aarch64`
- `mac_x86_64`
- `mac_aarch64`
