import json
from typing import List

from fastapi import (
    APIRouter,
    Depends,
    Header,
    HTTPException,
    Request,
    status,
)
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.crud import (
    create_payment_event,
    get_event_by_event_id,
    get_payment_events,
)
from app.dependencies import get_db
from app.logger import logger
from app.schemas import (
    PaymentEventResponse,
    WebhookResponse,
)
from app.security import verify_signature
from app.utils import extract_payment_event

router = APIRouter(tags=["Payments"])


@router.post(
    "/webhook/payments",
    response_model=WebhookResponse,
    status_code=status.HTTP_200_OK,
)
async def receive_payment_webhook(
    request: Request,
    db: Session = Depends(get_db),
    x_razorpay_signature: str | None = Header(
        default=None,
        alias="X-Razorpay-Signature",
    ),
):
    """
    Receive and process payment webhook.
    """

    logger.info("Webhook received")

    # Read raw request body
    raw_body = await request.body()

    # ---------------------------
    # Validate Signature
    # ---------------------------

    if not x_razorpay_signature:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Missing signature header.",
        )

    if not verify_signature(
        raw_body,
        x_razorpay_signature,
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid signature.",
        )

    # ---------------------------
    # Parse JSON
    # ---------------------------

    try:
        payload = json.loads(raw_body)

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON payload.",
        )

    # ---------------------------
    # Extract Event Details
    # ---------------------------

    try:
        payment = extract_payment_event(payload)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )

    # ---------------------------
    # Check Duplicate Event
    # ---------------------------

    existing = get_event_by_event_id(
        db,
        payment["event_id"],
    )

    if existing:
        logger.warning(
            "Duplicate event ignored: %s",
            payment["event_id"],
        )

        return WebhookResponse(
            message="Duplicate event ignored."
        )

    # ---------------------------
    # Store Event
    # ---------------------------

    try:

        create_payment_event(
            db=db,
            event_id=payment["event_id"],
            payment_id=payment["payment_id"],
            event_type=payment["event_type"],
            payload=payload,
        )

    except SQLAlchemyError:

        logger.exception("Database error")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error.",
        )

    logger.info("Webhook stored successfully")

    return WebhookResponse(
        message="Webhook processed successfully."
    )


@router.get(
    "/payments/{payment_id}/events",
    response_model=List[PaymentEventResponse],
)
def fetch_payment_events(
    payment_id: str,
    db: Session = Depends(get_db),
):
    """
    Return all events for a payment.
    """

    try:

        events = get_payment_events(
            db,
            payment_id,
        )

        return events

    except SQLAlchemyError:

        logger.exception("Database error")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error.",
        )