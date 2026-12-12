# XPhage Website

The official website of the [XPhage](https://github.com/xphage-lang/XPhage)
programming language, live at https://xphage-lang.github.io/ —
hosted free on GitHub Pages, with no server to maintain.

## Structure

- `index.html` — home page
- `install.html` — installation for every platform
- `blog/*.md` — blog posts in Markdown (front matter: `title`,
  `date`, `author`); rendered to HTML at deploy time
- `assets/` — brand stylesheet and logo
- `scripts/build_blog.py` — assembles `_site/` for deployment

## Writing a blog post

Add `blog/YYYY-MM-DD-slug.md` with front matter, push to `main`,
and the Pages workflow publishes it. No build tools to install
locally; to preview, run:

```sh
pip install markdown
python3 scripts/build_blog.py
python3 -m http.server -d _site
```

## Tech

Hand-written HTML/CSS (no framework, no JavaScript build step) with
self-hosted Fira Sans / Fira Mono fonts — the same typefaces as the
Spore registry. Blog posts are Markdown rendered by a small Python
script (`scripts/build_blog.py`, using the `markdown` package) in the
GitHub Pages workflow. Hosting is GitHub Pages: free, static, no
server to maintain.

## License

AGPL-3.0, consistent with the rest of the XPhage ecosystem.
