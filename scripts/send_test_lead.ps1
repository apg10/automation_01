# Send a sample lead into Zapier Catch Hook (Webhooks by Zapier).
# 1) Replace the $hook URL with your Zapier Catch Hook URL (Step 1).
# 2) Run:
#    powershell -ExecutionPolicy Bypass -File .\scripts\send_test_lead.ps1

$hook = "https://hooks.zapier.com/hooks/catch/XXXX/YYYY/"

$rand = Get-Random
$payload = @{
  name         = "Adrian"
  email        = ("adrian+" + $rand + "@test.com")
  phone        = "+61400000000"
  source       = "landing"
  utm_source   = "google"
  utm_medium   = "cpc"
  utm_campaign = "dashdot_demo"
  utm_content  = "ad1"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri $hook -ContentType "application/json" -Body $payload
