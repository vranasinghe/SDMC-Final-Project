import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import { getArticleBySlug, getContact, getContent, getNavigation, getPublishedArticles, getSiteConfig, getSlotPhoto, resolveArticlePage } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { ArticleDetail } from '@/modules/knowledge-centre';

// Approved articles only (validation rejects unapproved ones). Test fixtures exist only in staging
// fixture builds (SDMC_FIXTURES=1, refused in production). Today: 0 articles → 0 pages.
export const dynamicParams = false;

/** Static export only (decision D-1, option B): Next.js refuses a dynamic route that generates no
 *  page, so with 0 articles one placeholder is generated (it renders the 404 page) and
 *  scripts/build-export.ts deletes it from out/. Server builds never generate it. */
export const EXPORT_PLACEHOLDER_SLUG = '__no-articles__';

export function generateStaticParams(): Array<{ slug: string }> {
  const slugs = getPublishedArticles(getContent()).map((a) => ({ slug: a.slug }));
  return slugs.length === 0 && process.env.SDMC_OUTPUT === 'export' ? [{ slug: EXPORT_PLACEHOLDER_SLUG }] : slugs;
}

type Params = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const c = getContent();
  const article = getArticleBySlug(c, (await params).slug);
  return article ? pageMetadata(resolveArticlePage(c, article), c) : {};
}

export default async function ArticlePage({ params }: Params) {
  const c = getContent();
  const article = getArticleBySlug(c, (await params).slug);
  if (!article) notFound();
  const cta = getNavigation(c).cta;
  const contact = getContact(c);
  return (
    <SiteShell page={resolveArticlePage(c, article)}>
      <ArticleDetail article={article} contact={contact} cta={{ label: cta.label, href: cta.href }} />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={cta.href} telephone={contact.telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
