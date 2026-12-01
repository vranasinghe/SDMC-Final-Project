# SDMC Backend Integration Plan

**Status:** a plan only. **No backend exists, and none may be built or connected without an approved architecture and scope.** The current site is static and **transmits no personal data** (verified by `tests/interaction_checks.py` and `tests/site_checks.py`).

## 1. Where the frontend stands today

| Piece | State |
|---|---|
| Consultation form | Rendered on Home, Consultation and Contact pages (`src/partials/consultation-form.html`). Validated in the browser (`sdmc.js → consultationForms`) |
| Endpoint | `src/config/forms.json → consultation.endpoint = null`. While it is `null` the form **never** calls `fetch`; a valid submit shows "not been sent" and the phone and e-mail alternatives |
| Without JS | Submit button disabled; the form has no `action`, so nothing can post |
| Build guard | `endpoint` must be `null` or a **same-origin path starting `/api/`**; anything else fails the build |
| Ready code path | `sendToEndpoint()` posts JSON once an endpoint is set (loading state, `aria-busy`, "received — not a confirmed appointment"). **Untested until a backend exists** |

Turning the backend on from the frontend side is a one-line change, `"endpoint": "/api/consultations"`, followed by the steps in §8.

## 2. API contract — `POST /api/consultations`

**Request** (`Content-Type: application/json`, same origin, cookies not required):

```json
{
  "fullName": "string, 2–120 chars, required",
  "email": "string, valid email, ≤160, required",
  "phone": "string, 9–20 chars of digits, spaces, +, (), -; ≥9 digits, required",
  "company": "string ≤120, optional",
  "service": "one of the 11 service slugs from services.json, or \"not-sure\", required",
  "preferredDate": "YYYY-MM-DD, today or later, optional",
  "preferredTime": "\"\" | \"morning\" | \"afternoon\", optional",
  "mode": "\"\" | \"In person\" | \"Telephone\" | \"Online meeting\", optional (subject to availability)",
  "message": "string ≤2000, optional",
  "privacyAcknowledged": true,
  "source": "web"
}
```

**Responses:**

| Status | Body | Frontend behaviour |
|---|---|---|
| `202 Accepted` | `{ "reference": "SDMC-2026-000123" }` | Shows "Thank you. Your request has been received (reference …). This is not a confirmed appointment…"; form resets |
| `400 Bad Request` | `{ "errors": { "email": "…" } }` | Shows a generic failure message today. **TODO:** map `errors` onto the field messages (small `sdmc.js` change) |
| `429 Too Many Requests` | `{ "retryAfter": 60 }` | Generic failure plus phone/e-mail alternatives |
| `5xx` / network | — | "Sorry, your request could not be sent…" plus the alternatives; button re-enabled |

The server **must re-validate everything** (client validation is a convenience only). It must also reject unknown fields and any field resembling the deny-list in `forms.json → deniedFieldNames` (TIN, NIC, bank, password, etc.).

## 3. Security requirements

- **Same-origin only.** Strict CORS with no wildcard. Add `connect-src 'self'` to the CSP (already in SECURITY_BASELINE.md §4).
- **No authentication needed** to submit, but:
  - **Rate limiting** per IP and per e-mail, for example 5 per hour.
  - **Spam controls that respect privacy:** a hidden honeypot field and a minimum fill time checked server-side. Add a privacy-friendly challenge only if spam appears. No third-party trackers.
- **Transport and storage:** HTTPS only (HSTS), parameterised queries, and personal data encrypted at rest by the database or hosting provider. Secrets live in environment variables, never in the repository.
- **Logging:** no request bodies in application logs. Log reference IDs only.
- **Retention:** keep enquiries only as long as the client's approved retention policy allows (to be decided; see CONTENT_APPROVAL.md and the Privacy Policy draft). Provide deletion on request.
- **Legal:** align with Sri Lanka's Personal Data Protection Act obligations. Legal review is required before launch.

## 4. Data model (PostgreSQL)

```sql
CREATE TYPE consultation_status AS ENUM ('new', 'contacted', 'scheduled', 'closed', 'spam');

CREATE TABLE consultation_requests (
  id              BIGSERIAL PRIMARY KEY,
  reference       TEXT UNIQUE NOT NULL,           -- e.g. SDMC-2026-000123
  full_name       TEXT NOT NULL,
  email           TEXT NOT NULL,
  phone           TEXT NOT NULL,
  company         TEXT,
  service_slug    TEXT NOT NULL,                  -- validated against the service catalogue
  preferred_date  DATE,
  preferred_time  TEXT CHECK (preferred_time IN ('morning','afternoon')),
  mode            TEXT,
  message         TEXT,
  privacy_ack_at  TIMESTAMPTZ NOT NULL,
  status          consultation_status NOT NULL DEFAULT 'new',
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE consultation_events (                -- audit trail of status changes / notes
  id          BIGSERIAL PRIMARY KEY,
  request_id  BIGINT REFERENCES consultation_requests(id) ON DELETE CASCADE,
  actor       TEXT NOT NULL,
  action      TEXT NOT NULL,
  note        TEXT,
  created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Content tables for a later CMS: `services`, `service_categories`, `faqs`, `articles` (with `approved`, `reviewed_at`, `tax_year`, `reviewer`) and `industries`. They can be **seeded directly from `sdmc/src/config/*.json`**, which already holds every content field.

## 5. Notifications

- When a request is accepted, send an internal notification to the office address. That is `sandamanna@gmail.com` until `info@sdmc.lk` is verified, configured by an environment variable. The notification carries the reference and a link to the admin record. **Avoid putting full personal details in the e-mail body where possible.**
- Optionally send the client an acknowledgement that clearly says **"request received — not a confirmed appointment"**.
- Use a transactional e-mail provider chosen by the client, with SPF, DKIM and DMARC configured on `sdmc.lk`.

## 6. Administration

- **Authentication:** an admin login for SDMC staff, with strong passwords plus MFA. Sessions use HttpOnly, Secure, SameSite=Strict cookies, and there's CSRF protection on all admin mutations.
- **Features:**
  - **Requests:** list and filter by status and service, change status (with an audit event), add notes, and export or delete for data-subject requests.
  - **Content (later phase):** edit articles with an approval workflow (a draft is never public until approved, the same rule the static build enforces), services, FAQs and industries.
  - **Analytics:** basic counts by service and month, built from the database rather than third-party tracking.

## 7. Migration path to Next.js + TypeScript + PostgreSQL

| Stage | Scope | Notes |
|---|---|---|
| A | API only | Small API service (Next.js route handlers or similar) behind the same domain at `/api/*`; the static site stays as-is, and `forms.json.endpoint` is set to `/api/consultations` |
| B | Admin | Authenticated admin app for requests |
| C | CMS | Move `src/config/*.json` into database tables; static build or Next.js pages read from the API |
| D | Full migration (optional) | Port the static templates to Next.js components, keeping the SDMC CSS (`consen-base.css`, `sdmc-theme.css`, `sdmc-sections.css`) and markup structure so the approved design is unchanged |

Each stage needs separate approval. The visual design and accessibility tests (Playwright suites in `sdmc/tests/`) should be ported and kept green.

## 8. Go-live checklist for connecting the form

1. Approved architecture, hosting, privacy policy, retention policy and legal review.
2. The API is deployed on the same origin. Run contract tests for each status code in §2.
3. Set `forms.json → consultation.endpoint` to `"/api/consultations"`, then rebuild.
4. Implement the per-field mapping of `400` errors in `sdmc.js` (TODO noted in §2).
5. Extend the Playwright tests:
   - a valid submit sends **exactly one** POST to `/api/consultations` with the contract fields
   - no other hosts are contacted
   - errors render correctly
6. Update the CSP (`connect-src 'self'`), the privacy policy, and the form notices. Remove the "Preview" notice text.
7. Monitor spam and rate-limit hits for the first weeks.

## 9. Out of scope (per the brief)

Secure client accounts, tax document uploads, payment processing and tax calculators are **not** part of this plan and need their own security design.
