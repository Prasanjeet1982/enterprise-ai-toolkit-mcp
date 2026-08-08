"""
Unit tests for SQL Tools and database security.
"""

from enterprise_ai_mcp.tools import generate_sql, validate_sql, execute_sql, analyze_database_schema


def test_generate_sql():
    res = generate_sql(question="Top 5 customers by account balance")
    assert "sql" in res
    assert res["is_safe"] is True
    assert "SELECT" in res["sql"].upper()


def test_validate_sql_safe():
    res = validate_sql("SELECT * FROM customers WHERE risk_segment = 'LOW' LIMIT 10;")
    assert res["is_safe"] is True


def test_validate_sql_dangerous():
    res = validate_sql("DROP TABLE customers;")
    assert res["is_safe"] is False
    assert "DROP" in res["warnings"][0]


def test_execute_sql():
    res = execute_sql("SELECT customer_id, first_name, email FROM customers LIMIT 3;")
    assert res["success"] is True
    assert res["row_count"] >= 1
    assert "data" in res


def test_analyze_database_schema():
    res = analyze_database_schema()
    assert "tables" in res
    assert "customers" in res["tables"]
    assert "transactions" in res["tables"]
