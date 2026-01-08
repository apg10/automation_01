# Zapier Setup — Automation_01

This guide documents the exact Zap configuration for the **Lead Validation Pipeline**.

## Goal
Capture a lead payload, validate/normalize it via FastAPI, and write the final result into Google Sheets.

---

## Step 0 — Preconditions
- FastAPI running locally at `http://127.0.0.1:8000`
- ngrok running and exposing port `8000`
- A Google Sheet created with a worksheet named `Leads`

Recommended columns in `Leads`:
- `created_at`, `name`, `email`, `phone`, `source`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `status`, `notes`

---

## Step 1 — Webhooks by Zapier: Catch Hook
**App:** Webhooks by Zapier  
**Event:** Catch Hook

1. Create the step and copy the **Catch Hook URL**.
2. Send a test payload (PowerShell script or curl) to the Catch Hook URL.
3. In Zapier, click **Test trigger** and pick the most recent record.

✅ Expected: Zapier shows fields like `name`, `email`, `phone`, `source`, `utm_*`.

**If a field like `utm_source` is missing:**  
It means your test payload did not include it. Send a new test event including that key, then re-test Step 1.

---

## Step 2 — Webhooks by Zapier: POST
**App:** Webhooks by Zapier  
**Event:** POST

**URL:** `https://<your-ngrok-domain>/validate-lead`  
**Payload Type:** `Json`

### Data mapping (keys must match your API contract)
Map each field from Step 1:

- `name` → Step 1 `Name`
- `email` → Step 1 `Email`
- `phone` → Step 1 `Phone`
- `source` → Step 1 `Source`
- `utm_source` → Step 1 `Utm Source`
- `utm_medium` → Step 1 `Utm Medium`
- `utm_campaign` → Step 1 `Utm Campaign`
- `utm_content` → Step 1 `Utm Content`

**Wrap Request In Array:** No  
**Unflatten:** Yes (ok to leave on)  
**Headers:** optional; usually not needed when Payload Type is JSON

✅ Expected: Test step returns **200 OK** and a JSON response with `status: ok`.

---

## Step 3 — Google Sheets: Create Spreadsheet Row
**App:** Google Sheets  
**Event:** Create Spreadsheet Row  
**Spreadsheet:** `Automation_Leads_demo` (example)  
**Worksheet:** `Leads`

Map:
- `created_at` → (optional) use Zapier built-in timestamp / or leave blank
- `name` → Step 1 Name (or Step 2 normalized.name if you prefer)
- `email` → Step 1 Email (or Step 2 normalized.email)
- `phone` → Step 1 Phone (or Step 2 normalized.phone)
- `source` → Step 1 Source
- `utm_source` → Step 1 Utm Source
- `utm_medium` → Step 1 Utm Medium
- `utm_campaign` → Step 1 Utm Campaign
- `utm_content` → Step 1 Utm Content
- `status` → Step 2 status (optional)
- `notes` → optional

✅ Expected: a new row appears in the sheet after a successful Zap run.

---

## Publish & Turn On
1. Click **Publish** (if the Zap is in Draft).
2. Toggle the Zap to **On**.
3. Send a new test event to the Catch Hook URL.
4. Verify in **Zap History** that the run is Successful.

---

## Troubleshooting
- **Zap History is empty:** Zap may be OFF or not published.
- **422 Unprocessable Entity:** FastAPI validation failed — inspect request body in ngrok.
- **Email validation error:** ensure Zapier is mapping the actual email value, not the label.
