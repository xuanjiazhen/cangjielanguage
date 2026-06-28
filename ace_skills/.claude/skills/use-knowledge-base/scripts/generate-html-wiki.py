#!/usr/bin/env python3
"""Generate a multi-page HTML wiki from extracted C++ symbols.

Produces a static site with bidirectional links, interactive graphs,
subdirectory hierarchy, and full-text search.

Usage:
    python3 generate-html-wiki.py --extracted-dir ./scripts/.extracted \
        --output-dir ./knowledge-base/html-wiki
"""

from __future__ import annotations
import argparse, json, os, re, sys
from collections import defaultdict
from pathlib import Path
from html import escape as esc

# Import templates
sys.path.insert(0, str(Path(__file__).parent))
from html_templates import BASE_CSS, BASE_JS, SEARCH_JS


def page_html(title, sidebar, breadcrumb, body, extra_head="", extra_js="", depth=0):
    """Wrap body content in a full HTML page with external CSS/JS."""
    prefix = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — 仓颉编译器知识库</title>
<link rel="stylesheet" href="{prefix}style.css">
{extra_head}
</head>
<body>
<button class="theme-toggle" onclick="toggleTheme()">🌓</button>
{sidebar}
<div class="main">
<div class="bc">{breadcrumb}</div>
{body}
</div>
<script src="{prefix}app.js"></script>
{f'<script src="{prefix}search-data.js"></script>' if extra_head.find('search') >= 0 or depth == 0 else ''}
{f'<script>{extra_js}</script>' if extra_js else ''}
</body>
</html>"""


MODULE_NAMES = {
    "lex":"Lex (词法分析)","parse":"Parse (语法分析)","ast":"AST (抽象语法树)",
    "sema":"Sema (语义分析)","chir":"CHIR (高级IR)","codegen":"CodeGen (代码生成)",
    "macro":"Macro (宏展开)","modules":"Modules (模块系统)","mangle":"Mangle (名称修饰)",
    "driver":"Driver (编译驱动)","basic":"Basic (基础设施)","utils":"Utils (工具库)",
    "frontend":"Frontend (前端协调)","frontend-tool":"FrontendTool",
    "incremental-compilation":"IncrementalCompilation (增量编译)",
    "conditional-compilation":"ConditionalCompilation (条件编译)",
    "meta-transformation":"MetaTransformation (元变换)","option":"Option (编译选项)",
}
PIPELINE = ["lex","parse","ast","sema","chir","codegen"]

class WikiGenerator:
    def __init__(self, extracted_dir: Path, output_dir: Path):
        self.extracted_dir = extracted_dir
        self.output_dir = output_dir
        self.modules: dict[str, dict] = {}
        self.desc_map: dict = {"directories": {}, "classes": {}, "functions": {}, "methods": {}}
        # Global symbol tables
        self.all_classes: dict[str, list] = {}
        self.all_functions: dict[str, list] = {}
        self.all_methods: dict[str, list] = {}
        # Call graph
        self.calls_forward: dict[str, set] = defaultdict(set)
        self.calls_reverse: dict[str, set] = defaultdict(set)
        # Module deps
        self.module_deps: dict[str, set] = defaultdict(set)
        # Stats
        self.module_stats: dict[str, dict] = {}
        # Subdirectory index: mid -> subdir -> {classes, functions, files}
        self.subdir_index: dict = defaultdict(lambda: defaultdict(lambda: {"classes": [], "functions": [], "files": set()}))
        # Reverse lookup: (mid, symbol_name) -> subdir
        self.class_subdir: dict = {}
        self.func_subdir: dict = {}

    def _extract_subdir(self, file_path: str):
        parts = file_path.replace("\\", "/").split("/")
        module_start = None
        for i, p in enumerate(parts):
            if p == "src" and i + 1 < len(parts):
                module_start = i + 1
                break
            if p == "cangjie" and i + 1 < len(parts):
                module_start = i + 1
                break
        if module_start is None or module_start + 1 >= len(parts):
            return None
        subdir_parts = parts[module_start + 1:-1]
        if not subdir_parts:
            return None
        return "/".join(subdir_parts)

    def _get_desc(self, category: str, name: str) -> str:
        return self.desc_map.get(category, {}).get(name, "")

    def load(self):
        for f in sorted(self.extracted_dir.glob("*.json")):
            with open(f, encoding="utf-8") as fh:
                data = json.load(fh)
            mid = data.get("moduleId", f.stem)
            if mid == "unknown":
                continue
            self.modules[mid] = data
        # Load description map
        desc_path = Path(__file__).resolve().parent / "description-map.json"
        if desc_path.exists():
            with open(desc_path, encoding="utf-8") as fh:
                self.desc_map = json.load(fh)
            print(f"Loaded description map: {sum(len(v) for v in self.desc_map.values())} entries")

    def build_indexes(self):
        prefix_map = {
            "cangjie/AST/":"ast","cangjie/Basic/":"basic","cangjie/CHIR/":"chir",
            "cangjie/CodeGen/":"codegen","cangjie/Driver/":"driver",
            "cangjie/Frontend/":"frontend","cangjie/Lex/":"lex",
            "cangjie/Macro/":"macro","cangjie/Mangle/":"mangle",
            "cangjie/Modules/":"modules","cangjie/Option/":"option",
            "cangjie/Parse/":"parse","cangjie/Sema/":"sema","cangjie/Utils/":"utils",
        }
        for mid, mdata in self.modules.items():
            file_count = len(mdata.get("files", []))
            class_count = 0
            method_count = 0
            func_count = 0
            for f in mdata.get("files", []):
                fpath = f["path"]
                subdir = self._extract_subdir(fpath)
                # Module deps from includes
                for inc in f.get("includes", []):
                    for prefix, target in prefix_map.items():
                        if inc.startswith(prefix) and target != mid:
                            self.module_deps[mid].add(target)
                            break
                # Track file in subdir
                if subdir:
                    self.subdir_index[mid][subdir]["files"].add(fpath)
                # Index classes
                for c in f.get("classes", []):
                    class_count += 1
                    cname = c["name"]
                    if cname not in self.all_classes:
                        self.all_classes[cname] = []
                    self.all_classes[cname].append((mid, c, fpath))
                    if subdir:
                        self.subdir_index[mid][subdir]["classes"].append((c, fpath))
                        if (mid, cname) not in self.class_subdir:
                            self.class_subdir[(mid, cname)] = subdir
                    for m in c.get("methods", []):
                        method_count += 1
                        qname = f"{cname}::{m['name']}"
                        if qname not in self.all_methods:
                            self.all_methods[qname] = []
                        self.all_methods[qname].append((mid, m, cname))
                        for callee in m.get("calls", []):
                            self.calls_forward[qname].add(callee)
                            self.calls_reverse[callee].add(qname)
                # Index free functions
                for fn in f.get("freeFunctions", []):
                    func_count += 1
                    fname = fn["name"]
                    if fname not in self.all_functions:
                        self.all_functions[fname] = []
                    self.all_functions[fname].append((mid, fn, fpath))
                    if subdir:
                        self.subdir_index[mid][subdir]["functions"].append((fn, fpath))
                        if (mid, fname) not in self.func_subdir:
                            self.func_subdir[(mid, fname)] = subdir
                    for callee in fn.get("calls", []):
                        self.calls_forward[fname].add(callee)
                        self.calls_reverse[callee].add(fname)
            self.module_stats[mid] = {
                "files": file_count, "classes": class_count,
                "methods": method_count, "functions": func_count,
            }

    def _resolve_link(self, name: str):
        if name in self.all_functions:
            mid = self.all_functions[name][0][0]
            return f"function/{mid}/{name}.html"
        if "::" in name:
            cls, meth = name.rsplit("::", 1)
            if cls in self.all_classes:
                mid = self.all_classes[cls][0][0]
                return f"class/{mid}/{cls}.html#{meth}"
        if name in self.all_classes:
            mid = self.all_classes[name][0][0]
            return f"class/{mid}/{name}.html"
        return None

    def _link(self, name: str, base_depth: int = 2) -> str:
        prefix = "../" * base_depth
        url = self._resolve_link(name)
        if url:
            return f'<a href="{prefix}{url}">{esc(name)}</a>'
        return f'<span>{esc(name)}</span>'

    def _calls_html(self, name: str, depth: int = 2) -> str:
        parts = []
        fwd = self.calls_forward.get(name, set())
        rev = self.calls_reverse.get(name, set())
        if fwd:
            links = ", ".join(self._link(c, depth) for c in sorted(fwd)[:20])
            parts.append(f'<span class="cr">调用 → {links}</span>')
        if rev:
            links = ", ".join(self._link(c, depth) for c in sorted(rev)[:20])
            parts.append(f'<span class="cr">← 被调用 {links}</span>')
        return "<br>".join(parts)

    def _sidebar(self, active_mid: str = "", depth: int = 0) -> str:
        prefix = "../" * depth
        pipeline = ["lex","parse","ast","sema","chir","codegen"]
        links = []
        links.append('<div class="sec"><div class="sec-t">编译流水线</div>')
        for mid in pipeline:
            if mid in self.modules:
                act = ' class="active"' if mid == active_mid else ""
                name = MODULE_NAMES.get(mid, mid)
                links.append(f'<a href="{prefix}module/{mid}.html"{act}>{name}</a>')
                if mid in self.subdir_index:
                    top_subdirs = sorted(sd for sd in self.subdir_index[mid] if "/" not in sd)
                    if top_subdirs:
                        links.append('<div class="sub-list">')
                        for sd in top_subdirs[:8]:
                            links.append(f'<a href="{prefix}subdir/{mid}/{sd.replace("/","_")}.html">{sd}</a>')
                        links.append('</div>')
        links.append('</div>')
        others = [m for m in sorted(self.modules.keys()) if m not in pipeline]
        if others:
            links.append('<div class="sec"><div class="sec-t">支撑模块</div>')
            for mid in others:
                act = ' class="active"' if mid == active_mid else ""
                name = MODULE_NAMES.get(mid, mid)
                links.append(f'<a href="{prefix}module/{mid}.html"{act}>{name}</a>')
                if mid in self.subdir_index:
                    top_subdirs = sorted(sd for sd in self.subdir_index[mid] if "/" not in sd)
                    if top_subdirs:
                        links.append('<div class="sub-list">')
                        for sd in top_subdirs[:8]:
                            links.append(f'<a href="{prefix}subdir/{mid}/{sd.replace("/","_")}.html">{sd}</a>')
                        links.append('</div>')
            links.append('</div>')
        return f"""<div class="sidebar">
<h2><a href="{prefix}index.html" style="color:var(--sidebar-fg)">仓颉编译器</a></h2>
{''.join(links)}
</div>"""

    def _write(self, rel_path: str, content: str):
        p = self.output_dir / rel_path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    def _page(self, title: str, body: str, breadcrumbs: list, sidebar_active: str = "",
              extra_head: str = "", extra_js: str = "", depth: int = 0) -> str:
        bc_html = ' / '.join(
            f'<a href="{url}">{label}</a>' if url else label
            for label, url in breadcrumbs
        )
        return page_html(
            title=title,
            sidebar=self._sidebar(sidebar_active, depth),
            breadcrumb=bc_html, body=body, extra_head=extra_head,
            extra_js=extra_js, depth=depth
        )

    # ---- Page generators ----

    def gen_index(self):
        stats = self.module_stats
        total_files = sum(s["files"] for s in stats.values())
        total_classes = sum(s["classes"] for s in stats.values())
        total_methods = sum(s["methods"] for s in stats.values())
        total_funcs = sum(s["functions"] for s in stats.values())
        total_subdirs = sum(len(v) for v in self.subdir_index.values())

        body = f"""
<h1>仓颉编译器知识库</h1>
<p>自动从源码生成的交互式知识库，支持双链导航、子目录层级和函数调用链追踪。</p>
<div class="stats">
  <div class="stat"><div class="n">{len(self.modules)}</div><div class="l">模块</div></div>
  <div class="stat"><div class="n">{total_subdirs}</div><div class="l">子目录</div></div>
  <div class="stat"><div class="n">{total_files}</div><div class="l">源文件</div></div>
  <div class="stat"><div class="n">{total_classes}</div><div class="l">类/结构体</div></div>
  <div class="stat"><div class="n">{total_methods}</div><div class="l">方法</div></div>
  <div class="stat"><div class="n">{total_funcs}</div><div class="l">自由函数</div></div>
</div>
<div class="search-box"><input id="search-input" placeholder="搜索函数、类、子目录、功能描述（如：解糖、去虚化、类型检查）..." autocomplete="off"></div>
<div id="search-results"></div>
<h2>编译流水线</h2>
<p>{'  →  '.join(f'<a href="module/{m}.html">{MODULE_NAMES.get(m,m)}</a>' for m in PIPELINE)}</p>
<h2>模块一览</h2>
<table><tr><th>模块</th><th>子目录</th><th>文件</th><th>类</th><th>方法</th><th>函数</th></tr>
"""
        for mid in sorted(self.modules.keys()):
            s = stats[mid]
            name = MODULE_NAMES.get(mid, mid)
            nsub = len(self.subdir_index.get(mid, {}))
            body += f'<tr><td><a href="module/{mid}.html">{esc(name)}</a></td>'
            body += f'<td>{nsub}</td><td>{s["files"]}</td><td>{s["classes"]}</td><td>{s["methods"]}</td><td>{s["functions"]}</td></tr>\n'
        body += "</table>"

        # Module dependency graph
        body += '<h2>模块依赖图</h2><div id="module-graph" class="graph-container"></div>'
        nodes = []
        edges = []
        for i, mid in enumerate(sorted(self.modules.keys())):
            color = "#4CAF50" if mid in PIPELINE else "#2196F3"
            nodes.append({"id": mid, "label": MODULE_NAMES.get(mid, mid).split("(")[0].strip(), "color": color})
            for dep in self.module_deps.get(mid, set()):
                if dep in self.modules:
                    edges.append({"from": mid, "to": dep})
        graph_js = f"""
var nodes=new vis.DataSet({json.dumps(nodes)});
var edges=new vis.DataSet({json.dumps(edges)});
var container=document.getElementById('module-graph');
if(container){{var net=new vis.Network(container,{{nodes:nodes,edges:edges}},{{
  edges:{{arrows:'to',color:{{color:'#94a3b8'}}}},
  physics:{{solver:'forceAtlas2Based',forceAtlas2Based:{{gravitationalConstant:-30}}}},
  nodes:{{shape:'box',font:{{size:12}},margin:6}}
}});
net.on('click',function(p){{if(p.nodes.length)window.location='module/'+p.nodes[0]+'.html';}});
}}"""

        self._write("index.html", self._page(
            "仓颉编译器知识库", body,
            [("首页", None)],
            extra_head='<script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>',
            extra_js=SEARCH_JS + graph_js,
            depth=0
        ))

    def gen_module_pages(self):
        for mid, mdata in self.modules.items():
            name = MODULE_NAMES.get(mid, mid)
            s = self.module_stats[mid]
            body = f"""
<h1>{esc(name)}</h1>
<div class="stats">
  <div class="stat"><div class="n">{s['files']}</div><div class="l">文件</div></div>
  <div class="stat"><div class="n">{s['classes']}</div><div class="l">类</div></div>
  <div class="stat"><div class="n">{s['methods']}</div><div class="l">方法</div></div>
  <div class="stat"><div class="n">{s['functions']}</div><div class="l">函数</div></div>
</div>"""
            # Dependencies
            deps = self.module_deps.get(mid, set())
            rev_deps = {m for m, ds in self.module_deps.items() if mid in ds}
            if deps:
                body += '<h2>依赖</h2><p>' + ", ".join(f'<a href="{d}.html">{MODULE_NAMES.get(d,d)}</a>' for d in sorted(deps)) + '</p>'
            if rev_deps:
                body += '<h2>被依赖</h2><p>' + ", ".join(f'<a href="{d}.html">{MODULE_NAMES.get(d,d)}</a>' for d in sorted(rev_deps)) + '</p>'

            # Subdirectories
            subdirs = self.subdir_index.get(mid, {})
            if subdirs:
                top_level = {}
                for sd in sorted(subdirs.keys()):
                    top = sd.split("/")[0]
                    if top not in top_level:
                        top_level[top] = {"classes": [], "functions": [], "files": set(), "children": []}
                    if sd == top:
                        top_level[top]["classes"] = list(subdirs[sd]["classes"])
                        top_level[top]["functions"] = list(subdirs[sd]["functions"])
                        top_level[top]["files"] = set(subdirs[sd]["files"])
                    else:
                        top_level[top]["children"].append(sd)
                        top_level[top]["classes"].extend(subdirs[sd]["classes"])
                        top_level[top]["functions"].extend(subdirs[sd]["functions"])
                        top_level[top]["files"].update(subdirs[sd]["files"])

                body += f'<h2>子目录 ({len(top_level)})</h2><div class="subdir-grid">'
                for sd_name in sorted(top_level.keys()):
                    sd_data = top_level[sd_name]
                    desc_key = f"{mid}/{sd_name}"
                    desc = self._get_desc("directories", desc_key)
                    nc = len(sd_data["classes"])
                    nf = len(sd_data["functions"])
                    nfiles = len(sd_data["files"])
                    children = sd_data["children"]
                    children_html = ""
                    if children:
                        child_links = ", ".join(
                            f'<a href="../subdir/{mid}/{c.replace("/","_")}.html">{c.split("/")[-1]}</a>'
                            for c in sorted(children)[:5]
                        )
                        if len(children) > 5:
                            child_links += f" 等 {len(children)} 个"
                        children_html = f'<div style="font-size:11px;margin-top:4px">子目录: {child_links}</div>'
                    body += f'''<div class="subdir-card">
<h3><a href="../subdir/{mid}/{sd_name.replace("/","_")}.html">{sd_name}</a></h3>
<div class="desc">{esc(desc)}</div>
<div class="meta"><span>{nfiles} 文件</span><span>{nc} 类</span><span>{nf} 函数</span></div>
{children_html}</div>'''
                body += '</div>'

            # Classes
            classes_in_mod = []
            for f in mdata.get("files", []):
                for c in f.get("classes", []):
                    if c.get("methods") or c.get("description") or self._get_desc("classes", c["name"]):
                        classes_in_mod.append((c, f["path"]))
            classes_in_mod.sort(key=lambda x: (-len(x[0].get("methods", [])), x[0]["name"]))

            if classes_in_mod:
                body += f'<h2>类 ({len(classes_in_mod)})</h2>'
                for c, fpath in classes_in_mod[:100]:
                    mc = len(c.get("methods", []))
                    pub = len([m for m in c.get("methods", []) if m.get("visibility") == "public"])
                    desc = c.get("description", "") or self._get_desc("classes", c["name"])
                    safe = c["name"].replace("::", "__").replace("<", "_").replace(">", "_")
                    body += f'''<div class="card">
<h3><a href="../class/{mid}/{safe}.html">{esc(c["name"])}</a></h3>
<div class="desc">{esc(desc)}</div>
<div class="meta">{mc} 方法 ({pub} public) · {esc(fpath)}</div></div>'''

            # Free functions
            funcs_in_mod = []
            for f in mdata.get("files", []):
                for fn in f.get("freeFunctions", []):
                    funcs_in_mod.append((fn, f["path"]))
            funcs_in_mod.sort(key=lambda x: x[0]["name"])

            if funcs_in_mod:
                body += f'<h2>自由函数 ({len(funcs_in_mod)})</h2>'
                if len(funcs_in_mod) > 50:
                    body += '<p class="coll">展开全部</p><div class="cc">'
                for fn, fpath in funcs_in_mod[:200]:
                    desc = fn.get("description", "") or self._get_desc("functions", fn["name"])
                    body += f'''<div class="mi pub">
<span class="nm"><a href="../function/{mid}/{esc(fn["name"])}.html">{esc(fn["name"])}</a></span>
<div class="desc">{esc(desc)}</div>
<div class="sig">{esc(fn.get("signature","")[:120])}</div></div>'''
                if len(funcs_in_mod) > 50:
                    body += '</div>'

            # Files
            body += f'<h2>源文件 ({s["files"]})</h2><div class="fl">'
            for f in mdata.get("files", []):
                body += f'<div class="fi">{esc(f["path"])}</div>'
            body += '</div>'

            self._write(f"module/{mid}.html", self._page(
                name, body,
                [("首页", "../index.html"), (name, None)],
                sidebar_active=mid, depth=1
            ))

    def gen_subdir_pages(self):
        for mid, subdirs in self.subdir_index.items():
            for sd_name, sd_data in subdirs.items():
                desc_key = f"{mid}/{sd_name}"
                desc = self._get_desc("directories", desc_key)
                classes = list(sd_data["classes"])
                functions = list(sd_data["functions"])
                files = sorted(sd_data["files"])

                body = f'<h1>{esc(sd_name)}</h1>'
                if desc:
                    body += f'<div class="desc-badge">{esc(desc)}</div>'
                body += f'<div class="meta">模块: <a href="../../module/{mid}.html">{MODULE_NAMES.get(mid,mid)}</a></div>'
                body += f'''<div class="stats">
<div class="stat"><div class="n">{len(files)}</div><div class="l">文件</div></div>
<div class="stat"><div class="n">{len(classes)}</div><div class="l">类</div></div>
<div class="stat"><div class="n">{len(functions)}</div><div class="l">函数</div></div>
</div>'''

                # Child subdirs
                children = sorted(s for s in subdirs if s.startswith(sd_name + "/") and s.count("/") == sd_name.count("/") + 1)
                if children:
                    body += f'<h2>子目录</h2><div class="subdir-grid">'
                    for child in children:
                        child_desc = self._get_desc("directories", f"{mid}/{child}")
                        child_short = child.split("/")[-1]
                        child_data = subdirs[child]
                        body += f'''<div class="subdir-card">
<h3><a href="{child.replace("/", "_")}.html">{esc(child_short)}</a></h3>
<div class="desc">{esc(child_desc)}</div>
<div class="meta"><span>{len(child_data["files"])} 文件</span><span>{len(child_data["classes"])} 类</span></div></div>'''
                    body += '</div>'

                # Classes
                if classes:
                    classes.sort(key=lambda x: x[0]["name"])
                    body += f'<h2>类 ({len(classes)})</h2>'
                    for c, fpath in classes:
                        cdesc = c.get("description", "") or self._get_desc("classes", c["name"])
                        mc = len(c.get("methods", []))
                        safe = c["name"].replace("::", "__").replace("<", "_").replace(">", "_")
                        body += f'''<div class="card">
<h3><a href="../../class/{mid}/{safe}.html">{esc(c["name"])}</a></h3>
<div class="desc">{esc(cdesc)}</div>
<div class="meta">{mc} 方法 · {esc(fpath)}</div></div>'''

                # Functions
                if functions:
                    functions.sort(key=lambda x: x[0]["name"])
                    body += f'<h2>函数 ({len(functions)})</h2>'
                    for fn, fpath in functions:
                        fdesc = fn.get("description", "") or self._get_desc("functions", fn["name"])
                        body += f'''<div class="mi pub">
<span class="nm"><a href="../../function/{mid}/{esc(fn["name"])}.html">{esc(fn["name"])}</a></span>
<div class="desc">{esc(fdesc)}</div>
<div class="sig">{esc(fn.get("signature","")[:120])}</div></div>'''

                # Files
                if files:
                    body += f'<h2>源文件 ({len(files)})</h2><div class="fl">'
                    for fp in files:
                        body += f'<div class="fi">{esc(fp)}</div>'
                    body += '</div>'

                # Breadcrumbs with subdir hierarchy
                sd_parts = sd_name.split("/")
                bc = [("首页", "../../index.html"), (MODULE_NAMES.get(mid,mid), f"../../module/{mid}.html")]
                for i, part in enumerate(sd_parts[:-1]):
                    parent = "/".join(sd_parts[:i+1])
                    parent_safe = parent.replace("/", "_")
                    bc.append((part, f"{parent_safe}.html"))
                bc.append((sd_parts[-1], None))

                # Use safe filename: replace / with _
                safe_sd = sd_name.replace("/", "_")
                self._write(f"subdir/{mid}/{safe_sd}.html", self._page(
                    f"{sd_name} - {MODULE_NAMES.get(mid,mid)}", body,
                    bc, sidebar_active=mid, depth=2
                ))

    def gen_class_pages(self):
        for mid, mdata in self.modules.items():
            seen = set()
            for f in mdata.get("files", []):
                for c in f.get("classes", []):
                    cname = c["name"]
                    if cname in seen:
                        continue
                    seen.add(cname)
                    safe = cname.replace("::", "__").replace("<", "_").replace(">", "_")
                    desc = c.get("description", "") or self._get_desc("classes", cname)
                    bases = c.get("baseClasses", [])
                    nested = c.get("nestedTypes", [])
                    methods = c.get("methods", [])

                    body = f'<h1>{esc(cname)}</h1>'
                    if desc:
                        body += f'<p>{esc(desc)}</p>'
                    body += f'<div class="meta">模块: <a href="../../module/{mid}.html">{MODULE_NAMES.get(mid,mid)}</a> · 文件: {esc(f["path"])}</div>'

                    if bases:
                        body += '<h2>继承</h2><p>' + ", ".join(self._link(b) for b in bases) + '</p>'
                    if nested:
                        body += '<h2>嵌套类型</h2><p>' + ", ".join(esc(n) for n in nested) + '</p>'

                    vis_order = {"public": 0, "protected": 1, "private": 2}
                    methods.sort(key=lambda m: (vis_order.get(m.get("visibility", "public"), 3), m.get("name", "")))

                    pub_methods = [m for m in methods if m.get("visibility") == "public"]
                    priv_methods = [m for m in methods if m.get("visibility") == "private"]
                    prot_methods = [m for m in methods if m.get("visibility") == "protected"]

                    for label, mlist, css_cls in [("Public 方法", pub_methods, "pub"), ("Protected 方法", prot_methods, "prot"), ("Private 方法", priv_methods, "priv")]:
                        if not mlist:
                            continue
                        body += f'<h2>{label} ({len(mlist)})</h2>'
                        show_all = len(mlist) <= 30
                        if not show_all:
                            body += '<p class="coll">展开全部</p><div class="cc">'
                        for m in mlist:
                            qname = f"{cname}::{m['name']}"
                            mdesc = m.get("description", "") or self._get_desc("methods", qname)
                            sig = m.get("signature", "")
                            calls_html = self._calls_html(qname)
                            body += f'''<div class="mi {css_cls}" id="{esc(m["name"])}">
<span class="nm">{esc(m["name"])}</span> <span class="tag tag-{css_cls}">{m.get("visibility","")}</span>
{"<div class='desc'>"+esc(mdesc)+"</div>" if mdesc else ""}
<div class="sig">{esc(sig[:200])}</div>
{calls_html}
</div>'''
                        if not show_all:
                            body += '</div>'

                    # Breadcrumbs with subdir
                    bc = [("首页", "../../index.html"), (MODULE_NAMES.get(mid,mid), f"../../module/{mid}.html")]
                    subdir = self.class_subdir.get((mid, cname))
                    if subdir:
                        sd_parts = subdir.split("/")
                        for i, part in enumerate(sd_parts):
                            sd_path = "/".join(sd_parts[:i+1]).replace("/", "_")
                            bc.append((part, f"../../subdir/{mid}/{sd_path}.html"))
                    bc.append((cname, None))

                    self._write(f"class/{mid}/{safe}.html", self._page(
                        f"{cname} - {MODULE_NAMES.get(mid,mid)}", body,
                        bc, sidebar_active=mid, depth=2
                    ))

    def gen_function_pages(self):
        for mid, mdata in self.modules.items():
            seen = set()
            for f in mdata.get("files", []):
                for fn in f.get("freeFunctions", []):
                    fname = fn["name"]
                    if fname in seen:
                        continue
                    seen.add(fname)
                    desc = fn.get("description", "") or self._get_desc("functions", fname)
                    sig = fn.get("signature", "")
                    calls_html = self._calls_html(fname)

                    body = f'<h1>{esc(fname)}</h1>'
                    if desc:
                        body += f'<p>{esc(desc)}</p>'
                    body += f'<div class="meta">模块: <a href="../../module/{mid}.html">{MODULE_NAMES.get(mid,mid)}</a> · 文件: {esc(f["path"])}</div>'
                    body += f'<h2>签名</h2><div class="sig">{esc(sig)}</div>'
                    if calls_html:
                        body += f'<h2>调用关系</h2>{calls_html}'

                    # Breadcrumbs with subdir
                    bc = [("首页", "../../index.html"), (MODULE_NAMES.get(mid,mid), f"../../module/{mid}.html")]
                    subdir = self.func_subdir.get((mid, fname))
                    if subdir:
                        sd_parts = subdir.split("/")
                        for i, part in enumerate(sd_parts):
                            sd_path = "/".join(sd_parts[:i+1]).replace("/", "_")
                            bc.append((part, f"../../subdir/{mid}/{sd_path}.html"))
                    bc.append((fname, None))

                    self._write(f"function/{mid}/{esc(fname)}.html", self._page(
                        f"{fname} - {MODULE_NAMES.get(mid,mid)}", body,
                        bc, sidebar_active=mid, depth=2
                    ))

    def gen_search_data(self):
        items = []
        # Subdirectory entries
        for mid, subdirs in self.subdir_index.items():
            for sd_name in subdirs:
                desc = self._get_desc("directories", f"{mid}/{sd_name}")
                safe_sd = sd_name.replace("/", "_")
                items.append({
                    "n": sd_name, "t": "subdir", "m": mid,
                    "d": desc,
                    "u": f"subdir/{mid}/{safe_sd}.html",
                    "s": ""
                })
        # Class entries
        for cname, entries in self.all_classes.items():
            mid = entries[0][0]
            c = entries[0][1]
            safe = cname.replace("::", "__").replace("<", "_").replace(">", "_")
            desc = c.get("description", "") or self._get_desc("classes", cname)
            items.append({
                "n": cname, "t": "class", "m": mid,
                "d": desc,
                "u": f"class/{mid}/{safe}.html",
                "s": " ".join(m["name"] for m in c.get("methods", [])[:10])
            })
        # Function entries
        for fname, entries in self.all_functions.items():
            mid = entries[0][0]
            fn = entries[0][1]
            desc = fn.get("description", "") or self._get_desc("functions", fname)
            items.append({
                "n": fname, "t": "function", "m": mid,
                "d": desc,
                "u": f"function/{mid}/{fname}.html",
                "s": fn.get("signature", "")
            })
        # Method entries
        for qname, entries in self.all_methods.items():
            mid = entries[0][0]
            m = entries[0][1]
            cls_name = entries[0][2]
            safe = cls_name.replace("::", "__").replace("<", "_").replace(">", "_")
            desc = m.get("description", "") or self._get_desc("methods", qname)
            items.append({
                "n": qname, "t": "method", "m": mid,
                "d": desc,
                "u": f"class/{mid}/{safe}.html#{m['name']}",
                "s": m.get("signature", "")
            })
        self._write("search-data.js", f"var SEARCH_DATA={json.dumps(items, ensure_ascii=False)};")

    def generate(self):
        print("Loading extracted data...")
        self.load()
        print(f"Loaded {len(self.modules)} modules")
        print("Building indexes and call graph...")
        self.build_indexes()
        total_calls = sum(len(v) for v in self.calls_forward.values())
        total_subdirs = sum(len(v) for v in self.subdir_index.values())
        print(f"Call graph: {len(self.calls_forward)} callers, {total_calls} call edges")
        print(f"Subdirectories: {total_subdirs} across {len(self.subdir_index)} modules")
        # Write shared CSS/JS
        self._write("style.css", BASE_CSS)
        self._write("app.js", BASE_JS + "\n" + SEARCH_JS)
        print("Generating pages...")
        self.gen_index()
        self.gen_module_pages()
        self.gen_subdir_pages()
        self.gen_class_pages()
        self.gen_function_pages()
        self.gen_search_data()
        total_pages = sum(1 for _ in self.output_dir.rglob("*.html"))
        print(f"Generated {total_pages} HTML pages + shared assets in {self.output_dir}")


def main():
    parser = argparse.ArgumentParser(description="Generate HTML wiki from extracted C++ symbols")
    parser.add_argument("--extracted-dir", required=True, help="Directory with extracted JSON files")
    parser.add_argument("--output-dir", default=None, help="Output directory for HTML wiki")
    args = parser.parse_args()

    extracted = Path(args.extracted_dir).resolve()
    if args.output_dir:
        output = Path(args.output_dir).resolve()
    else:
        output = Path(__file__).resolve().parent.parent / "knowledge-base" / "html-wiki"

    gen = WikiGenerator(extracted, output)
    gen.generate()


if __name__ == "__main__":
    main()
