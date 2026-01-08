# SOP Audit Checklist — Template

A simple Standard Operating Procedure audit checklist to ensure the automation is healthy and documented.

## SOP: Lead Capture Automation (Zapier + FastAPI + Sheets)

### 1) Ownership & Access
- ☐ Zap owner identified
- ☐ Google Sheet owner identified
- ☐ Access granted to required collaborators
- ☐ Credentials are not shared in plain text

### 2) Zap Configuration
- ☐ Zap is **Published**
- ☐ Zap is **On**
- ☐ Step 1 (Catch Hook) receiving payload
- ☐ Step 2 (POST) points to correct URL
- ☐ Step 2 uses JSON payload + correct mappings
- ☐ Step 3 writes to correct spreadsheet/worksheet
- ☐ Error handling strategy documented

### 3) API Health
- ☐ `/validate-lead` returns 200 for valid payload
- ☐ Returns clear 4xx for invalid payload (e.g., bad email)
- ☐ Logging is sufficient (request id, timestamps)
- ☐ Rate limiting considered (optional)

### 4) Data Quality
- ☐ Email normalized (lowercase/trim)
- ☐ Phone normalized (digits only / E.164 approach)
- ☐ Source and UTM fields present as expected
- ☐ Dedupe rule defined (email recommended)

### 5) Monitoring
- ☐ Zap History checked
- ☐ Error notifications configured (email/Slack)
- ☐ ngrok inspector used during testing (local)
- ☐ Sheet sanity check (rows arriving)

### 6) Documentation
- ☐ README is current
- ☐ Setup doc is current
- ☐ Runbook is current
- ☐ Demo steps documented
- ☐ Known issues list maintained

**Audit result:** ☐ Pass ☐ Minor issues ☐ Fail  
**Findings / actions:**
- ________________________________________________________
