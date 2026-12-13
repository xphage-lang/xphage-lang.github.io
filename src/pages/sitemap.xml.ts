import { posts, activeCategories, categorySlug } from "../lib/posts";

export const prerender = true;

const SITE = "https://xphage-lang.github.io";

export function GET() {
  const latest = posts[0]?.date;
  const urls: { loc: string; lastmod?: string; changefreq: string; priority: string }[] = [
    { loc: `${SITE}/`, lastmod: latest, changefreq: "weekly", priority: "1.0" },
    { loc: `${SITE}/install/`, changefreq: "monthly", priority: "0.9" },
    { loc: `${SITE}/Spore/`, changefreq: "weekly", priority: "0.9" },
    { loc: `${SITE}/book/`, changefreq: "weekly", priority: "0.9" },
    { loc: `${SITE}/xpm-book/`, changefreq: "monthly", priority: "0.8" },
    { loc: `${SITE}/blog/`, lastmod: latest, changefreq: "weekly", priority: "0.9" },
    ...posts.map((p) => ({
      loc: `${SITE}/blog/${p.slug}/`,
      lastmod: p.date,
      changefreq: "monthly",
      priority: "0.8",
    })),
    ...activeCategories.map((c) => ({
      loc: `${SITE}/blog/category/${categorySlug(c)}/`,
      lastmod: latest,
      changefreq: "weekly",
      priority: "0.6",
    })),
  ];
  const body = urls
    .map(
      (u) => `  <url>
    <loc>${u.loc}</loc>${u.lastmod ? `\n    <lastmod>${u.lastmod}</lastmod>` : ""}
    <changefreq>${u.changefreq}</changefreq>
    <priority>${u.priority}</priority>
  </url>`,
    )
    .join("\n");
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${body}
</urlset>
`;
  return new Response(xml, {
    headers: { "content-type": "application/xml; charset=utf-8" },
  });
}
