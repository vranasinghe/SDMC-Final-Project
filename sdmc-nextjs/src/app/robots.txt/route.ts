import { getContent } from '@/config';
import { robotsTxt } from '@/lib/seo/crawlFiles';

// /robots.txt, prerendered at build time. A route handler instead of the robots.ts convention so
// the file is byte-identical to the static site's (the convention writes "User-Agent").
export const dynamic = 'force-static';

export function GET(): Response {
  const c = getContent();
  return new Response(robotsTxt(c.config.site.domain, c.env.isProduction), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
