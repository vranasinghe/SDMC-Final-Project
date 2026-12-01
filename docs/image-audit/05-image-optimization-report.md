# Image optimization and performance report

28 unique generated photographs; 106 WebP files including responsive derivatives and the mobile hero crop. Total on-disk WebP size: 6,530,390 bytes. This is the complete library size, not one page download.

Pillow WebP quality 83, method 6; EXIF orientation normalized, RGB colour retained, metadata stripped. Masters remain at native available resolution rather than being artificially upscaled: 1664×936 hero, 1448×1086 activity photographs, 1671×557 page banners. CTA is 1599×533. The generation request asked for approximately 1920×1080 / 1600×1200; the tool returned smaller native images. Useful 480, 768, 1200, 1600 derivatives are created only below native width. Category cards use fewer sizes. The hero mobile crop is 768×576, focused on the right-side subjects.

Only the primary hero has fetchpriority=high; it is not lazy-loaded or separately preloaded. All other photography uses loading=lazy, decoding=async, explicit dimensions and responsive source sets. Content photos have meaningful alternative text; decorative banners/backgrounds have empty alt and are hidden from assistive technology. Existing SVG icon systems are preserved.

## Measured before and after

Existing tests/perf_measure.py: fresh contexts, 375px touch DPR 1 and 1440px desktop, unthrottled local Edge; no production field data or Lighthouse score. These byte counts are decoded response body sizes, not compressed wire traffic. Normal variation applies to LCP. Inherited CSS and unrelated architecture are unchanged; a separate photography stylesheet was added.

Homepage mobile: decoded page bytes 964,794 → 968,666; image bytes 241,120 → 233,571; LCP 148 → 136 ms; CLS 0 → 0.
After, all 21 pages: average decoded bytes 786,824; worst LCP 216 ms; worst CLS 0.

Homepage desktop: decoded page bytes 994,822 → 1,080,634; image bytes 271,148 → 345,539; LCP 140 → 124 ms; CLS 0 → 0.
After, all 21 pages: average decoded bytes 816,247; worst LCP 124 ms; worst CLS 0.001.

Adding realistic photography replaces lightweight branded placeholders, so additional media bytes are an expected cost. No claim is made that richer imagery reduces every page weight. One native category master is 155 KB, triggering the existing 150 KB advisory; cards normally select its smaller 480/768 derivative. Source masters are all below 160 KB. No extra dependencies or third-party hosts were added.

## Actual compressed network measurements

photography_browser_checks.py also records first-viewport transferSize (includes headers), encodedBodySize and decodedBodySize with a fresh DPR 1 browser context, then scrolls to load every visible lazy photo. The untouched pre-change Git revision was extracted to a temporary directory, built without modifications and served briefly on port 8089 for baseline measurements. Baseline revision/path are recorded in baseline-checkout.json; the temporary baseline server was stopped after capture. The figures below are actual before/after compressed wire measurements.

Homepage 375px: network transfer 508,242 → 532,630 bytes; encoded response bodies 495,642 → 520,330; decoded bodies 964,794 → 998,958; image transfer including headers 247,152 → 269,295 bytes.

Homepage 1440px: network transfer 539,170 → 615,206 bytes; encoded response bodies 525,670 → 602,006; decoded bodies 994,822 → 1,080,634; image transfer including headers 278,080 → 351,871 bytes.

Evidence: performance/perf-images-before.json, performance/perf-images-after.json, browser-baseline/report.json and browser-validation/report.json. The earlier existing performance runner uses DPR 1 with touch emulation; wire checks use DPR 1 without touch emulation at 375×900 and 1440×900; the existing performance runner uses 375×812 and 1440×900; the responsive layout sweep uses DPR 2 on phones. Figures from those distinct methods must not be mixed.

Lighthouse was not run; no Lighthouse scores are claimed. Existing browser performance tooling was sufficient for this image implementation.
