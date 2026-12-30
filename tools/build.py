#!/usr/bin/env python3
"""Build the Copper wiki: content/**/*.md -> wiki/**/*.html

Usage: pip install markdown && python tools/build.py
Links inside content use paths relative to the wiki folder (faq/renderers.html).
A link to index.html#x means the site home page.
"""
import html, re, shutil, sys
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content"
OUT = ROOT / "wiki"
REPO_EDIT = "https://github.com/CopperLauncher/Website/edit/main/content/"
BASE_URL = "https://copperlauncher.github.io/"

# folder -> sidebar group title, in display order
GROUPS = [
    ("getting-started", "Getting started", "i-play"),
    ("features", "Copper features", "i-bolt"),
    ("going-further", "Going further", "i-tune"),
    ("faq", "FAQ", "i-help"),
    ("about", "About", "i-flag"),
    ("contribute", "Contribute", "i-code"),
]
TONES = ["t-p", "t-s", "t-t", "t-ps", "t-ss", "t-ts"]


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, text[m.end():]


def load_pages():
    pages = []
    for f in sorted(SRC.rglob("*.md")):
        rel = f.relative_to(SRC)
        meta, body = front(f.read_text(encoding="utf-8"))
        folder = rel.parent.name if rel.parent != Path(".") else ""
        slug = rel.stem
        out = (folder + "/" if folder else "") + slug + ".html"
        pages.append(dict(meta=meta, body=body, folder=folder, slug=slug, out=out,
                          title=meta["title"], section=meta["section"],
                          order=int(meta.get("order", 99)), desc=meta.get("desc", ""),
                          src=str(rel).replace("\\", "/")))
    return pages


def sprite():
    idx = (ROOT / "index.html").read_text(encoding="utf-8")
    syms = re.findall(r'<symbol id="i-[^"]+".*?</symbol>', idx, re.S)
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
            + "".join(syms) + "</defs></svg>")


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{name}"/></svg>'


def rewrite_links(h, depth):
    root = "../" * depth          # to site root
    wiki = "../" * (depth - 1)    # to wiki folder

    def fix(m):
        href = m.group(1)
        if re.match(r"(https?:|mailto:|#)", href):
            return m.group(0)
        if href.startswith("index.html"):
            return f'href="{root}{href}"'
        return f'href="{wiki}{href}"'
    return re.sub(r'href="([^"]*)"', fix, h)


def render(body):
    md = markdown.Markdown(extensions=["extra", "admonition", "toc", "sane_lists"],
                           extension_configs={"toc": {"toc_depth": "2-3"}})
    h = md.convert(body)
    return h, md.toc_tokens


def toc_html(tokens):
    flat = []
    for t in tokens:
        flat.append((2, t["id"], t["name"]))
        for c in t.get("children", []):
            flat.append((3, c["id"], c["name"]))
    if len(flat) < 2:
        return ""
    items = "".join(f'<a class="l{lv}" href="#{i}">{n}</a>' for lv, i, n in flat)
    return f'<nav class="toc" aria-label="On this page"><p class="toc__t">On this page</p>{items}</nav>'


def head(title, desc, depth):
    r = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} - Copper Wiki</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#c05836">
<meta property="og:title" content="{html.escape(title)} - Copper Wiki">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{r}images/logo.webp">
<link rel="icon" type="image/webp" href="{r}images/logo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Google+Sans+Flex:wght@300..800&display=swap">
<script>
  document.documentElement.classList.add("js");
  try {{ var t = localStorage.getItem("copper.theme"); if (t === "light" || t === "dark") document.documentElement.dataset.theme = t; }} catch (e) {{}}
</script>
<link rel="stylesheet" href="{r}style.css">
</head>
<body class="wikipage">
'''


def nav(depth, current):
    r = "../" * depth
    def a(label, href, key):
        c = ' aria-current="true"' if key == current else ""
        return f'<a class="layer" href="{href}"{c}>{label}</a>'
    return f'''{sprite()}
<a class="skip" href="#main">Skip to content</a>
<header class="nav" id="top-nav">
  <a class="brand layer" href="{r}index.html" aria-label="Copper Launcher home">
    <img src="{r}images/logo.webp" alt="" width="36" height="36">
    <span>Copper</span>
  </a>
  <nav class="nav__links" aria-label="Main">
    {a("Home", r + "index.html", "home")}
    {a("Features", r + "index.html#features", "features")}
    {a("Wiki", r + "wiki/index.html", "wiki")}
    {a("FAQ", r + "index.html#faq", "faq")}
    {a("Changelog", r + "wiki/changelog.html", "changelog")}
  </nav>
  <div class="nav__actions">
    <button class="btn btn--icon btn--sm layer" id="themeBtn" type="button" aria-label="Toggle dark mode">
      <svg class="icon" id="themeIconMoon" aria-hidden="true"><use href="#i-moon"/></svg>
      <svg class="icon" id="themeIconSun" aria-hidden="true" hidden><use href="#i-sun"/></svg>
    </button>
    <a class="btn btn--icon btn--sm layer nav__discord" href="https://dsc.gg/CopperLauncher" target="_blank" rel="noopener noreferrer" aria-label="Discord">
      <svg class="icon" viewBox="0 0 127.14 96.36" aria-hidden="true"><use href="#i-discord"/></svg>
    </a>
    <a class="btn btn--filled btn--sm nav__get" href="{r}index.html#download">
      {icon("i-download", "icon icon-sm")}<span>Get app</span>
    </a>
  </div>
</header>
'''


def footer(depth):
    r = "../" * depth
    return f'''<footer class="footer">
  <div class="footer__in">
    <div class="footer__row">
      <nav aria-label="Footer">
        <a href="https://github.com/CopperLauncher/Copper-Android" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://dsc.gg/CopperLauncher" target="_blank" rel="noopener noreferrer">Discord</a>
        <a href="{r}wiki/index.html">Wiki</a>
        <a href="{r}wiki/changelog.html">Changelog</a>
        <a href="{r}index.html#credits">Credits</a>
        <a href="https://github.com/CopperLauncher/Copper-android/blob/v3_openjdk/LICENSE" target="_blank" rel="noopener noreferrer">License</a>
      </nav>
      <p class="fine">&copy; 2026 CopperLauncher &middot; Licensed under GNU LGPLv3 &middot; Parts of this wiki are adapted from the <a href="https://pojavlauncher.app/" target="_blank" rel="noopener noreferrer">PojavLauncher wiki</a></p>
    </div>
  </div>
</footer>
<script src="{r}wiki.js"></script>
</body>
</html>
'''


def sidebar(pages, cur, depth):
    wiki = "../" * (depth - 1)
    out = ['<aside class="side" id="side" aria-label="Wiki navigation">',
           '<label class="side__search">' + icon("i-help", "icon icon-sm") +
           '<input id="sideFilter" type="search" placeholder="Filter pages" aria-label="Filter pages"></label>']
    for folder, title, ic in GROUPS:
        items = [p for p in pages if p["folder"] == folder]
        if not items:
            continue
        subs = {}
        for p in sorted(items, key=lambda p: (p["section"], p["order"])):
            subs.setdefault(p["section"], []).append(p)
        out.append(f'<div class="side__group"><h3>{icon(ic, "icon icon-sm")}{title}</h3>')
        for sec, ps in subs.items():
            if sec != title:
                out.append(f'<p class="side__sub">{html.escape(sec.replace(title, "").strip(" ()") or sec)}</p>')
            for p in ps:
                c = ' aria-current="page"' if p is cur else ""
                out.append(f'<a href="{wiki}{p["out"]}"{c}>{html.escape(p["title"])}</a>')
        out.append("</div>")
    cl = [p for p in pages if p["slug"] == "changelog"]
    if cl:
        c = ' aria-current="page"' if cl[0] is cur else ""
        out.append(f'<div class="side__group"><h3>{icon("i-refresh", "icon icon-sm")}Patch notes</h3><a href="{wiki}changelog.html"{c}>Changelog</a></div>')
    out.append("</aside>")
    return "\n".join(out)


def ordered(pages):
    seq = []
    for folder, _, _ in GROUPS:
        items = [p for p in pages if p["folder"] == folder]
        seq += sorted(items, key=lambda p: (p["section"] != items[0]["section"] and 1 or 0, p["section"], p["order"]))
    seq += [p for p in pages if p["slug"] == "changelog"]
    return seq


def page_html(p, pages, seq):
    depth = 2 if p["folder"] else 1
    depth += 0 if p["folder"] else 0
    # wiki/<folder>/x.html is depth 2 from site root; wiki/changelog.html is depth 1
    h, tokens = render(p["body"])
    h = rewrite_links(h, depth)
    i = seq.index(p)
    prev = seq[i - 1] if i > 0 else None
    nxt = seq[i + 1] if i < len(seq) - 1 else None
    wiki = "../" * (depth - 1)
    pager = '<nav class="pager" aria-label="Pages">'
    pager += (f'<a class="pager__a layer" href="{wiki}{prev["out"]}"><small>Previous</small><b>{html.escape(prev["title"])}</b></a>' if prev else "<span></span>")
    pager += (f'<a class="pager__a pager__a--next layer" href="{wiki}{nxt["out"]}"><small>Next</small><b>{html.escape(nxt["title"])}</b></a>' if nxt else "<span></span>")
    pager += "</nav>"
    crumbs = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{wiki}index.html">Wiki</a>'
              f'<span>/</span><span>{html.escape(p["section"])}</span></nav>')
    body = f'''{head(p["title"], p["desc"], depth)}{nav(depth, "changelog" if p["slug"] == "changelog" else "wiki")}
<button class="side-toggle btn btn--tonal btn--sm" id="sideToggle" type="button" aria-controls="side" aria-expanded="false">{icon("i-book", "icon icon-sm")}<span>Wiki menu</span></button>
<div class="wiki-shell">
{sidebar(pages, p, depth)}
<main id="main" class="doc">
{crumbs}
<h1 class="headline doc__title">{html.escape(p["title"])}</h1>
<p class="doc__desc">{html.escape(p["desc"])}</p>
<article class="md doc__body">
{h}
</article>
<p class="doc__edit"><a href="{REPO_EDIT}{p["src"]}" target="_blank" rel="noopener noreferrer">{icon("i-open", "icon icon-sm")}Edit this page on GitHub</a></p>
{pager}
</main>
{toc_html(tokens)}
</div>
{footer(depth)}'''
    return body


def hub_html(pages):
    depth = 1
    cards = []
    for n, (folder, title, ic) in enumerate(GROUPS):
        items = sorted([p for p in pages if p["folder"] == folder], key=lambda p: (p["section"], p["order"]))
        if not items:
            continue
        lis = "".join(f'<li><a href="{p["out"]}"><b>{html.escape(p["title"])}</b><small>{html.escape(p["desc"])}</small></a></li>' for p in items)
        cards.append(f'<section class="hub-card {TONES[n % len(TONES)]}"><h2>{icon(ic)}{title}</h2><ul>{lis}</ul></section>')
    cl = [p for p in pages if p["slug"] == "changelog"][0]
    cards.append(f'<section class="hub-card t-e"><h2>{icon("i-refresh")}Patch notes</h2><ul><li><a href="changelog.html"><b>{cl["title"]}</b><small>{html.escape(cl["desc"])}</small></a></li></ul></section>')
    return f'''{head("Wiki", "Guides, features and answers for the Copper Android launcher.", depth)}{nav(depth, "wiki")}
<main id="main" class="wrap hub">
  <div class="section-head">
    <span class="kicker">{icon("i-book")}<span>Wiki</span></span>
    <h1 class="headline">Everything about Copper</h1>
    <p class="lede">Install guides, a tour of what Copper adds on top of MojoLauncher, fixes for common problems and more.</p>
    <label class="side__search hub__search">{icon("i-help", "icon icon-sm")}<input id="hubFilter" type="search" placeholder="Search the wiki" aria-label="Search the wiki"></label>
  </div>
  <div class="hub-grid">
{chr(10).join(cards)}
  </div>
  <p class="note hub__note">Copper is Android only for now. Not finding something? Ask on <a href="https://dsc.gg/CopperLauncher" target="_blank" rel="noopener noreferrer">Discord</a>.</p>
</main>
{footer(depth)}'''


def main():
    pages = load_pages()
    if OUT.exists():
        shutil.rmtree(OUT)
    seq = ordered(pages)
    for p in pages:
        dest = OUT / p["out"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page_html(p, pages, seq), encoding="utf-8")
    (OUT / "index.html").write_text(hub_html(pages), encoding="utf-8")
    urls = [BASE_URL + "index.html", BASE_URL + "renderers.html", BASE_URL + "wiki/index.html"] + [BASE_URL + "wiki/" + p["out"] for p in pages]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    print(f"built {len(pages)} pages")


if __name__ == "__main__":
    sys.exit(main())
