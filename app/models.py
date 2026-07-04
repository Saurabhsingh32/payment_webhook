from sqlalchemy import Column, Integer, String, DateTime, Index
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from app.database import Base


class PaymentEvent(Base):
    __tablename__ = "payment_events"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    event_id = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    payment_id = Column(
        String(100),
        nullable=False,
        index=True,
    )

    event_type = Column(
        String(100),
        nullable=False,
    )

    payload = Column(
        JSONB,
        nullable=False,
    )

    received_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )


Index(
    "idx_payment_id_received_at",
    PaymentEvent.payment_id,
    PaymentEvent.received_at,
)