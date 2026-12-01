import type { Metadata } from 'next';
import { SiteShell } from '@/components/layout/SiteShell';
import { NotFoundContent } from '@/components/sections/NotFoundContent';
import { getContent, getPage } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';

// Custom 404 (sdmc/src/pages/404.html) for every unmatched URL, served with HTTP status 404.
// Robots: staging noindex,nofollow; production the page's own "noindex,follow".
const c = getContent();
const page = getPage(c, '404.html');

export const metadata: Metadata = page ? pageMetadata(page, c) : {};

export default function NotFound() {
  if (!page) return <NotFoundContent />;
  return (
    <SiteShell page={page}>
      <NotFoundContent />
    </SiteShell>
  );
}
