"""Pydantic models for quote data."""

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class LineItem(BaseModel):
    """Quote line item."""

    product_id: str
    unit_price: float
    quantity: int
    subtotal: float


class QuoteModel(BaseModel):
    """Quote model."""

    id: str
    customer_id: str
    items: List[LineItem]
    subtotal: float
    discount: float = 0.0
    total: float
    confidence: float = Field(..., ge=0.0, le=1.0)
    requires_review: bool = False
    created_at: datetime
    valid_until: datetime
    notes: Optional[str] = None

    class Config:
        """Model configuration."""

        json_schema_extra = {
            "example": {
                "id": "Q-ACME-001",
                "customer_id": "ACME-001",
                "items": [
                    {
                        "product_id": "PROD-123",
                        "unit_price": 95.0,
                        "quantity": 100,
                        "subtotal": 9500.0,
                    }
                ],
                "subtotal": 9500.0,
                "discount": 950.0,
                "total": 8550.0,
                "confidence": 0.95,
                "requires_review": False,
                "created_at": "2024-02-20T10:30:00Z",
                "valid_until": "2024-03-20T00:00:00Z",
            }
        }
