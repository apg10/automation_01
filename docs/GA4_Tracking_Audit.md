# GA4 Tracking Audit — Template

Use this checklist to audit GA4 tagging, events, and attribution for a landing page + lead capture flow.

## 1) Context
- **Property / Stream name:** ______________________
- **Website / Landing:** ___________________________
- **Date audited:** ________________________________
- **Audited by:** _________________________________
- **Environments:** ☐ Prod ☐ Staging ☐ Local

## 2) UTM Attribution
Validate that UTM params are captured and preserved end-to-end.

- ☐ `utm_source` captured correctly
- ☐ `utm_medium` captured correctly
- ☐ `utm_campaign` captured correctly
- ☐ `utm_content` captured correctly (if used)
- ☐ UTM values persist through form submit / redirect
- ☐ UTM values stored in lead record (Sheets/CRM)

**Notes / findings:**
- ________________________________________________________

## 3) GA4 Configuration
- ☐ GA4 tag is present on landing page
- ☐ Correct Measurement ID is used
- ☐ DebugView works (events appear in real time)
- ☐ Consent mode configured (if required)

## 4) Event Tracking (recommended)
Define the minimum event set for lead-gen pages.

- Page view:
  - ☐ `page_view` fires on load
- CTA interactions:
  - ☐ `cta_click` (or equivalent) fires on key button clicks
- Form:
  - ☐ `form_start`
  - ☐ `form_submit`
  - ☐ `form_error` (optional)
  - ☐ `lead_submitted` (preferred final event)

For each event:
- ☐ Event name follows naming convention
- ☐ Params included (e.g., `form_id`, `source`, `utm_campaign`)
- ☐ No PII is sent to GA4 (email/phone must NOT be sent)

## 5) QA Evidence
Attach screenshots or links to:
- ☐ GTM preview / tag assistant output
- ☐ GA4 DebugView events
- ☐ Network request samples (payloads redacted)

**Evidence links:**
- ________________________________________________________

## 6) Summary & Actions
- **Overall status:** ☐ Pass ☐ Needs fixes ☐ Blocked
- **High priority fixes:**
  1) _________________________________________________
  2) _________________________________________________
- **Owner / due date:**
  - Owner: ____________________  Due: ________________
