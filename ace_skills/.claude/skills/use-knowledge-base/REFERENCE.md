# Use Knowledge Base Reference

## Script Arguments

脚本：`scripts/use-knowledge-base.py`。可选 `--base-dir <path>` 覆盖知识库根目录。

| 子命令 | 参数 | 说明 |
|--------|------|------|
| `overview` | — | 显示知识库概览（版本、分类、文档数） |
| `modules` | — | 列出所有模块（含依赖与源码目录） |
| `module` | `<id>`（如 lex, parse, sema） | 显示该模块详情与组件 |
| `search` | `<query>`（中英文） | 在 search-index 中检索关键词 |
| `xref` | `<module_id>` | 显示该模块/概念的交叉引用 |
| `source` | `<file_path>` | 根据源码路径查所属模块/组件 |
| `concepts` | — | 列出所有概念 |
| `workflows` | — | 列出所有工作流 |
| `find-function` | `<pattern>` | 在编译器源码中搜索函数（需 `--compiler-path`） |
| `find-class` | `<pattern>` | 在编译器源码中搜索 class/struct 定义（需 `--compiler-path`） |
| `find-file` | `<pattern>` | 按文件名/路径列出匹配的源文件（需 `--compiler-path`） |

可选全局参数：`--compiler-path <path>` — 指向 cangjie_compiler 仓库根目录，供 find-function / find-class / find-file 使用。  

更多子命令与编译器源码对照见 **PROMPT.md**。

## 6-Layer Index System

| Layer | Entry Point | Purpose |
|-------|------------|---------|
| 1. Root Index | `knowledge-base/index.md` | Top-level navigation |
| 2. Domain Indexes | `knowledge-base/<domain>/index.md` | Domain-specific navigation |
| 3. Topic Indexes | Module/concept-specific indexes | Topic-level navigation |
| 4. Content Documents | Individual `.md` files | Detailed information |
| 5. Cross-References | `cross-references.json` | Relationship mapping |
| 6. Search Index | `search-index.json` | Keyword-based lookup |

## Knowledge Domains

| Domain | Description |
|--------|-------------|
| `modules` | Compiler module documentation |
| `concepts` | Compiler concepts and techniques |
| `architecture` | System design and structure |
| `workflows` | Processes and procedures |
| `code-navigation` | Code location and structure aids |

## Query Classification

| Query Type | Entry Point | Example |
|-----------|-------------|---------|
| Module | `modules/index.md` | "How does the lexer work?" |
| Concept | `concepts/index.md` | "What is type checking?" |
| Architecture | `architecture/index.md` | "What's the compiler pipeline?" |
| Workflow | `workflows/index.md` | "How to add a new feature?" |
| Code Navigation | `code-navigation/index.md` | "Where is the parser code?" |
| Cross-Cutting | `index.md` | "How does parsing interact with sema?" |

## Retrieval Strategy

1. Classify the query type
2. Navigate to the appropriate entry point
3. Follow the index chain to content documents
4. Extract needed information
5. Use cross-references for additional context
6. Verify with search index if incomplete
