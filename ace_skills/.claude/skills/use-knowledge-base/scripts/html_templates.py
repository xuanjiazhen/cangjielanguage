"""HTML templates for the Cangjie compiler wiki knowledge base."""

BASE_CSS = r"""
:root {
  --bg:#f8f9fa;--bg2:#fff;--fg:#1a1a2e;--fg2:#555;
  --accent:#2563eb;--accent2:#1d4ed8;--border:#e2e8f0;
  --card:#fff;--card-hover:#f1f5f9;--tag:#e0e7ff;--tag-fg:#3730a3;
  --code-bg:#f1f5f9;--kw:#7c3aed;--type:#0891b2;
  --pub:#16a34a;--priv:#dc2626;--prot:#d97706;
  --sidebar-bg:#1e293b;--sidebar-fg:#e2e8f0;--sidebar-active:#3b82f6;
}
[data-theme="dark"]{
  --bg:#0f172a;--bg2:#1e293b;--fg:#e2e8f0;--fg2:#94a3b8;
  --accent:#60a5fa;--accent2:#93c5fd;--border:#334155;
  --card:#1e293b;--card-hover:#334155;--tag:#1e3a5f;--tag-fg:#93c5fd;
  --code-bg:#0f172a;--kw:#c084fc;--type:#22d3ee;
  --sidebar-bg:#0f172a;
}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--fg);display:flex;min-height:100vh}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline;color:var(--accent2)}
.sidebar{width:220px;background:var(--sidebar-bg);color:var(--sidebar-fg);padding:12px 0;position:fixed;height:100vh;overflow-y:auto;z-index:10;font-size:13px}
.sidebar h2{padding:0 14px 10px;font-size:14px;border-bottom:1px solid #334155;margin-bottom:6px}
.sidebar a{color:var(--sidebar-fg);display:block;padding:3px 14px}
.sidebar a:hover,.sidebar a.active{background:var(--sidebar-active);color:#fff;text-decoration:none;border-radius:3px;margin:0 4px;padding:3px 10px}
.sidebar .sec{margin:10px 0}
.sidebar .sec-t{padding:0 14px;font-size:10px;text-transform:uppercase;color:#64748b;letter-spacing:.5px;margin-bottom:3px}
.main{margin-left:220px;flex:1;padding:20px 28px;max-width:1100px}
.bc{font-size:12px;color:var(--fg2);margin-bottom:14px}
.bc a{color:var(--fg2)}
h1{font-size:22px;margin-bottom:6px}
h2{font-size:17px;margin:20px 0 10px;padding-bottom:5px;border-bottom:1px solid var(--border)}
h3{font-size:14px;margin:14px 0 6px}
.stats{display:flex;gap:10px;margin:14px 0;flex-wrap:wrap}
.stat{background:var(--card);border:1px solid var(--border);border-radius:6px;padding:10px 14px;min-width:100px}
.stat .n{font-size:22px;font-weight:700;color:var(--accent)}
.stat .l{font-size:11px;color:var(--fg2)}
.card{background:var(--card);border:1px solid var(--border);border-radius:6px;padding:12px;margin:6px 0;transition:background .15s}
.card:hover{background:var(--card-hover)}
.card h3{margin:0 0 3px;font-size:14px}
.card .desc{font-size:12px;color:var(--fg2);margin:3px 0}
.card .meta{font-size:11px;color:var(--fg2)}
.tag{display:inline-block;background:var(--tag);color:var(--tag-fg);padding:1px 6px;border-radius:3px;font-size:10px;margin:1px}
.tag-pub{background:#dcfce7;color:#166534}
.tag-priv{background:#fee2e2;color:#991b1b}
.tag-prot{background:#fef3c7;color:#92400e}
[data-theme="dark"] .tag-pub{background:#14532d;color:#86efac}
[data-theme="dark"] .tag-priv{background:#450a0a;color:#fca5a5}
[data-theme="dark"] .tag-prot{background:#451a03;color:#fcd34d}
.sig{font-family:'JetBrains Mono',monospace;font-size:12px;background:var(--code-bg);padding:4px 8px;border-radius:3px;overflow-x:auto;white-space:pre-wrap;word-break:break-all;margin:3px 0}
.mi{padding:6px 10px;border-left:3px solid var(--border);margin:3px 0;background:var(--card);border-radius:0 5px 5px 0}
.mi.pub{border-left-color:var(--pub)}
.mi.priv{border-left-color:var(--priv)}
.mi.prot{border-left-color:var(--prot)}
.mi .nm{font-weight:600;font-size:13px}
.mi .desc{font-size:12px;color:var(--fg2);margin:2px 0}
.mi .cr{font-size:11px;margin-top:3px}
.search-box{margin:14px 0}
.search-box input{width:100%;padding:8px 12px;border:1px solid var(--border);border-radius:6px;font-size:13px;background:var(--bg2);color:var(--fg)}
#search-results{margin:6px 0}
.graph-container{width:100%;height:450px;border:1px solid var(--border);border-radius:6px;margin:14px 0;background:var(--bg2)}
.theme-toggle{position:fixed;top:6px;right:14px;z-index:20;cursor:pointer;background:var(--card);border:1px solid var(--border);padding:4px 8px;border-radius:5px;font-size:13px}
.fl{columns:2;column-gap:14px}
.fl .fi{break-inside:avoid;margin:3px 0;font-size:12px}
@media(max-width:900px){.fl{columns:1}.sidebar{display:none}.main{margin-left:0}}
table{width:100%;border-collapse:collapse;margin:10px 0;font-size:12px}
th,td{padding:6px 10px;border:1px solid var(--border);text-align:left}
th{background:var(--card);font-weight:600}
tr:hover{background:var(--card-hover)}
.subdir-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px;margin:14px 0}
.subdir-card{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:14px;transition:background .15s,border-color .15s}
.subdir-card:hover{background:var(--card-hover);border-color:var(--accent)}
.subdir-card h3{margin:0 0 4px;font-size:14px}
.subdir-card .desc{font-size:12px;color:var(--fg2);margin:4px 0 8px;line-height:1.4}
.subdir-card .meta{font-size:11px;color:var(--fg2);display:flex;gap:10px}
.subdir-card .meta span{display:inline-flex;align-items:center;gap:3px}
.sidebar .sub-list a{padding-left:28px;font-size:12px;color:#94a3b8}
.sidebar .sub-list a:hover{color:#fff}
.desc-badge{display:inline-block;background:var(--tag);color:var(--tag-fg);padding:2px 8px;border-radius:4px;font-size:12px;margin:6px 0;line-height:1.4}
.coll{cursor:pointer;user-select:none}
.coll::before{content:'▶ ';font-size:10px}
.coll.open::before{content:'▼ '}
.cc{display:none}.cc.show{display:block}
"""

BASE_JS = r"""
function toggleTheme(){
  var t=document.documentElement;
  t.dataset.theme=t.dataset.theme==='dark'?'light':'dark';
  localStorage.setItem('theme',t.dataset.theme);
}
document.documentElement.dataset.theme=localStorage.getItem('theme')||'light';
document.querySelectorAll('.coll').forEach(function(el){
  el.addEventListener('click',function(){
    this.classList.toggle('open');
    var c=this.nextElementSibling;
    if(c)c.classList.toggle('show');
  });
});
"""

SEARCH_JS = r"""
var searchInput=document.getElementById('search-input');
var searchResults=document.getElementById('search-results');
if(searchInput&&typeof SEARCH_DATA!=='undefined'){
  searchInput.addEventListener('input',function(){
    var q=this.value.toLowerCase().trim();
    if(q.length<2){searchResults.innerHTML='';return;}
    var words=q.split(/\s+/);
    var hits=[];
    SEARCH_DATA.forEach(function(item){
      var text=(item.n+' '+item.d+' '+(item.s||'')).toLowerCase();
      var score=0;
      words.forEach(function(w){if(text.indexOf(w)>=0)score++;});
      if(score>0)hits.push({item:item,score:score});
    });
    hits.sort(function(a,b){return b.score-a.score;});
    var html='';
    hits.slice(0,40).forEach(function(h){
      var i=h.item;
      html+='<div class="card"><h3><a href="'+i.u+'">'+i.n+'</a> <span class="tag">'+i.t+'</span></h3>';
      if(i.d)html+='<div class="desc">'+i.d+'</div>';
      if(i.m)html+='<div class="meta">'+i.m+'</div>';
      html+='</div>';
    });
    if(!html)html='<div class="desc">No results</div>';
    searchResults.innerHTML=html;
  });
}
"""

VIS_JS_CDN = "https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"


def base_page(title, content, breadcrumbs, sidebar_html, depth=0):
    """Generate a complete HTML page."""
    prefix = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — 仓颉编译器知识库</title>
<style>{BASE_CSS}</style>
</head>
<body>
<div class="sidebar">{sidebar_html}</div>
<div class="main">
<div class="bc">{breadcrumbs}</div>
{content}
</div>
<div class="theme-toggle" onclick="toggleTheme()">🌓</div>
<script>{BASE_JS}</script>
</body>
</html>"""


def index_page(modules, total_stats, sidebar_html):
    """Generate the home page."""
    mod_cards = ""
    for m in modules:
        mod_cards += f"""<div class="card">
<h3><a href="module/{m['id']}.html">{m['id']}</a> — {m.get('name','')}</h3>
<div class="desc">{m.get('fileCount',0)} files, {m.get('classCount',0)} classes, {m.get('funcCount',0)} functions</div>
</div>\n"""

    content = f"""<h1>仓颉编译器知识库 Wiki</h1>
<p style="color:var(--fg2);font-size:13px">自动生成自编译器源码，支持双链导航、函数调用链、交互式图谱</p>
<div class="stats">
<div class="stat"><div class="n">{total_stats['files']}</div><div class="l">源文件</div></div>
<div class="stat"><div class="n">{total_stats['classes']}</div><div class="l">类/结构体</div></div>
<div class="stat"><div class="n">{total_stats['methods']}</div><div class="l">方法</div></div>
<div class="stat"><div class="n">{total_stats['functions']}</div><div class="l">自由函数</div></div>
<div class="stat"><div class="n">{total_stats['modules']}</div><div class="l">模块</div></div>
</div>
<div class="search-box"><input id="search-input" placeholder="搜索函数、类、功能描述... (如: devirtualization, type check, readonly)"></div>
<div id="search-results"></div>
<h2>模块</h2>
{mod_cards}
<h2>模块依赖图</h2>
<div class="graph-container" id="dep-graph"></div>
<script src="{VIS_JS_CDN}"></script>
<script>var DEP_GRAPH={{}};{{}}</script>
"""
    return base_page("首页", content, '<a href="index.html">首页</a>', sidebar_html, depth=0)


def module_page(mid, mdata, classes_summary, funcs_summary, sidebar_html, dep_edges):
    """Generate a module page."""
    name = mdata.get("name", mid)
    files = mdata.get("files", [])

    file_html = '<div class="fl">'
    for f in files:
        cc = len(f.get("classes", []))
        fc = len(f.get("freeFunctions", []))
        desc = f.get("description", "")
        extra = f" — {desc}" if desc else ""
        file_html += f'<div class="fi"><code>{f["path"]}</code> ({cc}C {fc}F){extra}</div>\n'
    file_html += '</div>'

    cls_html = ""
    for c in classes_summary:
        mc = c.get("methodCount", 0)
        desc = c.get("description", "")
        desc_s = f'<div class="desc">{desc}</div>' if desc else ""
        cls_html += f"""<div class="card">
<h3><a href="../class/{mid}/{c['safe_name']}.html">{c['name']}</a> <span class="tag">{mc} methods</span></h3>
{desc_s}</div>\n"""

    func_html = ""
    for fn in funcs_summary[:100]:
        desc = fn.get("description", "")
        desc_s = f' — {desc}' if desc else ""
        func_html += f"""<div class="card">
<h3><a href="../function/{mid}/{fn['safe_name']}.html">{fn['name']}</a></h3>
<div class="desc">{fn.get('signature','')[:120]}{desc_s}</div>
</div>\n"""

    content = f"""<h1>{mid} 模块</h1>
<p style="color:var(--fg2)">{name}</p>
<div class="stats">
<div class="stat"><div class="n">{len(files)}</div><div class="l">文件</div></div>
<div class="stat"><div class="n">{len(classes_summary)}</div><div class="l">类</div></div>
<div class="stat"><div class="n">{len(funcs_summary)}</div><div class="l">函数</div></div>
</div>
<h2>源文件</h2>
<h3 class="coll">展开文件列表 ({len(files)} files)</h3>
<div class="cc">{file_html}</div>
<h2>类</h2>
{cls_html}
<h2>自由函数</h2>
<h3 class="coll">展开函数列表 ({len(funcs_summary)} functions)</h3>
<div class="cc">{func_html}</div>
"""
    bc = f'<a href="../index.html">首页</a> / <a href="{mid}.html">{mid}</a>'
    return base_page(f"{mid} 模块", content, bc, sidebar_html, depth=1)


def class_page(mid, cdata, called_by_map, symbol_urls, sidebar_html):
    """Generate a class page."""
    name = cdata["className"]
    desc = cdata.get("description", "")
    bases = cdata.get("baseClasses", [])
    nested = cdata.get("nestedTypes", [])
    methods = cdata.get("methods", [])

    bases_html = ""
    if bases:
        links = []
        for b in bases:
            url = symbol_urls.get(b, "")
            links.append(f'<a href="{url}">{b}</a>' if url else b)
        bases_html = f'<p>继承: {" → ".join(links)}</p>'

    nested_html = ""
    if nested:
        nested_html = f'<p>嵌套类型: {", ".join(nested)}</p>'

    methods_html = ""
    pub_methods = [m for m in methods if m.get("visibility") == "public"]
    priv_methods = [m for m in methods if m.get("visibility") != "public"]

    def render_method(m):
        vis = m.get("visibility", "public")
        vis_cls = vis[:3]
        nm = m["name"]
        sig = m.get("signature", "")
        d = m.get("description", "")
        calls = m.get("calls", [])
        fqn = f"{name}::{nm}"
        cb = called_by_map.get(nm, []) + called_by_map.get(fqn, [])

        calls_html = ""
        if calls:
            links = []
            for c in calls[:15]:
                url = symbol_urls.get(c, "")
                links.append(f'<a href="{url}">{c}</a>' if url else c)
            calls_html += f'<div class="cr call-out">调用 → {", ".join(links)}</div>'
        if cb:
            links = []
            for c in cb[:15]:
                url = symbol_urls.get(c, "")
                links.append(f'<a href="{url}">{c}</a>' if url else c)
            calls_html += f'<div class="cr call-in">← 被调用 {", ".join(links)}</div>'

        d_html = f'<div class="desc">{d}</div>' if d else ""
        func_url = symbol_urls.get(fqn, "")
        name_link = f'<a href="{func_url}">{nm}</a>' if func_url else nm
        return f"""<div class="mi {vis_cls}">
<div class="nm">{name_link} <span class="tag tag-{vis_cls}">{vis}</span></div>
<div class="sig">{sig[:200]}</div>
{d_html}{calls_html}</div>\n"""

    if pub_methods:
        methods_html += "<h3>Public Methods</h3>\n"
        for m in pub_methods:
            methods_html += render_method(m)
    if priv_methods:
        methods_html += f'<h3 class="coll">Private/Protected Methods ({len(priv_methods)})</h3>\n<div class="cc">\n'
        for m in priv_methods:
            methods_html += render_method(m)
        methods_html += "</div>\n"

    content = f"""<h1>{name}</h1>
<p style="color:var(--fg2)">模块: <a href="../../module/{mid}.html">{mid}</a></p>
{"<p>" + desc + "</p>" if desc else ""}
{bases_html}{nested_html}
<div class="stats">
<div class="stat"><div class="n">{len(pub_methods)}</div><div class="l">public</div></div>
<div class="stat"><div class="n">{len(priv_methods)}</div><div class="l">private/protected</div></div>
</div>
<h2>方法</h2>
{methods_html}
"""
    bc = f'<a href="../../index.html">首页</a> / <a href="../../module/{mid}.html">{mid}</a> / {name}'
    return base_page(name, content, bc, sidebar_html, depth=2)


def function_page(mid, fdata, called_by, symbol_urls, sidebar_html):
    """Generate a function page."""
    name = fdata["name"]
    sig = fdata.get("signature", "")
    desc = fdata.get("description", "")
    calls = fdata.get("calls", [])
    fpath = fdata.get("file", "")

    calls_html = ""
    if calls:
        links = []
        for c in calls[:30]:
            url = symbol_urls.get(c, "")
            links.append(f'<a href="{url}">{c}</a>' if url else c)
        calls_html = f'<h3>调用 →</h3><p>{", ".join(links)}</p>'

    cb_html = ""
    if called_by:
        links = []
        for c in called_by[:30]:
            url = symbol_urls.get(c, "")
            links.append(f'<a href="{url}">{c}</a>' if url else c)
        cb_html = f'<h3>← 被调用</h3><p>{", ".join(links)}</p>'

    content = f"""<h1>{name}</h1>
<p style="color:var(--fg2)">模块: <a href="../../module/{mid}.html">{mid}</a></p>
<div class="sig">{sig}</div>
{"<p>" + desc + "</p>" if desc else ""}
{"<p><code>" + fpath + "</code></p>" if fpath else ""}
{calls_html}{cb_html}
"""
    bc = f'<a href="../../index.html">首页</a> / <a href="../../module/{mid}.html">{mid}</a> / {name}'
    return base_page(name, content, bc, sidebar_html, depth=2)
