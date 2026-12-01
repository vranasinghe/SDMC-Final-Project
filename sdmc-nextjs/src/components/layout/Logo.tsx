import { SiteLink } from '@/components/navigation/SiteLink';
import type { SdmcConfig } from '@/config';

/** partials/logo.html */
export function Logo({ logo }: { logo: SdmcConfig['brand']['logo'] }) {
  return (
    <SiteLink className="sdmc-logo logo" href="/">
      <img src={`/${logo.src}`} alt={`${logo.alt} – home`} width={logo.width} height={logo.height} />
    </SiteLink>
  );
}
