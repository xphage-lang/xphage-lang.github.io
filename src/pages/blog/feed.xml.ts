import { posts } from "../../lib/posts";

export const prerender = true;

const esc = (s: string) =>
  s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");

export function GET() {
  const items = posts
    .map((p) => {
      const url = `https://xphage-lang.github.io/blog/${p.slug}/`;
      const pubDate = new Date(`${p.date}T00:00:00Z`).toUTCString();
      return `    <item>
      <title>${esc(p.title)}</title>
      <link>${url}</link>
      <guid isPermaLink="true">${url}</guid>
      <pubDate>${pubDate}</pubDate>
      <category>${esc(p.category)}</category>
      <description>${esc(p.excerpt)}</description>
    </item>`;
    })
    .join("\n");
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>XPhage Blog</title>
    <link>https://xphage-lang.github.io/blog/</link>
    <description>XPhage engineering updates, release announcements, technical articles, and ecosystem developments.</description>
    <language>en</language>
    <atom:link href="https://xphage-lang.github.io/blog/feed.xml" rel="self" type="application/rss+xml" />
${items}
  </channel>
</rss>
`;
  return new Response(xml, {
    headers: { "content-type": "application/rss+xml; charset=utf-8" },
  });
}
