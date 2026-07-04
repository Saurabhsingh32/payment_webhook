from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Creates a database session
    and closes it after every request.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()