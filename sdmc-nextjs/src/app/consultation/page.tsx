import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { SiteShell } from '@/components/layout/SiteShell';
import { getAllServices, getContact, getContent, getFAQs, getPage, getServiceCategories, getSlotPhoto } from '@/config';
import { pageMetadata } from '@/lib/seo/pageMetadata';
import { ConsultationFormFor, ConsultationPage } from '@/modules/consultation';

const KEY = 'consultation.html';

export function generateMetadata(): Metadata {
  const c = getContent();
  const page = getPage(c, KEY);
  return page ? pageMetadata(page, c) : {};
}

export default function Consultation() {
  const c = getContent();
  const page = getPage(c, KEY);
  if (!page) notFound();
  const contact = getContact(c);
  return (
    <SiteShell page={page}>
      <ConsultationPage
        home={c.config.home}
        contact={contact}
        faqs={getFAQs(c)}
        processPhoto={getSlotPhoto(c, 'process')}
        form={<ConsultationFormFor forms={c.config.forms.consultation} contact={contact} categories={getServiceCategories(c)} services={getAllServices(c)} />}
      />
    </SiteShell>
  );
}
