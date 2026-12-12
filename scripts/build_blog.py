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
  <div class="cols">
    <div>
      <a class="brand" href="{prefix}"><img src="{prefix}assets/logo.svg" alt="XPhage logo">XPhage</a>
      <p class="tagline">From Silicon to the Stars.</p>
      <p class="about">A programming language for reliable, efficient software — native performance and memory safety with a deliberately medium learning curve. An official project of AeonCoreX, created by Nahid Hasan (cybernahid-dev) in Bangladesh.</p>
    </div>
    <div><h4>Learn</h4><ul>
      <li><a href="{prefix}install.html">Install</a></li>
      <li><a href="https://xphage-lang.github.io/book">The XPhage Book</a></li>
      <li><a href="{prefix}blog/">Blog</a></li>
      <li><a href="https://github.com/xphage-lang/XPhage/releases">Releases</a></li></ul></div>
    <div><h4>Ecosystem</h4><ul>
      <li><a href="https://xphage-lang.github.io/Spore">Spore registry</a></li>
      <li><a href="https://github.com/xphage-lang/XPM">XPM</a></li>
      <li><a href="https://github.com/xphage-lang/xforge">xforge</a></li>
      <li><a href="https://github.com/xphage-lang/setup-xphage">GitHub Action</a></li></ul></div>
    <div><h4>Project</h4><ul>
      <li><a href="https://github.com/xphage-lang/XPhage">GitHub</a></li>
      <li><a href="https://hub.docker.com/r/aeoncorex/xphage">Docker</a></li>
      <li><a href="https://github.com/xphage-lang/XPhage/blob/main/CONTRIBUTING.md">Contributing</a></li>
      <li><a href="mailto:aeoncorexbd@gmail.com">aeoncorexbd@gmail.com</a></li></ul></div>
  </div>
  <div class="bottom">
    <span>© 2026 AeonCoreX · Compiler and tools AGPL-3.0; runtime and standard library carry a linking exception, so your programs stay yours.</span>
    <span class="spacer"></span>
    <span><a href="https://github.com/xphage-lang/XPhage">GitHub</a><a href="{prefix}blog/">Blog</a><a href="mailto:aeoncorexbd@gmail.com">Contact</a></span>
  </div>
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
        page += rendered + "\n</article>\n" + FOOTER.format(prefix="../")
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
    index += "</div>\n" + FOOTER.format(prefix="../")
    (blog_out / "index.html").write_text(index, encoding="utf-8")
    print(f"built {len(posts)} post(s) into {SITE}")


if __name__ == "__main__":
    main()
