# Automation_01 — Lead Validation Pipeline (Zapier → FastAPI → Google Sheets)

A small, production-style automation demo that captures a lead via **Zapier Catch Hook**, validates/normalizes it via a **FastAPI** endpoint (exposed with **ngrok**), and writes the final payload into **Google Sheets**.

## What this shows
- Building an end-to-end automation flow in Zapier (trigger → HTTP validation → storage).
- Clean payload contracts between systems (JSON in/out).
- Repeatable testing using a simple PowerShell script.
- Documentation-first approach (setup + runbook + audit templates).

## Architecture
1. **Zapier Step 1 — Webhooks: Catch Hook**  
   Receives lead payload (name/email/phone/source + UTM fields).
2. **Zapier Step 2 — Webhooks: POST** → `POST /validate-lead`  
   Sends the Step 1 payload to FastAPI via an ngrok public URL.
3. **Zapier Step 3 — Google Sheets: Create Spreadsheet Row**  
   Writes the validated payload to the `Leads` worksheet.

## Payload contract
**Input (from Zapier Step 2):**
```json
{
  "name": "Adrian",
  "email": "adrian@test.com",
  "phone": "+61400000000",
  "source": "landing",
  "utm_source": "google",
  "utm_medium": "cpc",
  "utm_campaign": "dashdot_demo",
  "utm_content": "ad1"
}
```

**Output (FastAPI response):**
```json
{
  "status": "ok",
  "dedupe_key": "adrian@test.com",
  "normalized": {
    "name": "Adrian",
    "email": "adrian@test.com",
    "phone": "61400000000",
    "source": "landing",
    "utm_source": "google",
    "utm_medium": "cpc",
    "utm_campaign": "dashdot_demo",
    "utm_content": "ad1"
  }
}
```

## Quickstart (local)
### 1) Create and activate virtualenv
```bash
python -m venv venv
# Windows (PowerShell)
./venv/Scripts/Activate.ps1
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Run API
```bash
python -m uvicorn api.app.main:app --reload --host 127.0.0.1 --port 8000
```

### 4) Expose with ngrok
```bash
ngrok http 8000
```
Copy the generated HTTPS URL and use it in Zapier Step 2 as:
`https://<your-ngrok-domain>/validate-lead`

## End-to-end test
1. Turn your Zap **ON** (and Publish if required).
2. Update the hook URL in `scripts/send_test_lead.ps1`.
3. Run:
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\send_test_lead.ps1
```
4. Confirm:
- ngrok inspector shows `POST /validate-lead 200`
- Zap History shows **Successful**
- Google Sheet has a new row

## Documentation
- `docs/zapier_setup.md` — step-by-step Zap configuration.
- `docs/runbook_demo.md` — how to demo + troubleshooting checklist.
- `docs/GA4_Tracking_Audit.md` — GA4 tracking validation checklist (template).
- `docs/SOP_Audit_Checklist.md` — SOP-style checklist for audits.
- `docs/Weekly_Summary_Template.md` — weekly summary template for reporting.

## Notes on secrets & safety
- Do not commit `venv/`, local `.env`, or personal tokens.
- ngrok URLs change unless you use a reserved domain.

---
**Author:** Adrian Posada  
