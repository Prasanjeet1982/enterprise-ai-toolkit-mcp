"""
Unit tests for Document Intelligence tools.
"""

from enterprise_ai_mcp.tools import extract_document, summarize_document, analyze_contract


def test_extract_document():
    doc_text = "Headline: Enterprise Security Policy\nAll employees must use MFA."
    res = extract_document(doc_text, filename="policy.txt")
    assert res["char_count"] == len(doc_text)
    assert res["total_chunks"] >= 1
    assert "doc_id" in res


def test_summarize_document():
    doc_text = "Quarterly Financial Overview: Revenue grew by 24% YoY with EBITDA margin reaching 31%."
    res = summarize_document(doc_text, detail_level="high")
    assert "summary" in res
    assert "key_takeaways" in res
    assert res["detail_level"] == "high"


def test_analyze_contract():
    contract_text = "Master Services Agreement between Company A and Provider B for $500,000 USD."
    res = analyze_contract(contract_text)
    assert "risk_score" in res
    assert "parties" in res
    assert "advisory_notice" in res
