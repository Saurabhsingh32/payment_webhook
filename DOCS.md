# API Documentation

---

## POST /webhook/payments

Receives a payment webhook.

Headers

```
Content-Type: application/json

X-Razorpay-Signature
```

Responses

| Code | Description |
|------|-------------|
|200|Webhook processed|
|400|Invalid JSON|
|403|Invalid Signature|
|500|Database Error|

---

## GET /payments/{payment_id}/events

Returns payment history.

Response

```json
[
  {
    "event_type":"payment.authorized",
    "received_at":"2026-07-04T12:00:00"
  }
]
```