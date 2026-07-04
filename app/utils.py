from app.exceptions import InvalidWebhookException


def extract_payment_event(payload: dict) -> dict:
    """
    Extract required fields from the webhook payload.
    """

    try:

        return {
            "event_id": payload["id"],
            "event_type": payload["event"],
            "payment_id": payload["payload"]["payment"]["entity"]["id"],
        }

    except KeyError as exc:

        raise InvalidWebhookException(
            f"Missing field: {exc}"
        )