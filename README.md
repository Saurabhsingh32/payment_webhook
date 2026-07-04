# Payment Webhook System

A FastAPI application that receives and stores payment webhook events.

## Features

- FastAPI
- PostgreSQL
- SQLAlchemy
- HMAC SHA256 Verification
- Idempotent Webhooks
- Docker Support
- Swagger UI
- Unit Tests

## Installation

```bash
git clone <repository_url>
cd payment-webhook

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Configure

Copy

```text
.env.example
```

to

```text
.env
```

## Run

```bash
uvicorn app.main:app --reload
```

Swagger

```
http://127.0.0.1:8000/docs
```

Run tests

```bash
pytest
```
