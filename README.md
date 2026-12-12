# XPhage Website

The official website of the [XPhage](https://github.com/xphage-lang/XPhage)
programming language, live at https://xphage-lang.github.io/ —
hosted free on GitHub Pages, with no server to maintain.

## Structure

- `src/pages/` — home, install and blog pages (Astro)
- `src/content/blog/*.md` — blog posts in Markdown (front matter:
  `title`, `date`, `author`, `excerpt`, `category`, `tags`)
- `src/layouts/Base.astro` — shared header and footer
- `src/styles/global.css` — brand stylesheet
- `public/` — logo and self-hosted Fira Sans / Fira Mono fonts
  (the same typefaces as the Spore registry)

## Writing a blog post

Add `src/content/blog/YYYY-MM-DD-slug.md` with front matter, push to
`main`, and the Pages workflow publishes it. Categories are Releases,
Engineering, Compiler Internals, Language Design, Ecosystem and
Tutorials; a category page appears automatically once it has an
article. Reading time and the table of contents are generated from
the article itself. The blog also publishes a machine-readable
index at `/blog-index.json` and an RSS feed at `/blog/feed.xml`,
both generated from the same posts.

## Developing

```sh
npm install
npm run dev
```

## Tech

[Astro](https://astro.build) static site — no client framework, the
only JavaScript is the mobile menu, install tabs, copy buttons and
the article reading-progress bar.
Self-hosted Fira Sans / Fira Mono fonts, preloaded. Hosting is
GitHub Pages: free, static, no server to maintain.

## License

AGPL-3.0, consistent with the rest of the XPhage ecosystem.
