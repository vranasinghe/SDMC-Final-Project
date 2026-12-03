# SDMC Security Baseline

**Date:** 2026-11-28 · **Applies to:** the frontend-only phase (no backend)

## 1. Findings in the original template

| # | Severity | Finding | Location | Disposition |
|---|---|---|---|---|
| S1 | **Critical** | 8 forms POST visitor data (name, email, phone, message) to the template author's Formspree endpoint `https://formspree.io/f/myyleorq` | landing-1 (×2), landing-2, index, index-2, index-3, blog-details, service-details | Endpoint never copied into `sdmc/`. Build check fails if the string `formspree` appears in `dist/` |
| S2 | High | `assets/js/ajax-mail.js` shows "Thank you message sent.!" after a POST to `form.action`. That is a false success if the endpoint is wrong. Not loaded by any page, but it ships in the package | assets/js | Not in the asset manifest. Never copied |
| S3 | Medium | contact.html form `action="#" method="POST"` reloads the page and implies the message was sent | contact.html | Replaced by the SDMC form with no action and JS-blocked submission |
| S4 | Medium | Google Maps iframe for New York (a third-party request, and a wrong location) | contact.html | Removed. A verified map link only, after client confirmation |
| S5 | Low | 35 YouTube links (`youtu.be/BS4TUd7FJSg`) opened in VenoBox | landing-2, portfolio… | Removed with the portfolio section and VenoBox |
| S6 | Low | Fake social links (`href="#"`) | all pages | Removed until real profiles are confirmed |
| S7 | Low | Inline `<script>` blocks on every page | all pages | Moved into `sdmc.js` so a strict CSP is possible |
| S8 | Info | Render-blocking third-party font `@import` (Google Fonts), the only external request at runtime | theme-default.css, style.css | Reduced to one `<link>` in Phase 2. **Phase 8: fonts self-hosted; the site now makes no third-party requests at all** |
| S9 | Info | No analytics, tag managers, pixels or chat widgets found | — | None to be added without approval and a privacy notice |

## 2. Rules for the SDMC build

1. **No form transmits personal data** until an approved backend exists. `forms.json.endpoint` is `null`. While it is `null`, `sdmc.js` never calls `fetch`/`XMLHttpRequest`, and the `<form>` has no `action`.
2. **No false success.** The preview message reads approximately: *"Online consultation requests are not yet connected. Your details have not been sent. Please call +94 11 259 1359, +94 77 226 2878 or e-mail sandamanna@gmail.com."* Final wording needs client approval.
3. **No storage of personal data:** no `localStorage`, `sessionStorage`, IndexedDB or cookies for form fields.
4. **No sensitive fields:** the form must not ask for TIN, NIC, tax returns, bank details, passwords or financial statements. The build validates the form config against a deny-list of field names.
5. **No secrets in the repository.** No API keys exist in this phase. `.gitignore` excludes `.env*`.
6. **No third-party requests** (Phase 8). Fonts and icons are self-hosted. The build fails on any `<link>`/`<script>` to another host (canonical/`sdmc.lk` links excepted) and on any CSS `url(http…)`; the test network guards allow only `localhost`/`127.0.0.1`.
7. **Repository stays private** (the template licence does not permit public source distribution). No Git remote has been configured.
8. **The `info@sdmc.lk` address stays inactive** (`contact.json.futureEmail.enabled = false`) until the mailbox is verified.
9. **Deployment only from `sdmc/dist/`.** The original template, docs and sources are never uploaded.

## 3. Consultation form behaviour (frontend phase)

| State | Behaviour |
|---|---|
| Invalid field | Inline error linked with `aria-describedby`. The first invalid field receives focus. An error summary is announced via `role="alert"` |
| Valid + endpoint `null` | Submission blocked. A preview-mode notice is shown in an `aria-live="polite"` region with phone/email links. Field values are kept on screen only |
| Valid + endpoint set (future) | Loading state on the button, POST to the approved endpoint, a success message that reads "request received", never "appointment confirmed" |

### 3.1 Implementation status (Phase 3)

The homepage form (`src/partials/consultation-form.html` + `sdmc.js → consultationForms`) is implemented as follows, and each behaviour is verified by `tests/interaction_checks.py`:

- **No action attribute, and the submit button is disabled in HTML.** Without JavaScript the form cannot post; the call/e-mail alternatives stay visible.
- **With JavaScript and `endpoint: null`:**
  - submitting runs validation with an error summary and `aria-invalid`
  - a valid submit shows "Your request has not been sent…" and moves focus to the phone/e-mail notice
  - **zero non-GET requests and zero Web Storage writes**, both measured
- The future endpoint code path (POST JSON, loading state, "request received — not a confirmed appointment") exists but is **untested**. It can only run once `forms.json.endpoint` is set to a same-origin `/api/` path, which the build enforces.
- The form asks for none of the sensitive fields listed in §2.4, and its hint text warns against sharing them.

## 4. Recommended HTTP headers (for the future host)

```
Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self';
  font-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none';
  form-action 'self'; base-uri 'self'
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

`form-action 'self'` gives defence in depth: even a stray template form could not post to Formspree.

Since Phase 8 the policy needs no external origins: fonts are self-hosted and pages use one same-origin stylesheet. JSON-LD blocks (`type="application/ld+json"`) are data, not script, and are not blocked by `script-src 'self'`.

**Also required on the host (performance, not security):** Brotli or gzip compression for HTML/CSS/JS/SVG/XML/JSON, and long cache lifetimes for `/assets/fonts/` and `/assets/images/`.

## 5. Verification

| Check | Method | When |
|---|---|---|
| No `formspree`, `dreamitsolution`, `example@`, `123-456` in `dist/` | Post-build string scan | Every build |
| No requests outside the allow-list | Playwright network guard | Every smoke-test run |
| Form never sends data with `endpoint: null` | Playwright: submit a valid form, assert zero non-GET requests | Phase 7 / 12 |
| No personal data in Web Storage | Playwright: inspect `localStorage`/`sessionStorage` after submit | Phase 7 / 12 |
