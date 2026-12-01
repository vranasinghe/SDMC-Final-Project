import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { CtaBand } from '@/components/sections/CtaBand';
import { getAllServices, getConsultants, getContact, getContent, getNavigation, getPage, getServiceCategories, getSiteConfig, getSlotPhoto } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { ConsultationFormFor } from '@/modules/consultation';
import { ContactPage } from '@/modules/contact';

const KEY = 'contact.html';

export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getPage(c, KEY);
  return page ? pageMetadata(page, c) : {};
}

export default function Contact() {
  const c = getContent();
  const page = getPage(c, KEY);
  if (!page) notFound();
  const contact = getContact(c);
  return (
    <SiteShell page={page}>
      <ContactPage
        contact={contact}
        formIntro={c.config.home.form}
        consultants={getConsultants(c)}
        form={<ConsultationFormFor forms={c.config.forms.consultation} contact={contact} categories={getServiceCategories(c)} services={getAllServices(c)} />}
      />
      <CtaBand siteName={getSiteConfig(c).name} ctaHref={getNavigation(c).cta.href} telephone={contact.telephone} photo={getSlotPhoto(c, 'cta')} />
    </SiteShell>
  );
}
