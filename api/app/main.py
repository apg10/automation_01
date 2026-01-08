from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime, timezone
import re
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Lead Validator API", version="1.0.0")


class LeadIn(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None
    source: str | None = "landing"
    utm_source: str | None = ""
    utm_medium: str | None = ""
    utm_campaign: str | None = ""
    utm_content: str | None = ""

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str):
        v = v.strip()
        if len(v) < 2:
            raise ValueError("name too short")
        return v

    @field_validator("phone")
    @classmethod
    def normalize_phone(cls, v: str | None):
        if not v:
            return None
        digits = re.sub(r"\D+", "", v)
        return digits if digits else None


@app.get("/health")
def health():
    return {"status": "ok", "time_utc": datetime.now(timezone.utc).isoformat()}


@app.post("/validate-lead")
def validate_lead(payload: LeadIn):
    normalized = payload.model_dump()
    normalized["email"] = normalized["email"].strip().lower()
    normalized["created_at_utc"] = datetime.now(timezone.utc).isoformat()

    dedupe_key = normalized["email"]  # simple y efectivo para demo

    return {
        "status": "ok",
        "dedupe_key": dedupe_key,
        "normalized": normalized
    }
