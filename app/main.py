from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.routers.payments import router as payment_router

# Register all SQLAlchemy models
import app.models


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Create database tables on application startup.
    """
    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title="Payment Webhook API",
    description="Minimal webhook system for payment status updates.",
    version="1.0.0",
    lifespan=lifespan,
)

# Register routers
app.include_router(payment_router)


@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Payment Webhook API Running 🚀"
    }


@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "healthy"
    }