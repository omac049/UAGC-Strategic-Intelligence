"""Shared shell and SVG helpers for the visual-edition pages (assets/uagc-visual.css).

Brand rules followed here: Arizona Red / Blue / Sky / River / Arizona Blue / Tan / Dark Gray
as the chart order, Orange only for warnings, text never in Sky or Yellow on white, and every
chart carries labels or a data table so meaning never rides on color alone.
"""
import html as _html

RED, BLUE, SKY, RIVER, NAVY, TAN, GRAY = "#AB0520", "#0076A8", "#81D3EB", "#007D8A", "#0C234B", "#D6D2C4", "#53565A"
NAVY_DARK, LINE, SILVER, PAPER = "#05193C", "#D0D0CE", "#98A4AE", "#F1F1F0"
AS_OF = "December 11, 2026"
REPO_BLOB = "https://github.com/omac049/UAGC-Strategic-Intelligence/blob/main/"


def esc(s):
    return _html.escape(str(s), quote=True)


def chapter(cid, num, kicker, title, dek, body, tone="", split=False):
    """One full-width chapter. tone: '' | 'gray' | 'dark'."""
    head = (f'<div class="ch-head rv{" split" if split else ""}"><div><span class="ch-num" aria-hidden="true">{num}</span>'
            f'<p class="ch-kicker">{esc(kicker)}</p><h2>{title}</h2></div>'
            f'<p class="ch-dek">{dek}</p></div>')
    return f'<section class="ch {tone}" id="{cid}" data-label="{esc(kicker)}"><div class="wrap">{head}{body}</div></section>'


def data_table(headers, rows, summary="Show the data"):
    th = "".join(f"<th>{esc(h)}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f'<td{" class=\"n\"" if i else ""}>{esc(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<details class="data"><summary>{esc(summary)}</summary><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></details>'


def legend(items):
    return '<ul class="legend">' + "".join(f'<li><i style="background:{c}"></i>{esc(l)}</li>' for l, c in items) + "</ul>"


def stats(items):
    """items: [(value, label, tone)] for the hero."""
    return '<div class="v-stats">' + "".join(
        f'<div class="v-stat {t}"><div class="n">{v}</div><div class="l">{esc(l)}</div></div>' for v, l, t in items) + "</div>"


def waffle(n_on, total=36, cols=6, color=RED, off="rgba(255,255,255,.14)"):
    cell, gap = 20, 4
    rows = (total + cols - 1) // cols
    out = []
    for i in range(total):
        x, y = (i % cols) * (cell + gap), (i // cols) * (cell + gap)
        out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{color if i < n_on else off}"/>')
    w, h = cols * (cell + gap) - gap, rows * (cell + gap) - gap
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{n_on} of {total}">{"".join(out)}</svg>'


PAGE_JS = """
(function(){
  var d=document, root=d.documentElement; d.body.classList.remove('no-js');
  var rv=[].slice.call(d.querySelectorAll('.rv,.draw,.bar-grow'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');
      [].forEach.call(e.target.querySelectorAll('[data-count]'),count); if(e.target.hasAttribute('data-count')) count(e.target); io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    rv.forEach(function(el){io.observe(el);});
    [].forEach.call(d.querySelectorAll('.v-hero [data-count]'),function(el){count(el);});
  } else { rv.forEach(function(el){el.classList.add('in');}); }
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function count(el){
    if(el._c) return; el._c=1; var to=parseFloat(el.getAttribute('data-count')), dec=(el.getAttribute('data-count').split('.')[1]||'').length;
    var pre=el.getAttribute('data-pre')||'', suf=el.getAttribute('data-suf')||'';
    function fmt(v){return pre+v.toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf;}
    if(reduce){el.textContent=fmt(to);return;}
    var t0=null; function step(t){ if(!t0)t0=t; var p=Math.min((t-t0)/1200,1), e=1-Math.pow(1-p,3); el.textContent=fmt(to*e); if(p<1) requestAnimationFrame(step); else el.textContent=fmt(to);} requestAnimationFrame(step);
  }
  [].forEach.call(d.querySelectorAll('.draw path.ln'),function(p){try{p.style.setProperty('--len',Math.ceil(p.getTotalLength())+1);}catch(e){}});
  var bar=d.querySelector('.v-progress'), dots=d.querySelector('.v-dots'), links=dots?[].slice.call(dots.querySelectorAll('a')):[];
  var secs=links.map(function(a){return d.getElementById(a.getAttribute('href').slice(1));});
  function onScroll(){
    var max=root.scrollHeight-root.clientHeight; if(bar) bar.style.width=(max>0?root.scrollTop/max*100:0)+'%';
    var cur=-1, mid=window.innerHeight*.45; for(var i=0;i<secs.length;i++){ if(secs[i]&&secs[i].getBoundingClientRect().top<mid) cur=i; }
    links.forEach(function(a,i){a.classList.toggle('on',i===cur);});
    if(dots){ var s=cur>=0?secs[cur]:null; dots.classList.toggle('dark', cur<0 || (s&&s.classList.contains('dark'))); }
  }
  d.addEventListener('scroll',onScroll,{passive:true}); onScroll();
})();
"""


def shell(title, description, hero, chapters, full_href, full_label, md_path, other_href, other_label):
    """chapters: list of chapter() strings. Dots are built from each section's id and data-label."""
    import re
    body = "".join(chapters)
    dots = "".join(f'<li><a href="#{i}"><span>{l}</span></a></li>'
                   for i, l in re.findall(r'<section class="ch[^"]*" id="([^"]+)" data-label="([^"]+)"', body))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | UAGC Strategic Intelligence</title>
<meta name="description" content="{esc(description)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/uagc-brand.css">
<link rel="stylesheet" href="assets/uagc-visual.css">
</head>
<body class="v no-js">
<div class="v-progress" aria-hidden="true"></div>
<a class="skip" href="#main">Skip to content</a>
<nav class="v-bar" aria-label="Breadcrumb">
  <span class="crumb"><a href="index.html">Strategic Intelligence Hub</a><span class="sep" aria-hidden="true">›</span>{esc(title)}</span>
  <a class="btn" href="{other_href}">{esc(other_label)}</a>
  <a class="btn" href="{full_href}">{esc(full_label)}</a>
</nav>
<nav aria-label="Chapters"><ul class="v-dots dark">{dots}</ul></nav>
<main id="main">
{hero}
{body}
</main>
<footer class="v-foot"><div class="wrap">
  <p class="big">Want every detail?</p>
  <p>This is the visual edition. The full plan has every table, rule and source. The markdown stays the source of truth:
  <a href="{REPO_BLOB}{md_path}">{esc(md_path)}</a>. As of {AS_OF}. Internal working document. Built with scripts/build_visual_pages.py.</p>
  <div class="row"><a href="{full_href}">{esc(full_label)}</a><a class="alt" href="{other_href}">{esc(other_label)}</a><a class="alt" href="index.html">Back to the hub</a></div>
</div></footer>
<script>{PAGE_JS}</script>
</body>
</html>
"""
