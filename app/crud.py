from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.models import PaymentEvent


def get_event_by_event_id(
    db: Session,
    event_id: str,
):
    """
    Returns an event if it already exists.
    Used for idempotency.
    """

    return (
        db.query(PaymentEvent)
        .filter(PaymentEvent.event_id == event_id)
        .first()
    )


def create_payment_event(
    db: Session,
    event_id: str,
    payment_id: str,
    event_type: str,
    payload: dict,
):
    """
    Store a payment webhook event.
    """

    payment_event = PaymentEvent(
        event_id=event_id,
        payment_id=payment_id,
        event_type=event_type,
        payload=payload,
    )

    try:

        db.add(payment_event)

        db.commit()

        db.refresh(payment_event)

        return payment_event

    except SQLAlchemyError:

        db.rollback()

        raise


def get_payment_events(
    db: Session,
    payment_id: str,
):
    """
    Return all events for a payment
    ordered chronologically.
    """

    return (
        db.query(PaymentEvent)
        .filter(
            PaymentEvent.payment_id == payment_id
        )
        .order_by(
            PaymentEvent.received_at.asc()
        )
        .all()
    )


def delete_all_events(
    db: Session,
):
    """
    Helper function used by tests.
    """

    db.query(PaymentEvent).delete()

    db.commit()