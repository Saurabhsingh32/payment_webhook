import hashlib
import hmac

from app.config import settings


def generate_signature(body: bytes) -> str:
    return hmac.new(
        settings.SECRET_KEY.encode("utf-8"),
        body,
        hashlib.sha256,
    ).hexdigest()


def verify_signature(body: bytes, received_signature: str) -> bool:
    expected_signature = generate_signature(body)

    print("Expected :", expected_signature)
    print("Received :", received_signature)

    return hmac.compare_digest(expected_signature, received_signature)