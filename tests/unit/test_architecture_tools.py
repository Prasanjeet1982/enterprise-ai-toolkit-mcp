"""
Unit tests for Architecture tools.
"""

from enterprise_ai_mcp.tools import design_ai_architecture, estimate_ai_solution_cost


def test_design_ai_architecture():
    res = design_ai_architecture(business_problem="Insurance Claim Processing")
    assert "recommended_components" in res
    assert "mermaid_architecture" in res
    assert res["estimated_monthly_cost_usd"] > 0


def test_estimate_ai_solution_cost():
    res = estimate_ai_solution_cost(monthly_documents=100000)
    assert res["total_monthly_cost_usd"] > 0
    assert "cost_breakdown_monthly_usd" in res
