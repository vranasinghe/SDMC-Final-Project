import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import { getContact, getContent, getIndustries, getNavigation, getPage, getSiteConfig, getSlotPhoto } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { IndustriesPage } from '@/modules/industries';

const KEY = 'industries.html';

export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getPage(c, KEY);
  return page ? pageMetadata(page, c) : {};
}

export default function Industries() {
  const c = getContent();
  const page = getPage(c, KEY);
  if (!page) notFound();
  return (
    <SiteShell page={page}>
      <IndustriesPage intro={c.config.home.industries} industries={getIndustries(c)} photo={getSlotPhoto(c, 'industries')} />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={getNavigation(c).cta.href} telephone={getContact(c).telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
