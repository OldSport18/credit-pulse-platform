import os
import uuid
from fastapi import FastAPI, Request, HTTPException, Depends
from app.core.crypto import PIIEncryptor, mask_identifier
from app.schemas.credit import CreditPullRequest, CreditPullResponse
from app.services.consent import ConsentService
from app.services.bureau_client import CreditBureauClient

app = FastAPI(title="Credit Bureau Integration Service", version="1.0.0")

def get_encryptor() -> PIIEncryptor:
    key = os.getenv("PII_ENCRYPTION_KEY")
    if not key:
        raise RuntimeError("PII_ENCRYPTION_KEY is not set.")
    return PIIEncryptor(key)

def get_bureau_client() -> CreditBureauClient:
    return CreditBureauClient(
        base_url=os.getenv("BUREAU_API_URL", "https://sandbox.bureau.example"),
        api_key=os.getenv("BUREAU_API_KEY", "sandbox_key"),
    )

@app.post("/api/v1/credit/soft-pull", response_model=CreditPullResponse)
async def request_credit_score(
    payload: CreditPullRequest,
    request: Request,
    encryptor: PIIEncryptor = Depends(get_encryptor),
    bureau: CreditBureauClient = Depends(get_bureau_client),
):
    consent_service = ConsentService()

    # 1. Log verifiable consent BEFORE making any external bureau call
    consent_log_id = await consent_service.record_consent(
        user_id=payload.user_id,
        consent=payload.consent,
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent", "unknown"),
    )

    # 2. Encrypt PII immediately for safe database persistence
    encrypted_tax_id = encryptor.encrypt(payload.pan_or_tax_id)
    encrypted_phone = encryptor.encrypt(payload.phone_number)

    # 3. Call credit bureau API (in-memory plaintext only; never log raw PII)
    try:
        result = await bureau.fetch_soft_pull(
            full_name=payload.full_name,
            tax_id=payload.pan_or_tax_id,
            phone=payload.phone_number,
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Credit bureau upstream error.") from exc

    # 4. Return response with masked PII
    return CreditPullResponse(
        request_id=f"req_{uuid.uuid4().hex[:12]}",
        consent_log_id=consent_log_id,
        masked_id=mask_identifier(payload.pan_or_tax_id),
        bureau=result["bureau"],
        score=result["score"],
        fetched_at=result["fetched_at"],
    )
