"""Tests for quoting agent."""

import pytest
import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent.quoting_agent import QuotingAgent


@pytest.fixture
async def agent():
    """Create agent for testing."""
    return QuotingAgent(
        confidence_threshold=0.7,
        enable_human_review=True,
    )


@pytest.mark.asyncio
async def test_agent_initialization():
    """Test agent initialization."""
    agent = QuotingAgent(
        confidence_threshold=0.75,
        enable_human_review=False,
    )

    assert agent.confidence_threshold == 0.75
    assert agent.enable_human_review == False
    assert agent.quotes_generated == 0


@pytest.mark.asyncio
async def test_quote_generation():
    """Test quote generation."""
    agent = QuotingAgent()

    quote = await agent.generate_quote(
        customer_id="TEST-001",
        product_ids=["PROD-001", "PROD-002"],
        quantities=[100, 50],
    )

    assert quote.customer_id == "TEST-001"
    assert len(quote.product_ids) == 2
    assert quote.total > 0
    assert 0 <= quote.confidence <= 1
    assert agent.quotes_generated == 1


@pytest.mark.asyncio
async def test_quote_confidence_scoring():
    """Test confidence score calculation."""
    agent = QuotingAgent()

    quote = await agent.generate_quote(
        customer_id="NEW-CUST-001",  # New customer
        product_ids=["PROD-001"],
        quantities=[100000],  # Very large order
    )

    # New customer + large order = lower confidence
    assert quote.confidence < 0.9


@pytest.mark.asyncio
async def test_human_review_workflow():
    """Test human review flagging."""
    agent = QuotingAgent(
        confidence_threshold=0.9,  # High threshold
        enable_human_review=True,
    )

    quote = await agent.generate_quote(
        customer_id="TEST-002",
        product_ids=["PROD-001"],
        quantities=[10],  # Small order
    )

    # With high threshold, many quotes should be flagged
    # (actual behavior depends on confidence calculation)
    assert hasattr(quote, "requires_review")


@pytest.mark.asyncio
async def test_batch_quote_generation():
    """Test generating multiple quotes."""
    agent = QuotingAgent()

    for i in range(3):
        quote = await agent.generate_quote(
            customer_id=f"BATCH-{i:03d}",
            product_ids=["PROD-001"],
            quantities=[100],
        )
        assert quote is not None

    stats = agent.get_statistics()
    assert stats["quotes_generated"] == 3


def test_agent_statistics():
    """Test agent statistics."""
    agent = QuotingAgent()

    stats = agent.get_statistics()

    assert "quotes_generated" in stats
    assert "quotes_approved" in stats
    assert "quotes_human_review" in stats
    assert stats["quotes_generated"] == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
