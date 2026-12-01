import type { PhotoRef } from '@/config';

/**
 * partials/photograph.html. Plain <picture>/<img> (not next/image): the WebP variants are
 * already optimised and the srcset/sizes must stay identical. The focal point stays an inline
 * style, as in the original: a class would lose to more specific existing rules and change
 * crops (docs/nextjs/M2_REPORT.md B6). CSP handles the three values in M8.
 */
export function Photograph({ photo }: { photo: PhotoRef }) {
  return (
    // Parity: the static site puts aria-hidden on <picture> for decorative photos. HTML allows
    // no ARIA on <picture> (pre-existing finding R-24, M3_REPORT §7); kept unchanged for parity.
    // eslint-disable-next-line jsx-a11y/aria-unsupported-elements
    <picture className="sdmc-photo" aria-hidden={photo.decorative ? 'true' : undefined}>
      <img
        src={`/${photo.src}`}
        srcSet={photo.sources.map((s) => `/${s.path} ${s.width}w`).join(', ')}
        sizes={photo.sizes}
        alt={photo.alt}
        width={photo.width}
        height={photo.height}
        loading="lazy"
        decoding="async"
        style={{ objectPosition: photo.focal }}
      />
    </picture>
  );
}
