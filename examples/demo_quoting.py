"""Complete demo of AI Sales Quoting Agent."""

import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent.quoting_agent import QuotingAgent


async def main():
    """Run quoting agent demo."""
    print("=== AI Sales Quoting Agent Demo ===\n")

    # Initialize agent
    agent = QuotingAgent(
        model="claude-3-opus",
        confidence_threshold=0.7,
        enable_human_review=True,
    )

    print("Agent initialized with confidence threshold: 0.7\n")

    # Example quote requests
    requests = [
        {
            "customer_id": "ACME-001",
            "product_ids": ["PROD-123", "PROD-456"],
            "quantities": [100, 50],
            "notes": "Need expedited delivery",
        },
        {
            "customer_id": "BETA-002",
            "product_ids": ["PROD-789"],
            "quantities": [1000],
            "notes": None,
        },
        {
            "customer_id": "GAMMA-003",
            "product_ids": ["PROD-123", "PROD-456", "PROD-789", "PROD-012"],
            "quantities": [200, 300, 150, 500],
            "notes": "Large bulk order - please prioritize",
        },
    ]

    print("Processing quote requests...\n")
    print("-" * 70)

    quotes = []
    for i, req in enumerate(requests, 1):
        print(f"\nRequest {i}: {req['customer_id']}")
        print(f"  Products: {len(req['product_ids'])}")
        print(f"  Total Quantity: {sum(req['quantities'])}")

        try:
            quote = await agent.generate_quote(
                customer_id=req["customer_id"],
                product_ids=req["product_ids"],
                quantities=req["quantities"],
                notes=req["notes"],
            )

            quotes.append(quote)

            print(f"  Quote ID: {quote.id}")
            print(f"  Total: ${quote.total:,.2f}")
            print(f"  Confidence: {quote.confidence:.1%}")
            print(
                f"  Status: {'Approved' if not quote.requires_review else 'Requires Review'}"
            )

        except Exception as e:
            print(f"  Error: {e}")

    # Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)

    stats = agent.get_statistics()
    print(f"\nQuotes Generated: {stats['quotes_generated']}")
    print(f"Auto-Approved: {stats['quotes_approved']}")
    print(f"Flagged for Review: {stats['quotes_human_review']}")
    print(
        f"Auto-Approval Rate: {stats['auto_approval_rate']:.1%}"
    )

    total_value = sum(q.total for q in quotes)
    print(f"\nTotal Quote Value: ${total_value:,.2f}")
    print(f"Average Quote Value: ${total_value / len(quotes):,.2f}")

    print("\n✓ Demo complete")


if __name__ == "__main__":
    asyncio.run(main())
