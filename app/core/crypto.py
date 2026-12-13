import base64
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class PIIEncryptor:
    def __init__(self, key_b64: str):
        # 32 bytes (256-bit) key loaded from KMS or environment variable
        self.key = base64.b64decode(key_b64)
        if len(self.key) != 32:
            raise ValueError("PII_ENCRYPTION_KEY must be a base64-encoded 32-byte key.")
        self.aesgcm = AESGCM(self.key)

    def encrypt(self, plaintext: str) -> str:
        nonce = os.urandom(12)  # Unique 96-bit nonce per encryption
        ciphertext = self.aesgcm.encrypt(nonce, plaintext.encode("utf-8"), None)
        return base64.b64encode(nonce + ciphertext).decode("utf-8")

    def decrypt(self, token_b64: str) -> str:
        raw = base64.b64decode(token_b64)
        nonce, ciphertext = raw[:12], raw[12:]
        return self.aesgcm.decrypt(nonce, ciphertext, None).decode("utf-8")

def mask_identifier(value: str, visible_chars: int = 4) -> str:
    """Masks PAN/SSN for safe logging and UI responses (e.g., ******123F)."""
    if len(value) <= visible_chars:
        return "*" * len(value)
    return ("*" * (len(value) - visible_chars)) + value[-visible_chars:]
