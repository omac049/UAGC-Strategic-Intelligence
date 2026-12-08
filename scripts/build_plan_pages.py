#!/usr/bin/env python3
"""Build UAGC-branded HTML pages from the strategy and research markdown.

The markdown files stay the source of truth. Run this after editing any of them:

    pip install markdown
    python3 scripts/build_plan_pages.py

Each page is written next to its markdown file with the same name and an .html
extension, styled with assets/uagc-brand.css (UAGC internal-report surface).
"""
import html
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
EXTRA_HTML = {"UAGC-Content-Strategy-Priority-List.md": "UAGC-Content-Strategy-Priority-List.html"}

NUM_RE = re.compile(r"^\s*[~≈−\-+]?\s*[$]?\d[\d,.]*\s*(%|K|M|pp|/mo|x|×)?\s*$")

PAGE_CSS = """
  body { margin: 0; background: var(--white); font-size: 16px; line-height: 24px; }
  .skip { position: absolute; left: -9999px; }
  .skip:focus { left: 16px; top: 16px; background: var(--white); padding: 8px; z-index: 10; }
  .doc-nav { background: var(--arizona-blue-dark); color: var(--white); padding: 12px 32px; font-size: 14px; line-height: 18px; }
  .doc-nav a { color: var(--white); text-decoration: none; font-weight: 600; }
  .doc-nav a:hover { color: var(--sky); text-decoration: underline; }
  .doc-nav span { color: var(--silver); margin: 0 8px; }
  .doc-header { background: var(--arizona-blue); color: var(--white); padding: 32px; }
  .doc-header .eyebrow { margin: 0; font-size: 12px; line-height: 16px; letter-spacing: .5px; text-transform: uppercase; font-weight: 600; }
  .doc-header h1 { margin: 8px 0 0; font-size: 32px; line-height: 40px; font-weight: 700; color: var(--white); }
  .doc-header .meta { margin: 8px 0 0; color: var(--sky); }
  .pill { display: inline-block; margin-left: 8px; padding: 0 8px; border-radius: 8px; font-size: 12px; line-height: 20px; font-weight: 600; text-transform: uppercase; letter-spacing: .5px; vertical-align: middle; }
  .pill.current { background: var(--white); color: var(--arizona-blue); }
  .pill.research { background: var(--blue); color: var(--white); }
  .pill.superseded { background: var(--orange); color: var(--black); }
  .layout { max-width: 1280px; margin: 0 auto; padding: 32px; display: grid; grid-template-columns: 260px minmax(0, 1fr); gap: 48px; }
  .toc { position: sticky; top: 16px; align-self: start; max-height: calc(100vh - 32px); overflow: auto; font-size: 14px; line-height: 18px; border: 1px solid var(--light-gray); border-radius: 8px; padding: 16px; background: var(--light-gray-30); }
  .toc h2 { font-size: 12px; line-height: 16px; text-transform: uppercase; letter-spacing: .5px; color: var(--dark-gray); margin: 0 0 8px; }
  .toc ul { list-style: none; margin: 0; padding-left: 0; }
  .toc ul ul { padding-left: 16px; }
  .toc li { margin: 4px 0; }
  aside.toc li a { color: var(--arizona-blue); text-decoration: none; }
  aside.toc li a:hover { color: var(--arizona-red); text-decoration: underline; }
  .toc .toc { border: 0; padding: 0; background: none; position: static; max-height: none; }
  article { min-width: 0; color: var(--black); }
  article h2 { color: var(--arizona-blue); font-size: 28px; line-height: 40px; font-weight: 600; margin: 48px 0 16px; padding-top: 16px; border-top: 4px solid var(--arizona-red); }
  article h3 { color: var(--arizona-blue); font-size: 22px; line-height: 32px; font-weight: 600; margin: 32px 0 8px; }
  article h4 { color: var(--arizona-blue); font-size: 18px; line-height: 24px; font-weight: 600; margin: 24px 0 8px; }
  article p, article li { max-width: 80ch; }
  article a { color: var(--arizona-red); text-decoration: underline; }
  article a:hover, article a:active { color: var(--arizona-red-dark); }
  article a:visited { color: var(--purple); }
  article blockquote { margin: 16px 0; padding: 16px 24px; background: var(--light-gray-30); border-left: 4px solid var(--arizona-red); border-radius: 8px; }
  article blockquote p { margin: 0 0 8px; }
  article blockquote p:last-child { margin: 0; }
  article code { font-family: 'JetBrains Mono', Menlo, Consolas, monospace; font-size: 14px; background: var(--light-gray-30); padding: 0 4px; border-radius: 4px; }
  article pre { background: var(--light-gray-30); border: 1px solid var(--light-gray); border-radius: 8px; padding: 16px; overflow: auto; }
  article pre code { background: none; padding: 0; }
  article hr { border: 0; border-top: 1px solid var(--light-gray); margin: 32px 0; }
  .table-wrap { overflow-x: auto; margin: 16px 0 24px; border: 1px solid var(--light-gray); border-radius: 8px; }
  article table { width: 100%; border-collapse: collapse; font-size: 14px; line-height: 20px; }
  article th, article td { padding: 8px 12px; border: 1px solid var(--light-gray); text-align: left; vertical-align: top; }
  article thead th { position: sticky; top: 0; }
  article td.num, article th.num { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
  .doc-footer { border-top: 1px solid var(--light-gray); background: var(--light-gray-30); color: var(--dark-gray); font-size: 14px; line-height: 18px; padding: 24px 32px; }
  .doc-footer a { color: var(--arizona-red); }
  @media (max-width: 960px) {
    .layout { grid-template-columns: 1fr; padding: 24px 16px; gap: 24px; }
    .toc { position: static; max-height: none; }
    .doc-header h1 { font-size: 24px; line-height: 32px; }
    article h2 { font-size: 24px; line-height: 32px; }
  }
  @media print {
    @page { size: letter; margin: 0.5in; }
    .doc-nav, .toc, .skip { display: none; }
    .layout { display: block; padding: 0; }
    .doc-header { padding: 16px; }
    .table-wrap { overflow: visible; }
    article h2 { break-after: avoid; }
    article table { break-inside: auto; }
  }
"""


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


def build(md_path, title, status, status_cls):
    src = open(os.path.join(ROOT, md_path), encoding="utf-8").read()
    src = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S)  # drop YAML front matter
    src = re.sub(r"\A\s*#\s+[^\n]+\n", "", src)  # the header carries the title
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "toc", "attr_list"],
        extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}},
    )
    body = md.convert(src)
    body = polish_tables(rewrite_links(body, md_path))
    toc = md.toc
    here = os.path.dirname(md_path)
    css = rel(here, "assets/uagc-brand.css")
    hub = rel(here, "index.html")
    md_name = os.path.basename(md_path)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | UAGC Strategic Intelligence</title>
<meta name="description" content="{html.escape(title)}: University of Arizona Global Campus strategic intelligence, as of {AS_OF}.">
<style>{PAGE_CSS}</style>
<link rel="stylesheet" href="{css}">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<nav class="doc-nav" aria-label="Breadcrumb"><a href="{hub}">Strategic Intelligence Hub</a><span aria-hidden="true">›</span>{html.escape(title)}</nav>
<header class="doc-header">
  <p class="eyebrow">University of Arizona Global Campus</p>
  <h1>{html.escape(title)} <span class="pill {status_cls}">{html.escape(status)}</span></h1>
  <p class="meta">As of {AS_OF} · Internal working document</p>
</header>
<div class="layout">
  <aside class="toc" aria-label="Contents"><h2>Contents</h2>{toc}</aside>
  <article id="content">
{body}
  </article>
</div>
<footer class="doc-footer">
  Source: <a href="{REPO_BLOB}{md_path}">{html.escape(md_name)}</a> (the markdown is the source of truth) · As of {AS_OF} · Built with scripts/build_plan_pages.py · <a href="{hub}">Back to the hub</a>
</footer>
</body>
</html>
"""
    out = os.path.join(ROOT, md_path[:-3] + ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    return out


if __name__ == "__main__":
    for doc in DOCS:
        print("wrote", os.path.relpath(build(*doc), ROOT))
