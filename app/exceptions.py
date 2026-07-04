class InvalidWebhookException(Exception):
    """
    Raised when webhook payload
    is missing required fields.
    """

    pass


class InvalidSignatureException(Exception):
    """
    Raised when signature
    verification fails.
    """

    pass


class DuplicateWebhookException(Exception):
    """
    Raised when duplicate
    event_id is received.
    """

    pass