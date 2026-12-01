import { allPages, getContent } from '@/config';
import { sitemapXml } from '@/lib/seo/crawlFiles';

// /sitemap.xml, prerendered at build time: production lists the indexable pages (18 today) in the
// static site's order; staging publishes no sitemap (404), like the static staging build.
export const dynamic = 'force-static';

export function GET(): Response {
  const c = getContent();
  if (!c.env.isProduction) return new Response('Not Found', { status: 404, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  return new Response(sitemapXml(c.config.site.domain, allPages(c)), { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
