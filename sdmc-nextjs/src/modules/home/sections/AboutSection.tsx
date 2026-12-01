import { DecorImage } from '@/components/media/DecorImage';
import { Photograph } from '@/components/media/Photograph';
import { SiteLink } from '@/components/navigation/SiteLink';
import { SectionHeading } from '@/components/sections/SectionHeading';
import type { PhotoRef, SdmcConfig } from '@/config';
import { toRoute } from '@/lib/routing/legacy';

/** 03 · About (template: about-area style-three). Falls back to the template image when no photograph is configured. */
export function AboutSection({ about, photo }: { about: SdmcConfig['home']['about']; photo: PhotoRef | null }) {
  return (
    <section className="about-area style-three" id="about" aria-labelledby="about-title">
      <div className="container">
        <div className="row align-items-center">
          <div className="col-lg-6 col-md-12">
            <div className="dreamit-about-thumb mr-lg-4 wow fadeInLeft" data-wow-delay="0.3s">
              {photo ? <Photograph photo={photo} /> : <DecorImage src="/assets/images/about/about-2.png" width={585} height={531} />}
              <div className="about-shape-thumb1 bounce-animate2" aria-hidden="true">
                <DecorImage src="/assets/images/about/about-badge.svg" width={499} height={254} />
              </div>
              <div className="about-shape-thumb3 bounce-animate4" aria-hidden="true">
                <DecorImage src="/assets/images/about/about-shape4.png" width={101} height={100} />
              </div>
            </div>
          </div>
          <div className="col-lg-6 col-md-12 wow fadeInRight" data-wow-delay="0.3s">
            <SectionHeading eyebrow={about.eyebrow} lead={about.headingLead} highlight={about.headingHighlight} id="about-title">
              {about.paragraphs.map((p) => <p className="about-text1" key={p}>{p}</p>)}
            </SectionHeading>
            <div className="dreamit-icon-box">
              <div className="dreamit-icon-list">
                <ul>
                  {about.points.map((p) => <li key={p}><i className="bi bi-arrow-right-circle" aria-hidden="true"></i>{' '}<span>{p}</span></li>)}
                </ul>
              </div>
            </div>
            <div className="sdmc-section-actions">
              <SiteLink className="sdmc-btn" href={toRoute(about.cta.href)}>{`${about.cta.label} `}<i className="bi bi-arrow-right" aria-hidden="true"></i></SiteLink>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
