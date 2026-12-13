import uuid
from datetime import datetime, timezone
from app.schemas.credit import ConsentArtifact

class ConsentService:
    async def record_consent(
        self,
        user_id: str,
        consent: ConsentArtifact,
        ip_address: str,
        user_agent: str,
    ) -> str:
        consent_log_id = f"cns_{uuid.uuid4().hex[:12]}"
        audit_record = {
            "consent_log_id": consent_log_id,
            "user_id": user_id,
            "purpose": consent.purpose,
            "notice_version": consent.notice_version,
            "consented_at": consent.consented_at.isoformat(),
            "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
            "ip_address": ip_address,
            "user_agent": user_agent,
        }
        # TODO: Insert `audit_record` into an append-only database table
        print(f"[AUDIT_CONSENT] {audit_record}")
        return consent_log_id
