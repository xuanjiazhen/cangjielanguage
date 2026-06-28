#!/usr/bin/env python3
"""Navigate and query the Cangjie compiler knowledge base.

Reads structured JSON metadata from the 9-layer index system for quick
lookups of modules, concepts, architecture, workflows, code navigation,
and function-level details.

Usage:
    python3 use-knowledge-base.py [action] [options]

Actions:
    overview              Show knowledge base overview from root index
    modules               List all modules grouped by subcategory
    module <id>           Show module metadata and components
    search <query>        Search keywords in search-index.json (supports CN/EN)
    xref <module_id>      Show cross-references for a module
    source <file_path>    Look up which module/component owns a source file
    concepts              List all concepts
    workflows             List all workflows
    files <module_id>     List source files in a module (Layer 7)
    class <class_name>    Show class methods and details (Layer 8)
    functions <module_id> List free functions in a module (Layer 8)
    function <name>       Search for a function by name across all modules (Layer 8)
    graph [module_id]     Show knowledge graph (Layer 9, optional module filter)

Examples:
    python3 use-knowledge-base.py overview
    python3 use-knowledge-base.py modules
    python3 use-knowledge-base.py module lex
    python3 use-knowledge-base.py search "语义分析"
    python3 use-knowledge-base.py search parser
    python3 use-knowledge-base.py xref sema
    python3 use-knowledge-base.py source src/Parse/Parser.cpp
    python3 use-knowledge-base.py concepts
    python3 use-knowledge-base.py workflows
    python3 use-knowledge-base.py files sema
    python3 use-knowledge-base.py class TypeChecker
    python3 use-knowledge-base.py class Devirtualization
    python3 use-knowledge-base.py functions chir
    python3 use-knowledge-base.py function RunOnFuncs
    python3 use-knowledge-base.py graph
    python3 use-knowledge-base.py graph sema

With compiler source (--compiler-path required):
    python3 use-knowledge-base.py --compiler-path /path/to/cangjie_compiler find-function "Lexer::Next"
    python3 use-knowledge-base.py --compiler-path /path/to/cangjie_compiler find-class "TypeChecker"
    python3 use-knowledge-base.py --compiler-path /path/to/cangjie_compiler find-file "Devirtualization"
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

KB_ROOT = Path(__file__).resolve().parent.parent / "knowledge-base"
COMPILER_PATH: Path | None = None


# ---------------------------------------------------------------------------
# JSON helpers
# ---------------------------------------------------------------------------

def _load_json(rel_path: str) -> dict:
    """Load a JSON file relative to KB_ROOT."""
    path = KB_ROOT / rel_path
    if not path.exists():
        print(f"File not found: {path.relative_to(KB_ROOT.parent.parent)}", file=sys.stderr)
        sys.exit(1)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Actions
# ---------------------------------------------------------------------------

def cmd_overview() -> int:
    """Show knowledge base overview from root index.json."""
    data = _load_json("index.json")
    print(f"Cangjie Compiler Knowledge Base  v{data['version']}  ({data['lastUpdated']})")
    print("=" * 60)
    for cat in data["categories"]:
        print(f"  [{cat['id']:20s}] {cat['description']}  ({cat['documentCount']} docs)")
    print()
    hints = data.get("searchHints", {})
    if hints:
        print("Search hints:")
        for key, val in hints.items():
            print(f"  {val}")
    return 0


def cmd_modules() -> int:
    """List all modules grouped by subcategory."""
    data = _load_json("modules/index.json")
    print("Compiler Modules")
    print("=" * 60)
    for sub in data.get("subcategories", []):
        print(f"\n  [{sub['subcategory']}]")
        for mod in sub["modules"]:
            deps = ", ".join(mod.get("dependencies", [])) or "(none)"
            src = ", ".join(mod.get("sourceLocations", []))
            print(f"    {mod['id']:12s}  {mod['description']}")
            print(f"    {'':12s}  deps: {deps}  |  src: {src}")
    return 0


def cmd_module(module_id: str) -> int:
    """Show detailed metadata and components for a module."""
    # Module metadata
    meta_path = f"modules/{module_id}.json"
    meta = _load_json(meta_path)
    print(f"Module: {module_id}")
    print("=" * 60)

    # Handle both flat and nested formats
    mod_info = meta.get("module", meta)
    for key in ("name", "description", "purpose"):
        if key in mod_info:
            print(f"  {key}: {mod_info[key]}")

    src_dirs = mod_info.get("sourceDirectories", meta.get("sourceDirectories", []))
    if src_dirs:
        print(f"  source dirs: {', '.join(src_dirs)}")

    # Components
    comp_path = KB_ROOT / "modules" / f"{module_id}-components.json"
    if comp_path.exists():
        comp_data = json.loads(comp_path.read_text(encoding="utf-8"))
        components = comp_data.get("components", {})

        # Handle nested format: components.classes, components.enums, etc.
        if isinstance(components, dict):
            for section_name, items in components.items():
                if isinstance(items, list) and items:
                    print(f"\n  {section_name} ({len(items)}):")
                    for c in items:
                        if isinstance(c, dict):
                            name = c.get("name", c.get("className", "?"))
                            desc = c.get("description", c.get("purpose", ""))
                            loc = c.get("location", "")
                            print(f"    - {name}: {desc}")
                            if loc:
                                print(f"      location: {loc}")
        # Handle flat list format
        elif isinstance(components, list):
            print(f"\n  Components ({len(components)}):")
            for c in components:
                if isinstance(c, dict):
                    name = c.get("name", "?")
                    desc = c.get("description", "")
                    print(f"    - {name}: {desc}")
    return 0


def cmd_search(query: str) -> int:
    """Search keywords in search-index.json (supports CN/EN)."""
    data = _load_json("search-index.json")
    keywords = data.get("index", {}).get("keywords", {})
    aliases = data.get("aliases", {})

    query_lower = query.lower()
    results: list[tuple[str, list]] = []

    # Search keywords
    for kw, info in keywords.items():
        if query_lower in kw.lower():
            docs = info.get("documents", [])
            results.append((kw, docs))

    # Check aliases
    resolved_alias = None
    for alias, target in aliases.items():
        if query_lower in alias.lower():
            resolved_alias = (alias, target)
            break

    if not results and not resolved_alias:
        print(f"No results for '{query}'")
        return 1

    if resolved_alias:
        print(f"Alias: '{resolved_alias[0]}' -> '{resolved_alias[1]}'")
        print()

    seen = set()
    if results:
        print(f"Search results for '{query}':")
        print("-" * 50)
        for kw, docs in results:
            print(f"\n  keyword: {kw}")
            for doc in sorted(docs, key=lambda d: -d.get("relevance", 0)):
                key = (doc["type"], doc["id"])
                if key in seen:
                    continue
                seen.add(key)
                rel = doc.get("relevance", "?")
                print(f"    [{doc['type']:12s}] {doc['id']:20s}  relevance={rel}  path={doc['path']}")
    return 0


def cmd_xref(module_id: str) -> int:
    """Show cross-references for a module."""
    data = _load_json("cross-references.json")
    refs = data.get("references", {})

    # Search in modules first, then concepts, workflows
    for domain in ("modules", "concepts", "workflows"):
        domain_refs = refs.get(domain, {})
        if module_id in domain_refs:
            entry = domain_refs[module_id]
            print(f"Cross-references for {domain}/{module_id}")
            print("=" * 60)

            referenced_by = entry.get("referencedBy", {})
            if referenced_by:
                print("\n  Referenced by:")
                for cat, ids in referenced_by.items():
                    print(f"    {cat}: {', '.join(ids)}")

            references = entry.get("references", {})
            if references:
                print("\n  References:")
                for cat, ids in references.items():
                    print(f"    {cat}: {', '.join(ids)}")
            return 0

    print(f"No cross-references found for '{module_id}'")
    return 1


def cmd_source(file_path: str) -> int:
    """Look up which module/component owns a source file."""
    data = _load_json("search-index.json")
    source_files = data.get("index", {}).get("sourceFiles", {})

    # Exact match
    if file_path in source_files:
        info = source_files[file_path]
        print(f"Source: {file_path}")
        print(f"  module:        {info.get('module', '?')}")
        print(f"  component:     {info.get('component', '?')}")
        print(f"  documentation: {info.get('documentation', '?')}")
        print(f"  metadata:      {info.get('metadata', '?')}")
        return 0

    # Prefix match (for directories or partial paths)
    matches = []
    query_lower = file_path.lower()
    for src, info in source_files.items():
        if query_lower in src.lower():
            matches.append((src, info))

    if matches:
        print(f"Matches for '{file_path}':")
        print("-" * 50)
        for src, info in sorted(matches):
            print(f"  {src}")
            print(f"    module: {info.get('module', '?')}  component: {info.get('component', '?')}")
        return 0

    print(f"No source file mapping found for '{file_path}'")
    return 1


def cmd_concepts() -> int:
    """List all concepts from concepts/index.json."""
    data = _load_json("concepts/index.json")
    print("Concepts")
    print("=" * 60)
    for doc in data.get("documents", data.get("subcategories", [])):
        if isinstance(doc, dict):
            cid = doc.get("id", doc.get("name", "?"))
            desc = doc.get("description", "")
            print(f"  {cid:30s}  {desc}")
    # Also show from search-index concepts section
    si = _load_json("search-index.json")
    concepts = si.get("index", {}).get("concepts", {})
    if concepts:
        print(f"\nConcept → Module mappings:")
        for cname, info in concepts.items():
            related = ", ".join(info.get("relatedModules", []))
            print(f"  {cname:30s}  modules: {related}")
    return 0


def cmd_workflows() -> int:
    """List all workflows from workflows/index.json."""
    data = _load_json("workflows/index.json")
    print("Workflows")
    print("=" * 60)
    for doc in data.get("documents", data.get("subcategories", [])):
        if isinstance(doc, dict):
            wid = doc.get("id", doc.get("name", "?"))
            desc = doc.get("description", "")
            print(f"  {wid:20s}  {desc}")
    return 0


# ---------------------------------------------------------------------------
# Compiler source search (requires --compiler-path)
# ---------------------------------------------------------------------------

def _get_compiler_path() -> Path:
    """Return compiler path; exit with error if not set."""
    if COMPILER_PATH is None or not COMPILER_PATH.is_dir():
        print("Error: --compiler-path is required and must be a directory.", file=sys.stderr)
        print("Example: --compiler-path /path/to/cangjie_compiler", file=sys.stderr)
        sys.exit(1)
    return COMPILER_PATH


def _run_ripgrep(root: Path, pattern: str, *extra: str) -> subprocess.CompletedProcess:
    """Run rg in root with pattern; extra args e.g. -l for files-only."""
    cmd = ["rg", "--no-ignore", "-n", "--engine", "auto", *extra, pattern, str(root)]
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=60,
    )


def _run_grep(root: Path, pattern: str, files_only: bool = False) -> subprocess.CompletedProcess:
    """Fallback: run grep -r in root."""
    cmd = ["grep", "-r", "-n", "-E", pattern, str(root)]
    if files_only:
        cmd.insert(-1, "-l")
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=60,
        cwd=os.getcwd(),
    )


def _run_grep_fixed(root: Path, literal: str) -> subprocess.CompletedProcess:
    """Run grep -r -F (fixed string) in root."""
    return subprocess.run(
        ["grep", "-r", "-n", "-F", literal, str(root)],
        capture_output=True,
        text=True,
        timeout=60,
        cwd=os.getcwd(),
    )


def _search_source(root: Path, pattern: str, files_only: bool = False) -> tuple[str, int]:
    """Search in compiler source; return (stdout, returncode). Prefer rg, fallback grep."""
    try:
        r = _run_ripgrep(root, re.escape(pattern), "-l" if files_only else "")
        if r.returncode in (0, 1):
            return (r.stdout + r.stderr, 0 if r.returncode == 0 else 1)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    try:
        r = _run_grep(root, pattern, files_only=files_only)
        return (r.stdout + r.stderr, r.returncode)
    except FileNotFoundError:
        print("Error: neither 'rg' nor 'grep' found. Install ripgrep (rg) or use grep.", file=sys.stderr)
        return ("", 2)
    except subprocess.TimeoutExpired:
        print("Error: search timed out.", file=sys.stderr)
        return ("", 2)


def cmd_find_function(pattern: str) -> int:
    """Search for function name / qualified name in compiler source."""
    root = _get_compiler_path()
    out, code = _search_source(root, pattern, files_only=False)
    if code == 2:
        return 2
    if not out.strip():
        print(f"No matches for function pattern '{pattern}'")
        return 1
    print(f"Function matches for '{pattern}':")
    print("-" * 60)
    print(out.rstrip())
    return 0


def cmd_find_class(pattern: str) -> int:
    """Search for class/struct definition in compiler source."""
    root = _get_compiler_path()
    escaped = re.escape(pattern)
    regex_rg = r"\b(?:class|struct)\s+" + escaped + r"\b"
    try:
        r = _run_ripgrep(root, regex_rg)
        if r.returncode in (0, 1):
            out = (r.stdout or "") + (r.stderr or "")
            if out.strip():
                print(f"Class/struct matches for '{pattern}':")
                print("-" * 60)
                print(out.rstrip())
                return 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    try:
        out_lines: list[str] = []
        for prefix in ("class ", "struct "):
            r = _run_grep_fixed(root, prefix + pattern)
            if r.returncode == 0 and r.stdout:
                out_lines.extend(r.stdout.strip().splitlines())
        if out_lines:
            print(f"Class/struct matches for '{pattern}':")
            print("-" * 60)
            for line in sorted(set(out_lines)):
                print(line)
            return 0
    except FileNotFoundError:
        print("Error: neither 'rg' nor 'grep' found.", file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print("Error: search timed out.", file=sys.stderr)
        return 2
    print(f"No matches for class/struct '{pattern}'")
    return 1


def cmd_find_file(pattern: str) -> int:
    """List source files whose path or filename contains pattern."""
    root = _get_compiler_path()
    pattern_lower = pattern.lower()
    found: list[Path] = []
    for ext in ("*.cpp", "*.h", "*.hpp", "*.c", "*.inc", "*.fbs"):
        for p in root.rglob(ext):
            try:
                rel = p.relative_to(root)
            except ValueError:
                continue
            if pattern_lower in str(rel).lower():
                found.append(rel)
    found.sort(key=lambda p: (str(p).lower(), p))
    if not found:
        print(f"No files matching '{pattern}'")
        return 1
    print(f"Files matching '{pattern}':")
    print("-" * 60)
    for p in found:
        print(p)
    return 0


# ---------------------------------------------------------------------------
# Layer 7/8/9 commands — function-level knowledge base queries
# ---------------------------------------------------------------------------

def _load_file_index(module_id: str) -> dict | None:
    """Load Layer 7 file index for a module."""
    path = KB_ROOT / "modules" / "files" / module_id / "index.json"
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _load_class_json(module_id: str, class_name: str) -> dict | None:
    """Load Layer 8 class JSON."""
    safe = class_name.replace("::", "__").replace("<", "_").replace(">", "_")
    path = KB_ROOT / "modules" / "files" / module_id / "classes" / f"{safe}.json"
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _load_functions_json(module_id: str) -> dict | None:
    """Load Layer 8 free functions index."""
    path = KB_ROOT / "modules" / "files" / module_id / "functions.json"
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _all_module_ids() -> list[str]:
    """List all module IDs that have file indexes."""
    files_dir = KB_ROOT / "modules" / "files"
    if not files_dir.exists():
        return []
    return sorted(d.name for d in files_dir.iterdir() if d.is_dir())


def _fuzzy_match(query: str, text: str) -> float:
    """Score how well query matches text. Higher = better. 0 = no match."""
    if not query or not text:
        return 0.0
    q = query.lower()
    t = text.lower()
    # Exact substring match
    if q in t:
        return 10.0 + (len(q) / max(len(t), 1))
    # All query words present
    words = q.split()
    if all(w in t for w in words):
        return 5.0 + sum(1 for w in words if w in t) / max(len(words), 1)
    # Partial word match
    matched = sum(1 for w in words if w in t)
    if matched > 0:
        return matched / max(len(words), 1)
    return 0.0


def cmd_files(module_id: str) -> int:
    """List source files in a module with their classes and functions."""
    data = _load_file_index(module_id)
    if not data:
        print(f"No file index found for module '{module_id}'", file=sys.stderr)
        print(f"Available modules: {', '.join(_all_module_ids())}", file=sys.stderr)
        return 1

    print(f"Module: {module_id}  ({data['fileCount']} files, {data['totalClasses']} classes, {data['totalFreeFunctions']} free functions)")
    print("=" * 70)
    for f in data["files"]:
        classes = f.get("classes", [])
        funcs = f.get("freeFunctions", [])
        desc = f.get("description", "")
        parts = []
        if classes:
            parts.append(f"classes: {', '.join(classes[:5])}")
        if funcs:
            parts.append(f"functions: {', '.join(funcs[:5])}")
        detail = f"  [{'; '.join(parts)}]" if parts else ""
        desc_str = f"  — {desc}" if desc else ""
        print(f"  {f['path']}{desc_str}{detail}")
    return 0


def cmd_class(class_name: str) -> int:
    """Show class details: methods, inheritance, description."""
    # Search across all modules
    found = []
    for mid in _all_module_ids():
        cdata = _load_class_json(mid, class_name)
        if cdata:
            found.append((mid, cdata))
            break
        # Also try fuzzy: scan classes dir
        classes_dir = KB_ROOT / "modules" / "files" / mid / "classes"
        if classes_dir.exists():
            for cf in classes_dir.glob("*.json"):
                if class_name.lower() in cf.stem.lower():
                    with open(cf, encoding="utf-8") as fh:
                        cdata = json.load(fh)
                    found.append((mid, cdata))

    if not found:
        print(f"Class '{class_name}' not found in knowledge base.", file=sys.stderr)
        return 1

    for mid, cdata in found[:3]:  # Show top 3 matches
        print(f"Class: {cdata['className']}  (module: {mid})")
        if cdata.get("description"):
            print(f"Description: {cdata['description']}")
        if cdata.get("headerFile"):
            print(f"Header: {cdata['headerFile']}")
        if cdata.get("implFiles"):
            print(f"Impl: {', '.join(cdata['implFiles'][:5])}")
        if cdata.get("baseClasses"):
            print(f"Inherits: {', '.join(cdata['baseClasses'])}")
        if cdata.get("nestedTypes"):
            print(f"Nested types: {', '.join(cdata['nestedTypes'][:10])}")

        methods = cdata.get("methods", [])
        if methods:
            print(f"\nMethods ({len(methods)}):")
            print("-" * 70)
            for m in methods:
                vis = m.get("visibility", "public")
                desc = m.get("description", "")
                sig = m.get("signature", "")
                desc_str = f"  — {desc}" if desc else ""
                print(f"  [{vis:9s}] {m['name']}{desc_str}")
                if sig:
                    print(f"             {sig[:100]}")
        print()
    return 0


def cmd_functions(module_id: str) -> int:
    """List free functions in a module."""
    data = _load_functions_json(module_id)
    if not data:
        print(f"No functions index for module '{module_id}'", file=sys.stderr)
        return 1

    funcs = data.get("functions", [])
    print(f"Module: {module_id}  ({len(funcs)} free functions)")
    print("=" * 70)
    for fn in funcs:
        desc = fn.get("description", "")
        desc_str = f"  — {desc}" if desc else ""
        print(f"  {fn['name']}{desc_str}")
        if fn.get("signature"):
            print(f"    {fn['signature'][:120]}")
        print(f"    File: {fn.get('file', '')}")
    return 0


def cmd_function(query: str) -> int:
    """Search for functions by name or description across all modules.

    Supports fuzzy matching: searches both function names and descriptions.
    Use this to find functions by what they DO, not just their name.
    """
    results = []  # (score, module_id, func_info, source_type)

    for mid in _all_module_ids():
        # Search class methods
        classes_dir = KB_ROOT / "modules" / "files" / mid / "classes"
        if classes_dir.exists():
            for cf in classes_dir.glob("*.json"):
                with open(cf, encoding="utf-8") as fh:
                    cdata = json.load(fh)
                cname = cdata.get("className", "")
                for m in cdata.get("methods", []):
                    # Match against name + description + signature + class name
                    text = f"{m['name']} {m.get('description', '')} {m.get('signature', '')} {cname}"
                    score = _fuzzy_match(query, text)
                    if score > 0:
                        results.append((score, mid, {
                            "name": f"{cname}::{m['name']}",
                            "signature": m.get("signature", ""),
                            "description": m.get("description", ""),
                            "visibility": m.get("visibility", ""),
                            "file": cdata.get("headerFile") or (cdata.get("implFiles") or [""])[0],
                        }, "method"))

        # Search free functions
        fdata = _load_functions_json(mid)
        if fdata:
            for fn in fdata.get("functions", []):
                text = f"{fn['name']} {fn.get('description', '')} {fn.get('signature', '')}"
                score = _fuzzy_match(query, text)
                if score > 0:
                    results.append((score, mid, fn, "function"))

    if not results:
        print(f"No functions matching '{query}'")
        return 1

    # Sort by score descending, show top results
    results.sort(key=lambda x: x[0], reverse=True)
    shown = min(30, len(results))
    print(f"Found {len(results)} matches for '{query}' (showing top {shown}):")
    print("=" * 70)

    for score, mid, info, stype in results[:shown]:
        tag = "METHOD" if stype == "method" else "FUNC"
        desc = info.get("description", "")
        desc_str = f"\n    Description: {desc}" if desc else ""
        vis = f"[{info['visibility']}] " if info.get("visibility") else ""
        print(f"  [{tag}] {vis}{info['name']}  (module: {mid}){desc_str}")
        if info.get("signature"):
            print(f"    Signature: {info['signature'][:120]}")
        if info.get("file"):
            print(f"    File: {info['file']}")
        print()
    return 0


def cmd_graph(module_id: str = None) -> int:
    """Show knowledge graph. If module_id given, show module graph; otherwise overview."""
    graph_dir = KB_ROOT / "knowledge-graph"
    if not graph_dir.exists():
        print("Knowledge graph not generated yet. Run generate-all.sh first.", file=sys.stderr)
        return 1

    if module_id:
        path = graph_dir / f"{module_id}.md"
    else:
        path = graph_dir / "overview.md"

    if not path.exists():
        print(f"Graph not found: {path.name}", file=sys.stderr)
        avail = [f.stem for f in graph_dir.glob("*.md")]
        print(f"Available: {', '.join(avail)}", file=sys.stderr)
        return 1

    with open(path, encoding="utf-8") as f:
        print(f.read())
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    global KB_ROOT, COMPILER_PATH
    parser = argparse.ArgumentParser(
        description="Navigate and query the Cangjie compiler knowledge base."
    )
    parser.add_argument(
        "--base-dir", type=Path, default=None,
        help="Override knowledge base root directory",
    )
    parser.add_argument(
        "--compiler-path", type=Path, default=None,
        help="Path to cangjie_compiler repo (required for find-function, find-class, find-file)",
    )
    sub = parser.add_subparsers(dest="action")

    sub.add_parser("overview", help="Show knowledge base overview")
    sub.add_parser("modules", help="List all modules")

    p_mod = sub.add_parser("module", help="Show module details")
    p_mod.add_argument("module_id", help="Module ID (e.g., lex, parse, sema)")

    p_search = sub.add_parser("search", help="Search keywords")
    p_search.add_argument("query", help="Search query (CN/EN)")

    p_xref = sub.add_parser("xref", help="Show cross-references")
    p_xref.add_argument("module_id", help="Module/concept ID")

    p_src = sub.add_parser("source", help="Look up source file ownership")
    p_src.add_argument("file_path", help="Source file path")

    sub.add_parser("concepts", help="List all concepts")
    sub.add_parser("workflows", help="List all workflows")

    # Layer 7/8/9 commands
    p_files = sub.add_parser("files", help="List source files in a module (Layer 7)")
    p_files.add_argument("module_id", help="Module ID (e.g., sema, chir)")

    p_cls = sub.add_parser("class", help="Show class methods and details (Layer 8)")
    p_cls.add_argument("class_name", help="Class name (e.g., TypeChecker, Devirtualization)")

    p_funcs = sub.add_parser("functions", help="List free functions in a module (Layer 8)")
    p_funcs.add_argument("module_id", help="Module ID (e.g., sema, chir)")

    p_func = sub.add_parser("function", help="Search function by name or description keyword")
    p_func.add_argument("query", help="Function name or description keyword (e.g., 'readonly', 'devirtualization', 'type check')")

    p_graph = sub.add_parser("graph", help="Show knowledge graph (Layer 9)")
    p_graph.add_argument("module_id", nargs="?", default=None, help="Optional module ID for module-specific graph")

    p_ff = sub.add_parser("find-function", help="Search for function in compiler source (requires --compiler-path)")
    p_ff.add_argument("pattern", help="Function name or qualified name (e.g. Lexer::Next)")
    p_fc = sub.add_parser("find-class", help="Search for class/struct in compiler source (requires --compiler-path)")
    p_fc.add_argument("pattern", help="Class or struct name (e.g. TypeChecker)")
    p_ffile = sub.add_parser("find-file", help="List files matching name/path in compiler (requires --compiler-path)")
    p_ffile.add_argument("pattern", help="Substring to match in file path (e.g. Devirtualization)")

    args = parser.parse_args()

    if args.base_dir:
        KB_ROOT = args.base_dir.resolve()
    COMPILER_PATH = args.compiler_path.resolve() if args.compiler_path else None

    if not KB_ROOT.is_dir():
        print(f"Knowledge base not found at {KB_ROOT}", file=sys.stderr)
        return 1

    actions = {
        "overview": lambda: cmd_overview(),
        "modules": lambda: cmd_modules(),
        "module": lambda: cmd_module(args.module_id),
        "search": lambda: cmd_search(args.query),
        "xref": lambda: cmd_xref(args.module_id),
        "source": lambda: cmd_source(args.file_path),
        "concepts": lambda: cmd_concepts(),
        "workflows": lambda: cmd_workflows(),
        "files": lambda: cmd_files(args.module_id),
        "class": lambda: cmd_class(args.class_name),
        "functions": lambda: cmd_functions(args.module_id),
        "function": lambda: cmd_function(args.query),
        "graph": lambda: cmd_graph(args.module_id),
        "find-function": lambda: cmd_find_function(args.pattern),
        "find-class": lambda: cmd_find_class(args.pattern),
        "find-file": lambda: cmd_find_file(args.pattern),
    }

    if not args.action:
        parser.print_help()
        return 0

    return actions[args.action]()


if __name__ == "__main__":
    sys.exit(main())




