import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { getContact, getContent, getLegalPublication, getPage } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { LegalDraft } from '@/modules/legal';

// DRAFT page: rendered in staging only (see privacy-policy/page.tsx).
const KEY = 'terms.html';

export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getLegalPublication(c).pagesPublished ? getPage(c, KEY) : undefined;
  return page ? pageMetadata(page, c) : {};
}

export default function Terms() {
  const c = getContent();
  if (!getLegalPublication(c).pagesPublished) notFound();
  const page = getPage(c, KEY);
  if (!page) notFound();
  return (
    <SiteShell page={page}>
      <LegalDraft notice={c.config.legal.notice} sections={c.config.legal.terms.sections} contact={getContact(c)} />
    </SiteShell>
  );
}
