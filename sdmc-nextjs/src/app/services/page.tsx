import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import { getAllServices, getContact, getContent, getNavigation, getPage, getServiceCategories, getSiteConfig, getSlotPhoto } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { ServicesCatalogue } from '@/modules/services';

const KEY = 'services.html';

export function generateMetadata(): Metadata {
  const page = getPage(getContent(), KEY);
  return page ? pageMetadata(page, getContent()) : {};
}

export default function ServicesPage() {
  const c = getContent();
  const page = getPage(c, KEY);
  if (!page) notFound();
  const contact = getContact(c);
  const cta = getNavigation(c).cta;
  return (
    <SiteShell page={page}>
      <ServicesCatalogue intro={c.config.home.services} categories={getServiceCategories(c)} services={getAllServices(c)} ctaHref={cta.href} />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={cta.href} telephone={contact.telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
