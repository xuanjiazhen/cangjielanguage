# Using the Cangjie Compiler Knowledge Base

仓颉编译器代码知识库检索技能。**每当用户提到以下任何场景时，必须调用此 skill：**
- 「某个类在哪里」「哪个文件有 xxx」「TypeChecker 在哪」
- 「某个函数在哪」「CHIR 优化 pass 有哪些」「去虚化在哪里」
- 「解糖在哪里」「模块架构」「某个目录是干什么的」
- 「编译流程是什么」「AST 模块在哪里」「搜索代码」
- 「查找类/函数定义」「仓颉编译器代码结构」「类图」
- 在任何需要在编译器源码中定位特定类、函数、文件、目录的场景

**注意：此 skill 用于理解和导航仓颉编译器源码，不是在代码库中做开发修改。**

## 知识库规模

18 个模块、714 个源文件、1036 个类、2749 个自由函数。

## 检索策略

| 查询类型 | 入口 |
|---------|------|
| 模块架构/职责 | `modules/{module}.md` |
| 编译器概念 | `concepts/{concept}.md` |
| 系统架构 | `architecture/index.md` |
| 操作流程 | `workflows/index.md` |
| 某个类的详细信息 | Layer 8 `classes/{Name}.json` + Layer 10 `description-map.json` |
| 某个函数做什么 | Layer 8 `functions.json` + Layer 10 |
| 某子目录下有什么 | Layer 7 `index.json`（按 path 过滤）+ Layer 10 directories |
| 关键词搜索 | `search-index.json` |
| 调用关系/依赖 | Layer 9 `graph.json` |

## 常用脚本

```bash
python3 scripts/use-knowledge-base.py overview     # 知识库总览
python3 scripts/use-knowledge-base.py modules       # 列出所有模块
python3 scripts/use-knowledge-base.py module sema  # 模块详情
python3 scripts/use-knowledge-base.py search "去虚化"   # 中文搜索
python3 scripts/use-knowledge-base.py search "parser"   # 英文搜索
python3 scripts/use-knowledge-base.py xref sema     # 交叉引用
python3 scripts/use-knowledge-base.py concepts     # 所有概念
```

## 十层索引体系

- **Layer 1-6**：文档级导航（根索引→领域索引→主题索引→内容文档→交叉引用→搜索索引）
- **Layer 7**：文件级索引（`modules/files/{module_id}/index.json`）
- **Layer 8**：类/函数级索引（`classes/{ClassName}.json`、`functions.json`）
- **Layer 9**：知识图谱（`knowledge-graph/graph.json`）
- **Layer 10**：功能描述映射（`scripts/description-map.json`，为空 description 提供中文解释）
