from datetime import datetime
from pydantic import BaseModel, Field, field_validator
import re

class ConsentArtifact(BaseModel):
    accepted: bool = Field(..., description="Must be explicitly True")
    notice_version: str = Field(..., examples=["v2.1-2026"])
    purpose: str = Field(default="SOFT_PULL_CREDIT_SCORE")
    consented_at: datetime

    @field_validator("accepted")
    @classmethod
    def must_be_accepted(cls, v: bool) -> bool:
        if not v:
            raise ValueError("Explicit user consent is required to pull a credit report.")
        return v

class CreditPullRequest(BaseModel):
    user_id: str
    full_name: str
    pan_or_tax_id: str = Field(..., min_length=9, max_length=11)
    phone_number: str
    consent: ConsentArtifact

    @field_validator("pan_or_tax_id")
    @classmethod
    def validate_id_format(cls, v: str) -> str:
        cleaned = v.strip().upper()
        if not re.match(r"^[A-Z0-9-]+$", cleaned):
            raise ValueError("Invalid identifier format.")
        return cleaned

class CreditPullResponse(BaseModel):
    request_id: str
    consent_log_id: str
    masked_id: str
    bureau: str
    score: int
    fetched_at: datetime
