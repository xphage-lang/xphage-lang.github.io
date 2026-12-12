export interface Post {
  slug: string;
  title: string;
  date: string;
  author: string;
  Content: any;
}

const modules = import.meta.glob("../content/blog/*.md", { eager: true }) as Record<
  string,
  { frontmatter: { title: string; date: string; author: string }; Content: any }
>;

export const posts: Post[] = Object.entries(modules)
  .map(([path, mod]) => ({
    slug: path.split("/").pop()!.replace(/\.md$/, "").replace(/^\d{4}-\d{2}-\d{2}-/, ""),
    title: mod.frontmatter.title,
    date: String(mod.frontmatter.date).slice(0, 10),
    author: mod.frontmatter.author,
    Content: mod.Content,
  }))
  .sort((a, b) => b.date.localeCompare(a.date));
