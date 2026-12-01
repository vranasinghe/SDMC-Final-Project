import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import {
  getAllServices, getContact, getContent, getNavigation, getRelatedServices, getServiceBySlug, getServiceCategories,
  getSiteConfig, getSlotPhoto, resolveServicePage,
} from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { ServiceDetail } from '@/modules/services';

// One route for all 11 service pages (static generation). Unknown slugs are never generated and
// return 404 (dynamicParams = false), with notFound() as a second guard.
export const dynamicParams = false;

export function generateStaticParams(): Array<{ slug: string }> {
  return getAllServices(getContent()).map((s) => ({ slug: s.slug }));
}

type Params = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const c = getContent();
  const service = getServiceBySlug(c, (await params).slug);
  return service ? pageMetadata(resolveServicePage(c, service), c) : {};
}

export default async function ServicePage({ params }: Params) {
  const c = getContent();
  const service = getServiceBySlug(c, (await params).slug);
  const category = service && getServiceCategories(c).find((x) => x.id === service.categoryId);
  if (!service || !category) notFound();
  const contact = getContact(c);
  const cta = getNavigation(c).cta;
  return (
    <SiteShell page={resolveServicePage(c, service)}>
      <ServiceDetail
        service={service}
        category={category}
        categories={getServiceCategories(c)}
        services={getAllServices(c)}
        related={getRelatedServices(c, service.slug)}
        process={c.config.home.process}
        contact={contact}
        cta={{ label: cta.label, href: cta.href }}
      />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={cta.href} telephone={contact.telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
