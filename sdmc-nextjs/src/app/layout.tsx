import type { Metadata, Viewport } from 'next';
import type { ReactNode } from 'react';
import { getBrandConfig, getContent, getSeo, getSiteConfig } from '@/config';
import { CSS_BUNDLE, FONT_PRELOADS, FONT_STYLESHEET, STYLESHEETS, cssBundleBuild } from '@/config/assets';
import { robotsFor } from '@/lib/seo/pageMetadata';

// Root layout. M2 adds the static site's <head> asset loading, unchanged:
//   icons → font preloads → fonts.css → the 10 stylesheets in the original cascade order.
// Assets are served from /assets/… (public/assets, synced from sdmc/src/assets), so every
// stylesheet keeps its relative url()s. Page-level metadata (canonical, Open Graph, Twitter) comes
// from each route (src/lib/seo/pageMetadata.ts); these are the defaults. Staging stays
// noindex,nofollow.
export function generateMetadata(): Metadata {
  const content = getContent();
  const seo = getSeo(content);
  const { logo } = getBrandConfig(content);
  // No metadataBase: every metadata URL is already absolute (pageMetadata.ts), and with a
  // metadataBase Next.js rewrites the home canonical https://sdmc.lk/ to https://sdmc.lk.
  return {
    title: seo.homeTitle,
    description: seo.defaultDescription,
    robots: robotsFor({ robots: null, draftOnly: false }, content.env.isProduction),
    icons: {
      icon: [
        { url: `/${logo.icon}`, type: 'image/svg+xml' },
        { url: `/${logo.favicon}`, type: 'image/png', sizes: '32x32' },
      ],
      apple: `/${logo.appleTouchIcon}`,
    },
  };
}

export function generateViewport(): Viewport {
  return { width: 'device-width', initialScale: 1, themeColor: getSeo(getContent()).themeColor };
}

export default function RootLayout({ children }: { children: ReactNode }) {
  const site = getSiteConfig(getContent());
  return (
    <html lang={site.language}>
      <head>
        {FONT_PRELOADS.map((href) => (
          <link key={href} rel="preload" href={href} as="font" type="font/woff2" crossOrigin="" />
        ))}
        {/* Deliberately plain <link> tags (not CSS imports): the original stylesheets are served
            unchanged, at their original URLs, in their original order (docs/nextjs/M2_REPORT.md §3).
            The production static export links the one optimised bundle instead, like the static
            site's production build (M8, decision P-1). */}
        {cssBundleBuild() ? (
          <link rel="stylesheet" href={CSS_BUNDLE} />
        ) : (
          <>
            <link rel="stylesheet" href={FONT_STYLESHEET} />
            {STYLESHEETS.map((href) => (
              <link key={href} rel="stylesheet" href={href} />
            ))}
          </>
        )}
      </head>
      <body>{children}</body>
    </html>
  );
}
