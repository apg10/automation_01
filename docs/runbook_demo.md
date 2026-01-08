# Runbook — End-to-End Demo (Automation_01)

Use this runbook to demo the project to a reviewer and quickly troubleshoot.

## Demo objective
Show a lead moving through:
Zapier Catch Hook → FastAPI validation via ngrok → Google Sheets row creation.

---

## 1) Start the API (local)
```bash
python -m uvicorn api.app.main:app --reload --host 127.0.0.1 --port 8000
```

✅ Expected: Uvicorn running and watching for changes.

---

## 2) Start ngrok
```bash
ngrok http 8000
```
Copy the public HTTPS URL.

✅ Expected: ngrok dashboard shows `Forwarding https://... -> http://localhost:8000`.

---

## 3) Verify Zapier Step 2 URL
In Zapier Step 2 (POST), set:
`https://<ngrok-domain>/validate-lead`

⚠️ If you restarted ngrok, your URL changed (unless you have a reserved domain). Update it.

---

## 4) Turn Zap ON
- Publish the Zap if it’s in Draft
- Toggle it to **On**

---

## 5) Send a test lead (script)
Update the `$hook` URL in:
`scripts/send_test_lead.ps1`

Run:
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\send_test_lead.ps1
```

✅ Expected:
- PowerShell returns `status: success` for the Catch Hook request.
- ngrok shows `POST /validate-lead 200`.
- Zap History shows a new **Successful** run.
- Google Sheet receives a new row.

---

## 6) Validation checklist (what to show)
- Open ngrok inspector: show request + response payload
- Open Zap History: show successful run details
- Open Google Sheets: show new row with UTM fields

---

## Common issues & fixes
### A) Catch Hook works but Step 2 fails
- Confirm Step 2 URL matches current ngrok URL
- Confirm Payload Type is `Json`
- Confirm field mapping is using Step 1 values (not empty strings)

### B) 422 Unprocessable Entity (FastAPI)
- Inspect ngrok request body
- Ensure required fields exist and types are correct
- Typical: `email` missing `@`, `phone` not string, missing `utm_*` keys if required

### C) Zap History shows success but sheet is empty
- Step 3 must be **Create Spreadsheet Row** (not Clear Row)
- Ensure the selected spreadsheet & worksheet are correct
- Ensure columns exist and are mapped

---

## Operational notes
- Consider adding a dedupe mechanism (based on `email`) if writing to Sheets repeatedly.
- For production, store secrets in Zapier’s secure fields or use environment variables in the API.
