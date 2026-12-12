#!/usr/bin/env python3
"""Render blog/*.md (front matter: title, date, author) to HTML.

Run by the Pages workflow; generated files land in _site/blog/.
Requires the `markdown` package (pip install markdown).
"""
import html
import pathlib
import re
import shutil
import sys

try:
    import markdown
except ImportError:
    sys.exit("pip install markdown first")

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"

HEADER = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — XPhage Blog</title>
<link rel="icon" href="{prefix}assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<header><div class="wrap"><nav>
  <a class="brand" href="{prefix}"><img src="{prefix}assets/logo.svg" alt="XPhage logo">XPhage</a>
  <a href="{prefix}install.html">Install</a>
  <a href="https://xphage-lang.github.io/book">Learn</a>
  <a href="https://xphage-lang.github.io/Spore">Packages</a>
  <a href="{prefix}blog/">Blog</a>
  <span class="spacer"></span>
  <a href="https://github.com/xphage-lang/XPhage">GitHub</a>
</nav></div></header>
<main><section><div class="wrap">
"""

FOOTER = """</div></section></main>
<footer><div class="wrap">
  <p>XPhage is an official project of AeonCoreX ·
  <a href="https://github.com/xphage-lang/XPhage">GitHub</a> ·
  <a href="https://xphage-lang.github.io/book">Book</a> ·
  <a href="https://xphage-lang.github.io/Spore">Spore</a></p>
</div></footer>
</body>
</html>
"""


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = text[m.end():]
    return meta, body


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    for name in ("index.html", "install.html"):
        shutil.copy(ROOT / name, SITE / name)
    shutil.copytree(ROOT / "assets", SITE / "assets")

    posts = []
    blog_out = SITE / "blog"
    blog_out.mkdir()
    for md_path in sorted((ROOT / "blog").glob("*.md"), reverse=True):
        meta, body = parse(md_path)
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", md_path.stem)
        title = meta.get("title", slug)
        date = meta.get("date", "")
        author = meta.get("author", "")
        rendered = markdown.markdown(body, extensions=["fenced_code"])
        page = HEADER.format(title=html.escape(title), prefix="../")
        page += '<article class="post">\n'
        page += f"<h1>{html.escape(title)}</h1>\n"
        page += f'<p class="meta">{html.escape(date)} · {html.escape(author)}</p>\n'
        page += rendered + "\n</article>\n" + FOOTER
        (blog_out / f"{slug}.html").write_text(page, encoding="utf-8")
        posts.append((date, title, slug, author))

    index = HEADER.format(title="Blog", prefix="../")
    index += "<h2>XPhage Blog</h2>\n"
    index += '<p class="lead">Release announcements and project news.</p>\n'
    index += '<div class="bloglist">\n'
    for date, title, slug, author in posts:
        index += (
            f'<div class="card"><h3><a href="{slug}.html">'
            f"{html.escape(title)}</a></h3>"
            f"<p>{html.escape(date)} · {html.escape(author)}</p></div>\n"
        )
    index += "</div>\n" + FOOTER
    (blog_out / "index.html").write_text(index, encoding="utf-8")
    print(f"built {len(posts)} post(s) into {SITE}")


if __name__ == "__main__":
    main()
