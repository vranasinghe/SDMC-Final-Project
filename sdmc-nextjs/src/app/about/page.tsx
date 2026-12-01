import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import { getConsultants, getContact, getContent, getNavigation, getPage, getServiceCategories, getSiteConfig, getSlotPhoto } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { AboutPage } from '@/modules/about';

const KEY = 'about.html';

export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getPage(c, KEY);
  return page ? pageMetadata(page, c) : {};
}

export default function About() {
  const c = getContent();
  const page = getPage(c, KEY);
  if (!page) notFound();
  return (
    <SiteShell page={page}>
      <AboutPage about={c.config.about} home={c.config.home} categories={getServiceCategories(c)} consultants={getConsultants(c)} photo={getSlotPhoto(c, 'about')} />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={getNavigation(c).cta.href} telephone={getContact(c).telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
