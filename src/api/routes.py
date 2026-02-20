"""FastAPI routes for quote handling."""

from typing import Optional, List
import logging
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/quote", tags=["quotes"])


class QuoteItemRequest(BaseModel):
    """Quote item request."""

    product_id: str
    quantity: int


class QuoteRequest(BaseModel):
    """Quote request."""

    customer_id: str
    items: List[QuoteItemRequest]
    notes: Optional[str] = None


class QuoteItemResponse(BaseModel):
    """Quote item response."""

    product_id: str
    unit_price: float
    quantity: int
    subtotal: float


class QuoteResponse(BaseModel):
    """Quote response."""

    quote_id: str
    customer_id: str
    items: List[QuoteItemResponse]
    subtotal: float
    discount: float
    total: float
    confidence: float
    requires_review: bool
    valid_until: str
    created_at: str


@router.post("", response_model=QuoteResponse)
async def request_quote(request: QuoteRequest) -> QuoteResponse:
    """Generate a quote for customer.

    Args:
        request: Quote request with customer and items.

    Returns:
        Generated quote with pricing.
    """
    logger.info(
        f"Quote request received for customer {request.customer_id} "
        f"with {len(request.items)} items"
    )

    # Validate input
    if not request.customer_id:
        raise HTTPException(status_code=400, detail="Customer ID required")

    if not request.items:
        raise HTTPException(status_code=400, detail="At least one item required")

    # Simulated quote generation
    quote = {
        "quote_id": f"Q-{request.customer_id}-12345",
        "customer_id": request.customer_id,
        "items": [
            {
                "product_id": item.product_id,
                "unit_price": 100.0 + (hash(item.product_id) % 50),
                "quantity": item.quantity,
                "subtotal": (100.0 + (hash(item.product_id) % 50)) * item.quantity,
            }
            for item in request.items
        ],
        "subtotal": sum(
            (100.0 + (hash(item.product_id) % 50)) * item.quantity
            for item in request.items
        ),
        "discount": 0.0,
        "total": sum(
            (100.0 + (hash(item.product_id) % 50)) * item.quantity
            for item in request.items
        ),
        "confidence": 0.92,
        "requires_review": False,
        "valid_until": "2024-03-20T00:00:00Z",
        "created_at": "2024-02-20T10:30:00Z",
    }

    # Calculate discount (simplified)
    subtotal = quote["subtotal"]
    if subtotal > 10000:
        quote["discount"] = subtotal * 0.15
    elif subtotal > 5000:
        quote["discount"] = subtotal * 0.10

    quote["total"] = quote["subtotal"] - quote["discount"]

    logger.info(f"Quote generated: {quote['quote_id']}")

    return QuoteResponse(**quote)


@router.get("/{quote_id}", response_model=QuoteResponse)
async def get_quote(quote_id: str) -> QuoteResponse:
    """Retrieve a quote by ID.

    Args:
        quote_id: Quote identifier.

    Returns:
        Quote details.
    """
    logger.info(f"Retrieving quote {quote_id}")

    # Simulated quote retrieval
    quote = {
        "quote_id": quote_id,
        "customer_id": "CUST-001",
        "items": [],
        "subtotal": 5000.0,
        "discount": 500.0,
        "total": 4500.0,
        "confidence": 0.95,
        "requires_review": False,
        "valid_until": "2024-03-20T00:00:00Z",
        "created_at": "2024-02-20T10:30:00Z",
    }

    return QuoteResponse(**quote)


class ReviewRequest(BaseModel):
    """Quote review request."""

    status: str  # approved, rejected, adjusted
    reviewer_id: str
    notes: Optional[str] = None
    adjusted_total: Optional[float] = None


@router.post("/{quote_id}/review")
async def review_quote(
    quote_id: str,
    review: ReviewRequest,
    background_tasks: BackgroundTasks,
) -> Dict[str, str]:
    """Submit review for a quote.

    Args:
        quote_id: Quote ID.
        review: Review details.
        background_tasks: FastAPI background tasks.

    Returns:
        Review acknowledgment.
    """
    logger.info(
        f"Review submitted for quote {quote_id}",
        status=review.status,
        reviewer_id=review.reviewer_id,
    )

    # Add background task for learning
    background_tasks.add_task(
        _update_agent_from_review,
        quote_id=quote_id,
        status=review.status,
    )

    return {
        "status": "received",
        "quote_id": quote_id,
        "review_status": review.status,
    }


async def _update_agent_from_review(quote_id: str, status: str) -> None:
    """Update agent from review feedback.

    Args:
        quote_id: Quote ID.
        status: Review status.
    """
    logger.info(f"Updating agent from review: {quote_id} -> {status}")
    # In practice: send feedback to agent learning loop
