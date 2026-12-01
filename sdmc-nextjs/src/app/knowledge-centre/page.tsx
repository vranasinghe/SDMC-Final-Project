import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import { getContact, getContent, getNavigation, getPage, getPublishedArticles, getSiteConfig, getSlotPhoto } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { KnowledgeCentre } from '@/modules/knowledge-centre';

const KEY = 'knowledge-centre.html';

export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getPage(c, KEY);
  return page ? pageMetadata(page, c) : {};
}

export default function KnowledgeCentrePage() {
  const c = getContent();
  const page = getPage(c, KEY);
  if (!page) notFound();
  const cta = getNavigation(c).cta;
  return (
    <SiteShell page={page}>
      <KnowledgeCentre heading={c.config.home.knowledge} articles={getPublishedArticles(c)} categories={c.config.articles.categories} emptyState={c.config.articles.emptyState} ctaHref={cta.href} />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={cta.href} telephone={getContact(c).telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
