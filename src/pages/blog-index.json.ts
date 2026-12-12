import { posts } from "../lib/posts";

export const prerender = true;

export function GET() {
  const body = {
    posts: posts.map((p) => ({
      title: p.title,
      slug: p.slug,
      date: p.date,
      author: p.author,
      excerpt: p.excerpt,
      category: p.category,
      tags: p.tags,
      url: `https://xphage-lang.github.io/blog/${p.slug}/`,
    })),
  };
  return new Response(JSON.stringify(body, null, 2), {
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}
