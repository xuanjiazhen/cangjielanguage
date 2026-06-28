# Changelog

知识库版本变更记录。

## [1.0.1] - 2026-03-19

### 文档补全与优化

- **根索引与架构**：index.md 增加快速导航表、关键目录说明、与 CHIR 优化/增量编译的链接；architecture 全系列更新日期，overview/pipeline/backend/data-flow 增加对 concepts/chir-optimization.md、incremental-compilation.md 的引用。
- **模块文档**：Lex/Parse/AST/Sema/CodeGen/Driver/Macro/Mangle/Modules/Utils/CHIR 统一 Last Updated；补充 Dependencies、Related Concepts、Related Workflows（含 code-navigation/key-files）；Lex 注明 Basic/Token 位置；Sema 注明 Modules/Mangle 与增量编译；CodeGen 注明 IncrementalGen 与概念链接。
- **概念文档**：ast、chir、type-system、name-mangling、serialization、llvm-integration、macro-expansion、module-system、conditional-compilation 更新日期与 Key Files（改为相对路径）；ast 增加 chir、IncrementalCompilation 相关说明；serialization 增加 IncrementalCompilation；chir 增加 Further Reading 指向 chir-optimization、code-navigation。
- **CHIR 优化**：新增 concepts/chir-optimization.md（16 个 pass 说明、依赖分析、关键文件）；concepts/index 与 search-index 已收录。
- **增量编译**：新增 concepts/incremental-compilation.md（CompilationCache、ASTCache、ASTDiff、PollutionAnalyzer、IncrementalScopeAnalysis、IncreResult、流程与关键文件）；concepts/index 与 search-index 已收录。
- **工作流**：adding-feature 中“Files to modify”路径由 compiler/include、compiler/lib 改为 include/cangjie、src（相对编译器根）；building/debugging/testing/index 更新日期；adding-feature 的 Reference 增加架构/模块/代码导航链接。
- **代码导航**：directory-structure、key-files、naming-conventions、index 更新日期；key-files 中 CHIR 与 IncrementalCompilation 小节补充优化/分析/增量组件与概念文档链接。
- **索引与元数据**：concepts/index.md 与 index.json 新增 chir-optimization、incremental-compilation；index.json 的 documentCount（concepts）改为 11、lastUpdated 改为 2026-03-19。

## [1.0.0] - 2026-02-12

### 初始版本

知识库系统的首次发布，包含以下内容：

#### 目录结构
- 创建 5 个分类目录：architecture、modules、concepts、workflows、code-navigation
- 创建根索引文件（index.md、index.json）
- 创建全局索引文件（cross-references.json、search-index.json）

#### 架构文档（5 篇）
- overview.md - 编译器整体架构概览
- pipeline.md - 编译流程管线
- frontend.md - 前端架构
- backend.md - 后端架构（LLVM）
- data-flow.md - 数据流和模块交互

#### 模块文档（11 个模块，每个含 .md、.json、-components.json）
- Lex - 词法分析模块
- Parse - 语法分析模块
- AST - 抽象语法树模块
- Sema - 语义分析模块
- CHIR - 仓颉高层中间表示模块
- CodeGen - 代码生成模块
- Macro - 宏展开模块
- Modules - 包管理模块
- Mangle - 名称修饰模块
- Driver - 编译驱动模块
- Utils - 工具模块

#### 概念文档（9 篇）
- ast - 抽象语法树
- chir - 仓颉高层中间表示
- type-system - 类型系统
- name-mangling - 名称修饰
- module-system - 模块系统
- macro-expansion - 宏展开
- conditional-compilation - 条件编译
- serialization - 序列化格式
- llvm-integration - LLVM 集成

#### 工作流文档（4 篇）
- building - 构建编译器
- adding-feature - 添加新语言特性
- debugging - 调试编译问题
- testing - 测试策略

#### 代码导航文档（3 篇）
- directory-structure - 目录结构映射
- naming-conventions - 命名规范
- key-files - 关键文件清单

#### 工具和技能
- 检索技能文档（.claude/skills/use-knowledge-base.md）
- JSON 验证脚本（tools/validate_json.py）
- 链接检查脚本（tools/check_links.py）
- 文档结构验证脚本（tools/validate_structure.py）
