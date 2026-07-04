import hashlib
import hmac
import json

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

SECRET = "test_secret"


def generate_signature(body: bytes):
    return hmac.new(
        SECRET.encode(),
        body,
        hashlib.sha256,
    ).hexdigest()


def test_invalid_signature():

    payload = {
        "event": "payment.authorized",
        "id": "evt100",
        "payload": {
            "payment": {
                "entity": {
                    "id": "pay100"
                }
            }
        }
    }

    response = client.post(
        "/webhook/payments",
        headers={
            "X-Razorpay-Signature": "wrong_signature"
        },
        json=payload,
    )

    assert response.status_code == 403


def test_missing_signature():

    payload = {
        "event": "payment.authorized",
        "id": "evt100",
        "payload": {
            "payment": {
                "entity": {
                    "id": "pay100"
                }
            }
        }
    }

    response = client.post(
        "/webhook/payments",
        json=payload,
    )

    assert response.status_code == 403

def test_invalid_json():

    response = client.post(
        "/webhook/payments",
        data="abcd",
        headers={
            "Content-Type": "application/json",
            "X-Razorpay-Signature": "abcd"
        }
    )

    assert response.status_code == 403 or response.status_code == 400

def test_get_unknown_payment():

    response = client.get(
        "/payments/unknown/events"
    )

    assert response.status_code == 200

    assert response.json() == []