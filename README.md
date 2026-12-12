# XPhage Website

The official website of the [XPhage](https://github.com/xphage-lang/XPhage)
programming language, live at https://xphage-lang.github.io/ —
hosted free on GitHub Pages, with no server to maintain.

## Structure

- `src/pages/` — home, install and blog pages (Astro)
- `src/content/blog/*.md` — blog posts in Markdown (front matter:
  `title`, `date`, `author`)
- `src/layouts/Base.astro` — shared header and footer
- `src/styles/global.css` — brand stylesheet
- `public/` — logo and self-hosted Fira Sans / Fira Mono fonts
  (the same typefaces as the Spore registry)

## Writing a blog post

Add `src/content/blog/YYYY-MM-DD-slug.md` with front matter, push to
`main`, and the Pages workflow publishes it.

## Developing

```sh
npm install
npm run dev
```

## Tech

[Astro](https://astro.build) static site — no client framework, the
only JavaScript is the mobile menu, install tabs and copy buttons.
Self-hosted Fira Sans / Fira Mono fonts, preloaded. Hosting is
GitHub Pages: free, static, no server to maintain.

## License

AGPL-3.0, consistent with the rest of the XPhage ecosystem.
