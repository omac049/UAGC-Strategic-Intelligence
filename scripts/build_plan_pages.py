#!/usr/bin/env python3
"""Build UAGC-branded HTML pages from the strategy and research markdown.

The markdown files stay the source of truth. Run this after editing any of them:

    pip install markdown
    python3 scripts/build_plan_pages.py

Each page is written next to its markdown file with the same name and an .html
extension, styled with assets/uagc-brand.css (UAGC internal-report surface).
"""
import html
import importlib.util
import os
import re
import sys

try:
    import markdown
except ImportError:  # pragma: no cover
    sys.exit("Install the markdown package first: pip install markdown")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_BLOB = "https://github.com/omac049/UAGC-Strategic-Intelligence/blob/main/"
AS_OF = "December 8, 2026"

# (markdown path, page title, status label, status class)
DOCS = [
    ("UAGC-Strategy-2027.md", "Unified Digital and Content Strategy 2027", "Current", "current"),
    ("UAGC-Domain-Migration-SEO-Plan.md", "Domain Migration SEO Plan", "Current", "current"),
    ("research/2026-12/growth-check-2025-vs-2026.md", "Growth Check: 2025 vs. 2026", "Research", "research"),
    ("research/2026-12/degree-gap-list.md", "Degree Catalog Gap List", "Research", "research"),
    ("research/2026-12/weblayout-project-map.md", "Project Groundwork Map", "Research", "research"),
    ("Strategic-Content-Roadmap-2025.md", "Strategic Content Roadmap 2025", "Superseded", "superseded"),
]

# Markdown files that already have a hand-built HTML twin.
# Pages that also have a hand-designed visual edition (scripts/build_visual_pages.py).
VISUAL = {"UAGC-Strategy-2027.md": "UAGC-Strategy-2027-Visual.html",
          "UAGC-Domain-Migration-SEO-Plan.md": "UAGC-Domain-Migration-Visual.html"}

EXTRA_HTML = {"UAGC-Content-Strategy-Priority-List.md": "UAGC-Content-Strategy-Priority-List.html"}

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPTS)
import plan_components as pc  # noqa: E402

NUM_RE = re.compile(r"^\s*[~≈−\-+]?\s*[$]?\d[\d,.]*\s*(%|K|M|pp|/mo|x|×)?\s*$")



def rel(from_dir, target):
    return os.path.relpath(os.path.join(ROOT, target), os.path.join(ROOT, from_dir)).replace(os.sep, "/")


def html_targets():
    t = {md: md[:-3] + ".html" for md, *_ in DOCS}
    t.update(EXTRA_HTML)
    return t


def rewrite_links(body, md_path):
    """Point links at sibling .md files to their HTML pages; leave others alone."""
    here = os.path.dirname(md_path)
    targets = html_targets()

    def fix(m):
        href = m.group(2)
        if re.match(r"^[a-z]+:", href) or href.startswith("#"):
            return m.group(0)
        path, _, frag = href.partition("#")
        norm = os.path.normpath(os.path.join(here, path)).replace(os.sep, "/")
        if norm in targets:
            new = rel(here, targets[norm]) + ("#" + frag if frag else "")
            return f'{m.group(1)}{html.escape(new, quote=True)}"'
        if norm.endswith(".md") and os.path.exists(os.path.join(ROOT, norm)):
            return f'{m.group(1)}{REPO_BLOB}{norm}"'
        return m.group(0)

    return re.sub(r'(href=")([^"]+)"', fix, body)


def polish_tables(body):
    body = re.sub(r"<table>", '<div class="table-wrap"><table>', body)
    body = body.replace("</table>", "</table></div>")

    def cell(m):
        tag, attrs, inner = m.group(1), m.group(2) or "", m.group(3)
        text = re.sub(r"<[^>]+>", "", inner).replace("&nbsp;", " ").strip()
        if text and NUM_RE.match(text) and "class=" not in attrs:
            attrs = attrs.replace(' style="text-align: right;"', "") + ' class="num"'
        return f"<{tag}{attrs}>{inner}</{tag}>"

    return re.sub(r"<(td|th)((?:\s[^>]*)?)>(.*?)</\1>", cell, body, flags=re.S)


def slug(md_path):
    return os.path.basename(md_path)[:-3].lower()


def load_extras(md_path):
    """Optional per-page visuals: scripts/page_extras/<slug>.py with KPIS, TAKEAWAYS, INSERT_AFTER."""
    path = os.path.join(SCRIPTS, "page_extras", slug(md_path).replace("-", "_") + ".py")
    if not os.path.exists(path):
        return {}
    spec = importlib.util.spec_from_file_location("extras_" + slug(md_path).replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {k: getattr(mod, k) for k in ("KPIS", "TAKEAWAYS", "INSERT_AFTER") if hasattr(mod, k)}


def enhance(body):
    """Generic UX layer: section badges, heading anchors, callouts, delta and priority chips."""
    def h2(m):
        attrs, text = m.group(1), m.group(2)
        mm = re.match(r"\s*(\d+)\.\s+(.*)", text, re.S)
        if mm:
            text = f'<span class="sec-num" aria-hidden="true">{mm.group(1)}</span><span>{mm.group(2)}</span>'
        return f"<h2{attrs}>{text}</h2>"
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", h2, body, flags=re.S)

    def anchor(m):
        tag, hid, inner = m.group(1), m.group(2), m.group(3)
        return f'<{tag} id="{hid}">{inner}<a class="anchor" href="#{hid}" aria-label="Link to this section">#</a></{tag}>'
    body = re.sub(r'<(h[23]) id="([^"]+)">(.*?)</\1>', anchor, body, flags=re.S)

    body = re.sub(r"<blockquote>(\s*<p><strong>(?:Superseded|Archived)[^<]*</strong>)", r'<blockquote class="warning">\1', body)

    def cell(m):
        open_tag, inner = m.group(1), m.group(2)
        txt = re.sub(r"<[^>]+>", "", inner).strip()
        if re.fullmatch(r"[−\-–]\s?\d[\d.,]*\s?(%|pp)?", txt):
            inner = f'<span class="delta delta-down"><span aria-hidden="true">▼ </span>{inner}</span>'
        elif re.fullmatch(r"\+\s?\d[\d.,]*\s?(%|pp)?", txt):
            inner = f'<span class="delta delta-up"><span aria-hidden="true">▲ </span>{inner}</span>'
        elif re.fullmatch(r"P[0-3]", txt):
            inner = pc.chip(txt, {"P0": "red", "P1": "red", "P2": "blue", "P3": "neutral"}[txt])
        elif txt in ("High", "Medium", "Low"):
            inner = pc.chip(txt, {"High": "red", "Medium": "orange", "Low": "neutral"}[txt])
        return f"{open_tag}{inner}</td>"
    body = re.sub(r"(<td[^>]*>)(.*?)</td>", cell, body, flags=re.S)
    return body


def insert_after(body, inserts):
    """Insert HTML after the first block following a heading id (or right after the heading if key ends with '!')."""
    for key, snippet in (inserts or {}).items():
        snippet = "".join(snippet) if isinstance(snippet, (list, tuple)) else snippet
        direct = key.endswith("!")
        hid = key.rstrip("!")
        m = re.search(r'<h[2-4] id="%s">.*?</h[2-4]>' % re.escape(hid), body, flags=re.S)
        if not m:
            print(f"  warning: heading id {hid!r} not found", file=sys.stderr)
            continue
        pos = m.end()
        if not direct:
            nxt = re.search(r"</(p|ul|ol|div|blockquote)>", body[pos:])
            if nxt and not re.match(r"\s*<h[2-4]", body[pos:]):
                pos += nxt.end()
        body = body[:pos] + "\n" + snippet + "\n" + body[pos:]
    return body


PAGE_JS = """
(function(){
  var bar=document.querySelector('.progress'), top=document.querySelector('.to-top');
  var links=[].slice.call(document.querySelectorAll('aside.toc a[href^="#"]'));
  var heads=links.map(function(a){return document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));});
  function onScroll(){
    var h=document.documentElement, max=h.scrollHeight-h.clientHeight;
    if(bar) bar.style.width=(max>0?(h.scrollTop/max*100):0)+'%';
    if(top) top.classList.toggle('show', h.scrollTop>600);
    var cur=-1; for(var i=0;i<heads.length;i++){ if(heads[i] && heads[i].getBoundingClientRect().top<120) cur=i; }
    links.forEach(function(a,i){a.classList.toggle('active', i===cur);});
  }
  document.addEventListener('scroll', onScroll, {passive:true}); onScroll();
  if(top) top.addEventListener('click', function(){window.scrollTo({top:0});});
  var pb=document.querySelector('[data-print]'); if(pb) pb.addEventListener('click', function(){
    document.querySelectorAll('details.data-view').forEach(function(d){d.open=true;}); window.print();});
  var toc=document.querySelector('.toc details'); if(toc && window.matchMedia('(max-width: 960px)').matches) toc.open=false;
})();
"""


def build(md_path, title, status, status_cls):
    src = open(os.path.join(ROOT, md_path), encoding="utf-8").read()
    src = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S)  # drop YAML front matter
    src = re.sub(r"\A\s*#\s+[^\n]+\n", "", src)  # the header carries the title
    # Python-Markdown needs a blank line before a list that follows a paragraph line.
    src = re.sub(r"(?m)^((?![ \t]*(?:[-*+]|\d+\.)\s)(?![ \t]*[>|#])[^\n]*\S[^\n]*)\n(?=[ \t]{0,3}(?:[-*+]|\d+\.)\s)", r"\1\n\n", src)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "toc", "attr_list"],
        extension_configs={"toc": {"toc_depth": "2", "permalink": False}},
    )
    body = md.convert(src)
    body = polish_tables(rewrite_links(body, md_path))
    body = enhance(body)
    extras = load_extras(md_path)
    body = insert_after(body, extras.get("INSERT_AFTER"))
    if extras.get("TAKEAWAYS"):
        body = pc.takeaways(extras["TAKEAWAYS"]) + body
    kpis = pc.kpi_strip(extras["KPIS"]) if extras.get("KPIS") else ""
    toc = md.toc
    here = os.path.dirname(md_path)
    css = rel(here, "assets/uagc-brand.css")
    plan_css = rel(here, "assets/uagc-plan.css")
    hub = rel(here, "index.html")
    md_name = os.path.basename(md_path)
    visual = f'<a class="nav-btn" href="{rel(here, VISUAL[md_path])}" style="text-decoration:none">Visual edition</a>' if md_path in VISUAL else ""
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | UAGC Strategic Intelligence</title>
<meta name="description" content="{html.escape(title)}: University of Arizona Global Campus strategic intelligence, as of {AS_OF}.">
<link rel="stylesheet" href="{css}">
<link rel="stylesheet" href="{plan_css}">
</head>
<body>
<div class="progress" aria-hidden="true"></div>
<a class="skip" href="#content">Skip to content</a>
<nav class="doc-nav" aria-label="Breadcrumb">
  <span class="crumbs"><a href="{hub}">Strategic Intelligence Hub</a><span class="sep" aria-hidden="true">›</span>{html.escape(title)}</span>
  {visual}
  <button class="nav-btn" type="button" data-print>Print or save PDF</button>
</nav>
<header class="doc-header">
  <div class="doc-header-inner">
    <p class="eyebrow">University of Arizona Global Campus</p>
    <h1>{html.escape(title)}</h1>
    <p class="meta"><span class="pill {status_cls}">{html.escape(status)}</span><span>As of {AS_OF}</span><span>Internal working document</span></p>
  </div>
</header>
{kpis}
<div class="layout">
  <aside class="toc" aria-label="Contents"><details open><summary>Contents</summary>{toc}</details></aside>
  <article id="content">
{body}
  </article>
</div>
<footer class="doc-footer">
  Source: <a href="{REPO_BLOB}{md_path}">{html.escape(md_name)}</a> (the markdown is the source of truth) · As of {AS_OF} · Built with scripts/build_plan_pages.py · <a href="{hub}">Back to the hub</a>
</footer>
<button class="to-top" type="button" aria-label="Back to top">↑</button>
<script>{PAGE_JS}</script>
</body>
</html>
"""
    out = os.path.join(ROOT, md_path[:-3] + ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    return out


if __name__ == "__main__":
    # Optional args: build only pages whose markdown name contains one of them.
    wanted = sys.argv[1:]
    for doc in DOCS:
        if wanted and not any(w.lower() in doc[0].lower() for w in wanted):
            continue
        print("wrote", os.path.relpath(build(*doc), ROOT))
