#!/usr/bin/env python3
"""Generate human-readable knowledge graphs from extracted C++ symbols.

Produces:
- knowledge-graph/overview.md          — Module dependency Mermaid diagram
- knowledge-graph/{module_id}.md       — Per-module class relationship diagrams
- knowledge-graph/compilation-pipeline.md — Compilation pipeline data flow
- knowledge-graph/graph.json           — Structured graph data (nodes + edges)

Usage:
    python3 generate-knowledge-graph.py --extracted-dir ./extracted
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

KB_ROOT = Path(__file__).resolve().parent.parent / "knowledge-base"

# Module display names
MODULE_NAMES = {
    "lex": "Lex (词法分析)",
    "parse": "Parse (语法分析)",
    "ast": "AST (抽象语法树)",
    "sema": "Sema (语义分析)",
    "chir": "CHIR (高级IR)",
    "codegen": "CodeGen (代码生成)",
    "macro": "Macro (宏展开)",
    "modules": "Modules (模块系统)",
    "mangle": "Mangle (名称修饰)",
    "driver": "Driver (编译驱动)",
    "basic": "Basic (基础设施)",
    "utils": "Utils (工具库)",
    "frontend": "Frontend (前端协调)",
    "frontend-tool": "FrontendTool",
    "incremental-compilation": "IncrementalCompilation (增量编译)",
    "conditional-compilation": "ConditionalCompilation (条件编译)",
    "meta-transformation": "MetaTransformation (元变换)",
    "option": "Option (编译选项)",
}

# Compilation pipeline order
PIPELINE_ORDER = ["lex", "parse", "ast", "sema", "chir", "codegen"]

# Known module dependencies (from include analysis)
CORE_DEPS = {
    "lex": ["basic"],
    "parse": ["lex", "ast", "basic", "option"],
    "ast": ["basic"],
    "sema": ["ast", "parse", "basic", "modules", "chir"],
    "chir": ["ast", "basic"],
    "codegen": ["chir", "ast", "basic"],
    "macro": ["ast", "parse", "lex", "basic"],
    "modules": ["ast", "basic"],
    "mangle": ["ast", "basic"],
    "driver": ["frontend", "basic", "option"],
    "frontend": ["parse", "sema", "codegen", "chir", "ast", "basic", "option", "macro"],
    "incremental-compilation": ["ast", "basic"],
}


def load_extracted(extracted_dir: Path) -> dict[str, dict]:
    modules = {}
    for f in sorted(extracted_dir.glob("*.json")):
        with open(f, encoding="utf-8") as fh:
            data = json.load(fh)
        mid = data.get("moduleId", f.stem)
        modules[mid] = data
    return modules


def infer_dependencies(modules: dict[str, dict]) -> dict[str, set[str]]:
    """Infer module dependencies from #include directives."""
    deps: dict[str, set[str]] = defaultdict(set)

    # Build reverse map: include path prefix -> module
    prefix_to_module = {
        "cangjie/AST/": "ast",
        "cangjie/Basic/": "basic",
        "cangjie/CHIR/": "chir",
        "cangjie/CodeGen/": "codegen",
        "cangjie/Driver/": "driver",
        "cangjie/Frontend/": "frontend",
        "cangjie/FrontendTool/": "frontend-tool",
        "cangjie/IncrementalCompilation/": "incremental-compilation",
        "cangjie/Lex/": "lex",
        "cangjie/Macro/": "macro",
        "cangjie/Mangle/": "mangle",
        "cangjie/Modules/": "modules",
        "cangjie/Option/": "option",
        "cangjie/Parse/": "parse",
        "cangjie/Sema/": "sema",
        "cangjie/Utils/": "utils",
        "cangjie/ConditionalCompilation/": "conditional-compilation",
        "cangjie/MetaTransformation/": "meta-transformation",
    }

    for mid, mdata in modules.items():
        for f in mdata.get("files", []):
            for inc in f.get("includes", []):
                for prefix, target_mod in prefix_to_module.items():
                    if inc.startswith(prefix) and target_mod != mid:
                        deps[mid].add(target_mod)
                        break

    return deps


def generate_overview(deps: dict[str, set[str]], modules: dict[str, dict], out_dir: Path):
    """Generate overview.md with module dependency Mermaid diagram."""
    lines = [
        "# 仓颉编译器 — 模块依赖全景图",
        "",
        "```mermaid",
        "graph TD",
    ]

    # Style definitions
    lines.append("    classDef pipeline fill:#4CAF50,stroke:#333,color:#fff")
    lines.append("    classDef support fill:#2196F3,stroke:#333,color:#fff")
    lines.append("    classDef infra fill:#9E9E9E,stroke:#333,color:#fff")
    lines.append("")

    pipeline_set = set(PIPELINE_ORDER)
    infra = {"basic", "utils", "option"}

    # Add nodes with stats
    for mid in sorted(modules.keys()):
        if mid == "unknown":
            continue
        mdata = modules[mid]
        file_count = len(mdata.get("files", []))
        class_count = sum(len(f.get("classes", [])) for f in mdata.get("files", []))
        label = MODULE_NAMES.get(mid, mid)
        lines.append(f'    {mid.replace("-","_")}["{label}<br/>{file_count} files, {class_count} classes"]')

    lines.append("")

    # Add edges
    for mid, targets in sorted(deps.items()):
        if mid == "unknown":
            continue
        src = mid.replace("-", "_")
        for t in sorted(targets):
            if t == "unknown":
                continue
            dst = t.replace("-", "_")
            lines.append(f"    {src} --> {dst}")

    lines.append("")

    # Apply styles
    pipeline_nodes = " ".join(m.replace("-", "_") for m in PIPELINE_ORDER if m in modules)
    support_nodes = " ".join(m.replace("-", "_") for m in modules if m not in pipeline_set and m not in infra and m != "unknown")
    infra_nodes = " ".join(m.replace("-", "_") for m in infra if m in modules)

    if pipeline_nodes:
        lines.append(f"    class {pipeline_nodes} pipeline")
    if support_nodes:
        lines.append(f"    class {support_nodes} support")
    if infra_nodes:
        lines.append(f"    class {infra_nodes} infra")

    lines.append("```")
    lines.append("")
    lines.append("**图例**: 🟢 编译流水线核心模块 | 🔵 支撑模块 | ⚫ 基础设施")
    lines.append("")

    # Stats table
    lines.append("## 模块统计")
    lines.append("")
    lines.append("| 模块 | 文件数 | 类数 | 方法数 | 自由函数 |")
    lines.append("|------|--------|------|--------|----------|")
    total_files = total_classes = total_methods = total_funcs = 0
    for mid in sorted(modules.keys()):
        if mid == "unknown":
            continue
        mdata = modules[mid]
        fc = len(mdata.get("files", []))
        cc = sum(len(f.get("classes", [])) for f in mdata.get("files", []))
        mc = sum(len(m.get("methods", [])) for f in mdata.get("files", []) for m in f.get("classes", []))
        fnc = sum(len(f.get("freeFunctions", [])) for f in mdata.get("files", []))
        total_files += fc
        total_classes += cc
        total_methods += mc
        total_funcs += fnc
        name = MODULE_NAMES.get(mid, mid)
        lines.append(f"| {name} | {fc} | {cc} | {mc} | {fnc} |")
    lines.append(f"| **合计** | **{total_files}** | **{total_classes}** | **{total_methods}** | **{total_funcs}** |")

    with open(out_dir / "overview.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def generate_module_graph(mid: str, mdata: dict, deps: dict[str, set[str]], out_dir: Path):
    """Generate per-module class relationship Mermaid diagram."""
    lines = [
        f"# {MODULE_NAMES.get(mid, mid)} — 类关系图",
        "",
    ]

    # Collect classes with inheritance
    classes = []
    for f in mdata.get("files", []):
        for c in f.get("classes", []):
            if c.get("methods") or c.get("description") or c.get("baseClasses"):
                classes.append(c)

    if not classes:
        lines.append("*此模块无显著类定义*")
        with open(out_dir / f"{mid}.md", "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        return

    # Limit to top classes by method count for readability
    classes.sort(key=lambda c: len(c.get("methods", [])), reverse=True)
    top_classes = classes[:30]  # max 30 for readability
    top_names = {c["name"] for c in top_classes}

    lines.append("```mermaid")
    lines.append("classDiagram")

    for c in top_classes:
        name = c["name"]
        safe = name.replace("<", "_").replace(">", "_").replace("::", "__")
        desc = c.get("description", "")[:50]

        # Add class with key methods
        public_methods = [m for m in c.get("methods", []) if m.get("visibility") == "public"]
        lines.append(f"    class {safe} {{")
        if desc:
            lines.append(f"        <<{c.get('type', 'class')}>>")
        for m in public_methods[:8]:  # limit methods shown
            mname = m["name"]
            lines.append(f"        +{mname}()")
        private_count = len(c.get("methods", [])) - len(public_methods)
        if private_count > 0:
            lines.append(f"        -{private_count} private methods")
        lines.append("    }")

        # Inheritance edges
        for base in c.get("baseClasses", []):
            base_safe = base.replace("<", "_").replace(">", "_").replace("::", "__")
            if base in top_names:
                lines.append(f"    {base_safe} <|-- {safe}")

    lines.append("```")
    lines.append("")

    # File listing
    lines.append("## 源文件")
    lines.append("")
    file_count = len(mdata.get("files", []))
    lines.append(f"共 {file_count} 个文件。主要文件：")
    lines.append("")
    # Show files with most classes/functions
    file_scores = []
    for f in mdata.get("files", []):
        score = len(f.get("classes", [])) * 3 + len(f.get("freeFunctions", []))
        file_scores.append((score, f))
    file_scores.sort(key=lambda x: x[0], reverse=True)
    for _, f in file_scores[:20]:
        cc = len(f.get("classes", []))
        fc = len(f.get("freeFunctions", []))
        desc = f.get("description", "")
        detail = f" — {desc}" if desc else ""
        lines.append(f"- `{f['path']}` ({cc} classes, {fc} functions){detail}")

    with open(out_dir / f"{mid}.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def generate_pipeline(out_dir: Path):
    """Generate compilation pipeline diagram."""
    lines = [
        "# 仓颉编译器 — 编译流水线",
        "",
        "```mermaid",
        "graph LR",
        '    Source["源代码<br/>.cj 文件"] --> Lex["Lex<br/>词法分析"]',
        '    Lex --> |Token流| Parse["Parse<br/>语法分析"]',
        '    Parse --> |AST| Sema["Sema<br/>语义分析"]',
        '    Sema --> |类型标注AST| CHIR["CHIR<br/>高级IR生成"]',
        '    CHIR --> |优化后CHIR| CodeGen["CodeGen<br/>代码生成"]',
        '    CodeGen --> |LLVM IR| LLVM["LLVM<br/>后端"]',
        '    LLVM --> Object["目标文件<br/>.o"]',
        "",
        '    Macro["Macro<br/>宏展开"] -.-> Parse',
        '    Modules["Modules<br/>模块系统"] -.-> Sema',
        '    Mangle["Mangle<br/>名称修饰"] -.-> CodeGen',
        '    Driver["Driver<br/>编译驱动"] ==> Source',
        '    Driver ==> Object',
        "",
        "    classDef core fill:#4CAF50,stroke:#333,color:#fff",
        "    classDef support fill:#2196F3,stroke:#333,color:#fff",
        "    classDef external fill:#FF9800,stroke:#333,color:#fff",
        "    class Lex,Parse,Sema,CHIR,CodeGen core",
        "    class Macro,Modules,Mangle,Driver support",
        "    class Source,Object,LLVM external",
        "```",
        "",
        "## 各阶段关键类",
        "",
        "| 阶段 | 入口类 | 核心方法 | 输入 | 输出 |",
        "|------|--------|----------|------|------|",
        "| Lex | `Lexer` | `GetNextToken()` | 源代码字符流 | Token 流 |",
        "| Parse | `Parser` | `ParseTopLevel()` | Token 流 | AST |",
        "| Sema | `TypeChecker` | `TypeCheckForPackages()` | AST | 类型标注 AST |",
        "| CHIR | `CHIRBuilder` | `Build()` | AST | CHIR IR |",
        "| CodeGen | `CGModule` | `EmitModule()` | CHIR IR | LLVM IR |",
        "| Macro | `MacroExpander` | `Expand()` | AST 片段 | 展开后 AST |",
        "",
        "## 数据流说明",
        "",
        "1. **Lex → Parse**: Lexer 将源代码分解为 Token 流，Parser 消费 Token 构建 AST",
        "2. **Parse → Sema**: Parser 生成未类型化的 AST，Sema 进行类型检查、符号解析、泛型实例化",
        "3. **Sema → CHIR**: 语义分析后的 AST 被转换为 CHIR（Cangjie High-level IR），进行高级优化",
        "4. **CHIR → CodeGen**: 优化后的 CHIR 被翻译为 LLVM IR，最终由 LLVM 后端生成目标代码",
        "5. **Macro**: 宏展开发生在 Parse 阶段，通过独立的 MacroServer 进程处理",
        "6. **Driver**: 编译驱动协调整个流水线，管理编译选项和文件 I/O",
    ]

    with open(out_dir / "compilation-pipeline.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def generate_graph_json(modules: dict, deps: dict[str, set[str]], out_dir: Path):
    """Generate structured graph.json for programmatic queries."""
    nodes = []
    edges = []

    # Module nodes
    for mid, mdata in sorted(modules.items()):
        if mid == "unknown":
            continue
        fc = len(mdata.get("files", []))
        cc = sum(len(f.get("classes", [])) for f in mdata.get("files", []))
        mc = sum(len(m.get("methods", [])) for f in mdata.get("files", []) for m in f.get("classes", []))
        nodes.append({
            "id": mid,
            "type": "module",
            "label": MODULE_NAMES.get(mid, mid),
            "fileCount": fc,
            "classCount": cc,
            "methodCount": mc,
        })

    # Class nodes (top classes per module)
    for mid, mdata in sorted(modules.items()):
        if mid == "unknown":
            continue
        all_classes = []
        for f in mdata.get("files", []):
            for c in f.get("classes", []):
                all_classes.append(c)
        all_classes.sort(key=lambda c: len(c.get("methods", [])), reverse=True)
        for c in all_classes[:20]:
            cid = f"{mid}/{c['name']}"
            nodes.append({
                "id": cid,
                "type": "class",
                "label": c["name"],
                "module": mid,
                "methodCount": len(c.get("methods", [])),
                "description": c.get("description", ""),
            })
            edges.append({"from": mid, "to": cid, "type": "contains"})
            for base in c.get("baseClasses", []):
                edges.append({"from": cid, "to": base, "type": "inherits"})

    # Module dependency edges
    for mid, targets in sorted(deps.items()):
        for t in sorted(targets):
            if t != "unknown":
                edges.append({"from": mid, "to": t, "type": "depends"})

    graph = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "nodeCount": len(nodes),
        "edgeCount": len(edges),
        "nodes": nodes,
        "edges": edges,
    }

    with open(out_dir / "graph.json", "w", encoding="utf-8") as fh:
        json.dump(graph, fh, ensure_ascii=False, indent=2)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate knowledge graphs")
    parser.add_argument("--extracted-dir", type=Path, required=True,
                        help="Directory with extracted module JSON files")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Output directory (default: knowledge-base/knowledge-graph)")
    args = parser.parse_args()

    out_dir = args.output_dir or (KB_ROOT / "knowledge-graph")
    out_dir.mkdir(parents=True, exist_ok=True)

    modules = load_extracted(args.extracted_dir)
    if not modules:
        print("No extracted data found", file=sys.stderr)
        return 1

    print(f"Generating knowledge graphs for {len(modules)} modules...")

    deps = infer_dependencies(modules)

    generate_overview(deps, modules, out_dir)
    generate_pipeline(out_dir)
    generate_graph_json(modules, deps, out_dir)

    for mid, mdata in sorted(modules.items()):
        if mid == "unknown":
            continue
        generate_module_graph(mid, mdata, deps, out_dir)

    md_count = len(list(out_dir.glob("*.md")))
    print(f"Generated: {md_count} Mermaid diagrams + graph.json in {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
