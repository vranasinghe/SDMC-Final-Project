import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { getContent, getPage } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { HomePage } from '@/modules/home';

// Route file stays thin: page metadata from front-matter, content from the home module.
export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getPage(c, 'index.html');
  return page ? pageMetadata(page, c) : {};
}

export default function Home() {
  const page = getPage(getContent(), 'index.html');
  if (!page) notFound();
  return (
    <SiteShell page={page}>
      <HomePage />
    </SiteShell>
  );
}
