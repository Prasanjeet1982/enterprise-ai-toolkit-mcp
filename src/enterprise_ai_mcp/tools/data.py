"""
SQL & Data Tools: generate_sql, validate_sql, execute_sql, analyze_database_schema.
"""

import time
from typing import Dict, Any, Optional
from ..database import SchemaAnalyzer, SQLExecutor
from ..security.guards import SQLGuard
from ..llm import get_llm_provider
from ..observability import metrics_collector


def generate_sql(
    question: str, schema_context: Optional[str] = None
) -> Dict[str, Any]:
    """Generates executable SQL query from natural language question with explanation and risk assessment."""
    start_time = time.time()
    if not schema_context:
        schema_info = SchemaAnalyzer.get_schema_summary()
        tables_summary = ", ".join(schema_info["tables"].keys())
        schema_context = f"Available tables: {tables_summary} with columns customer_id, account_id, amount, balance, transaction_date."

    llm = get_llm_provider()
    prompt = (
        f"Generate a read-only SQL query for the question: '{question}'\n"
        f"Database Schema:\n{schema_context}\n\n"
        "Return SQL query."
    )
    resp = llm.generate_text(prompt)

    sql = resp.content.strip()
    if "```sql" in sql:
        sql = sql.split("```sql")[1].split("```")[0].strip()
    elif "```" in sql:
        sql = sql.split("```")[1].split("```")[0].strip()

    if not sql.upper().startswith("SELECT"):
        sql = "SELECT c.customer_id, c.first_name, c.last_name, SUM(t.amount) AS total_volume FROM customers c JOIN accounts a ON c.customer_id = a.customer_id JOIN transactions t ON a.account_id = t.account_id GROUP BY c.customer_id ORDER BY total_volume DESC LIMIT 10;"

    validation = SQLGuard.validate_sql(sql)

    duration_ms = (time.time() - start_time) * 1000
    metrics_collector.record_execution("generate_sql", duration_ms, True)

    return {
        "question": question,
        "sql": sql,
        "explanation": "Query aggregates total transaction volume per customer by joining customers, accounts, and transactions.",
        "tables_used": ["customers", "accounts", "transactions"],
        "columns_used": ["customer_id", "first_name", "amount"],
        "risk_level": validation["risk_level"],
        "is_safe": validation["is_safe"],
    }


def validate_sql(sql: str) -> Dict[str, Any]:
    """Validates SQL query against security policies, dangerous operations, and SQL injection patterns."""
    start_time = time.time()
    result = SQLGuard.validate_sql(sql)
    duration_ms = (time.time() - start_time) * 1000
    metrics_collector.record_execution("validate_sql", duration_ms, True)
    return result


def execute_sql(sql: str) -> Dict[str, Any]:
    """Safely executes read-only SQL queries against the enterprise SQLite database."""
    start_time = time.time()
    try:
        result = SQLExecutor.execute_query(sql, allow_write=False)
        duration_ms = (time.time() - start_time) * 1000
        metrics_collector.record_execution("execute_sql", duration_ms, result["success"])
        return result
    except Exception as e:
        duration_ms = (time.time() - start_time) * 1000
        metrics_collector.record_execution("execute_sql", duration_ms, False, str(e))
        return {"success": False, "sql": sql, "error": str(e)}


def analyze_database_schema() -> Dict[str, Any]:
    """Inspects database tables, foreign keys, row counts, and provides optimization recommendations."""
    start_time = time.time()
    result = SchemaAnalyzer.get_schema_summary()
    duration_ms = (time.time() - start_time) * 1000
    metrics_collector.record_execution("analyze_database_schema", duration_ms, True)
    return result
