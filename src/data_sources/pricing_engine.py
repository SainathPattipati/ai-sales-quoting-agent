"""Pricing engine with rules and tiered calculations."""

from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class PricingEngine:
    """Intelligent pricing calculation engine.

    Applies:
    - Volume discounts
    - Customer tier pricing
    - Promotional rules
    - Contract terms
    """

    def __init__(self) -> None:
        """Initialize pricing engine."""
        self.base_prices = {}
        self.discount_tiers = {
            "Bronze": 0.05,
            "Silver": 0.10,
            "Gold": 0.15,
            "Platinum": 0.20,
        }
        self.volume_discounts = {
            100: 0.05,
            500: 0.10,
            1000: 0.15,
            5000: 0.20,
        }
        logger.info("PricingEngine initialized")

    async def calculate_price(
        self,
        product_id: str,
        quantity: int,
        customer_tier: str = "Bronze",
        promotion_code: str = None,
    ) -> Dict[str, float]:
        """Calculate product price with all applicable discounts.

        Args:
            product_id: Product ID.
            quantity: Order quantity.
            customer_tier: Customer tier (affects discounts).
            promotion_code: Optional promotion code.

        Returns:
            Price breakdown with discounts.
        """
        # Get base price
        base_price = await self._get_base_price(product_id)

        # Apply customer tier discount
        tier_discount = self.discount_tiers.get(customer_tier, 0.0)
        tier_discounted_price = base_price * (1 - tier_discount)

        # Apply volume discount
        volume_discount = self._get_volume_discount(quantity)
        volume_discounted_price = tier_discounted_price * (1 - volume_discount)

        # Apply promotion if provided
        promotion_discount = 0.0
        if promotion_code:
            promotion_discount = await self._get_promotion_discount(promotion_code)

        final_price = volume_discounted_price * (1 - promotion_discount)

        return {
            "product_id": product_id,
            "base_price": base_price,
            "quantity": quantity,
            "tier_discount_percent": tier_discount * 100,
            "volume_discount_percent": volume_discount * 100,
            "promotion_discount_percent": promotion_discount * 100,
            "unit_price": final_price,
            "total_price": final_price * quantity,
        }

    async def calculate_batch(
        self,
        items: List[Dict[str, Any]],
        customer_tier: str = "Bronze",
    ) -> List[Dict[str, Any]]:
        """Calculate prices for multiple items.

        Args:
            items: List of items with product_id and quantity.
            customer_tier: Customer tier.

        Returns:
            List of price calculations.
        """
        results = []

        for item in items:
            price = await self.calculate_price(
                product_id=item["product_id"],
                quantity=item["quantity"],
                customer_tier=customer_tier,
            )
            results.append(price)

        total = sum(p["total_price"] for p in results)
        logger.info(
            "batch_pricing_calculated",
            items_count=len(items),
            total_amount=total,
        )

        return results

    def _get_volume_discount(self, quantity: int) -> float:
        """Get volume discount based on quantity.

        Args:
            quantity: Order quantity.

        Returns:
            Discount percentage (0-1).
        """
        discount = 0.0

        for tier_qty, tier_discount in sorted(
            self.volume_discounts.items(), reverse=True
        ):
            if quantity >= tier_qty:
                discount = tier_discount
                break

        return discount

    async def _get_base_price(self, product_id: str) -> float:
        """Get base price for product.

        Args:
            product_id: Product ID.

        Returns:
            Base price.
        """
        # Simulated lookup
        return 100.0 + (hash(product_id) % 200)

    async def _get_promotion_discount(self, promotion_code: str) -> float:
        """Look up promotion discount.

        Args:
            promotion_code: Promotion code.

        Returns:
            Discount percentage (0-1).
        """
        # Simulated promotion lookup
        promotions = {
            "SUMMER20": 0.20,
            "NEWCUST10": 0.10,
            "BULK15": 0.15,
        }

        return promotions.get(promotion_code, 0.0)
