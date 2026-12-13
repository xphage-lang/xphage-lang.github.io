export const CATEGORIES = [
  "Releases",
  "Engineering",
  "Compiler Internals",
  "Language Design",
  "Ecosystem",
  "Tutorials",
] as const;

export type Category = (typeof CATEGORIES)[number];

export interface Post {
  slug: string;
  title: string;
  date: string;
  author: string;
  excerpt: string;
  category: Category;
  tags: string[];
  cover?: string;
  readingMinutes: number;
  headings: { depth: number; slug: string; text: string }[];
  Content: any;
}

interface Frontmatter {
  title: string;
  date: string;
  author: string;
  excerpt?: string;
  category?: string;
  tags?: string[];
  cover?: string;
}

const modules = import.meta.glob("../content/blog/*.md", { eager: true }) as Record<
  string,
  {
    frontmatter: Frontmatter;
    Content: any;
    rawContent: () => string;
    getHeadings: () => { depth: number; slug: string; text: string }[];
  }
>;

function readingMinutes(raw: string): number {
  const words = raw
    .replace(/```[\s\S]*?```/g, " ")
    .replace(/[#>*_`[\]()!-]/g, " ")
    .split(/\s+/)
    .filter(Boolean).length;
  return Math.max(1, Math.ceil(words / 200));
}

function firstParagraph(raw: string): string {
  const para = raw.split(/\n\s*\n/).find((p) => p.trim() && !p.trim().startsWith("#"));
  return (para ?? "").replace(/\s+/g, " ").replace(/[*_`[\]]/g, "").trim();
}

export const posts: Post[] = Object.entries(modules)
  .map(([path, mod]) => {
    const fm = mod.frontmatter;
    const raw = mod.rawContent();
    const category = (CATEGORIES as readonly string[]).includes(fm.category ?? "")
      ? (fm.category as Category)
      : "Engineering";
    return {
      slug: path.split("/").pop()!.replace(/\.md$/, "").replace(/^\d{4}-\d{2}-\d{2}-/, ""),
      title: fm.title,
      date: String(fm.date).slice(0, 10),
      author: fm.author,
      excerpt: fm.excerpt ?? firstParagraph(raw),
      category,
      tags: fm.tags ?? [],
      cover: fm.cover,
      readingMinutes: readingMinutes(raw),
      headings: mod.getHeadings().filter((h) => h.depth === 2 || h.depth === 3),
      Content: mod.Content,
    };
  })
  .sort((a, b) => b.date.localeCompare(a.date) || b.slug.localeCompare(a.slug));

/** Categories that actually have articles — empty ones are never shown. */
export const activeCategories = CATEGORIES.filter((c) =>
  posts.some((p) => p.category === c),
);

export const categorySlug = (c: string) =>
  c.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

export const formatDate = (iso: string) =>
  new Intl.DateTimeFormat("en-GB", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC",
  }).format(new Date(`${iso}T00:00:00Z`));
