from app.security import generate_signature

with open(
    "mock_payloads/payment_authorized.json",
    "rb",
) as f:

    print(generate_signature(f.read()))