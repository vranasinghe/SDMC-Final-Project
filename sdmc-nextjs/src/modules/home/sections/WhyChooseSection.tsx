import { DecorImage } from '@/components/media/DecorImage';
import { Photograph } from '@/components/media/Photograph';
import { SiteLink } from '@/components/navigation/SiteLink';
import { SectionHeading } from '@/components/sections/SectionHeading';
import type { PhotoRef, SdmcConfig } from '@/config';
import { toRoute } from '@/lib/routing/legacy';

/** 05 · Why choose SDMC (template: why-choose-us-area). */
export function WhyChooseSection({ why, photo }: { why: SdmcConfig['home']['whyChoose']; photo: PhotoRef | null }) {
  return (
    <section className="why-choose-us-area" aria-labelledby="why-title">
      <div className="container">
        <div className="row align-items-center">
          <div className="col-lg-6 wow fadeInLeft" data-wow-delay="0.3s">
            <SectionHeading eyebrow={why.eyebrow} lead={why.headingLead} highlight={why.headingHighlight} id="why-title">
              <p className="choose-text1">{why.text}</p>
            </SectionHeading>
            <ul className="sdmc-commitments">
              {why.items.map((item) => (
                <li key={item.title}>
                  <i className="bi bi-check2-circle" aria-hidden="true"></i>
                  <div><h3>{item.title}</h3><p>{item.text}</p></div>
                </li>
              ))}
            </ul>
            <div className="sdmc-section-actions">
              <SiteLink className="sdmc-btn" href={toRoute(why.cta.href)}>{`${why.cta.label} `}<i className="bi bi-arrow-right" aria-hidden="true"></i></SiteLink>
            </div>
          </div>
          <div className="col-lg-6 col-md-12 wow fadeInRight" data-wow-delay="0.3s">
            <div className="why-choose-us-thumb">
              {photo ? <Photograph photo={photo} /> : <DecorImage src="/assets/images/resource/why-choose.png" width={570} height={605} />}
              <div className="why-choose-us-image" aria-hidden="true">
                <div className="why-choose-us-shape-thumb bounce-animate"><DecorImage src="/assets/images/resource/all-shape2.png" width={111} height={111} /></div>
                <div className="why-choose-us-shape-thumb3 bounce-animate2"><DecorImage src="/assets/images/resource/case-shape2.png" width={476} height={213} /></div>
                <div className="why-choose-us-shape-thumb4"><DecorImage src="/assets/images/about/about-shape4.png" width={101} height={100} /></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
