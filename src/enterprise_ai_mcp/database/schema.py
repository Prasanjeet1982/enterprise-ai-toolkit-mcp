"""
Database Schema Inspector and Safe SQL Executor.
"""

from typing import Dict, Any, List
from .connection import db_manager
from ..security.guards import SQLGuard, SecurityViolationError


class SchemaAnalyzer:
    @staticmethod
    def get_schema_summary() -> Dict[str, Any]:
        conn = db_manager.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
        tables = [row[0] for row in cursor.fetchall()]

        schema_details: Dict[str, Any] = {}
        total_rows = 0

        for table in tables:
            cursor.execute(f"PRAGMA table_info({table});")
            columns = [{"id": col[0], "name": col[1], "type": col[2], "notnull": bool(col[3])} for col in cursor.fetchall()]

            cursor.execute(f"PRAGMA foreign_key_list({table});")
            fks = [{"table": fk[2], "from": fk[3], "to": fk[4]} for fk in cursor.fetchall()]

            cursor.execute(f"SELECT COUNT(*) FROM {table};")
            row_count = cursor.fetchone()[0]
            total_rows += row_count

            schema_details[table] = {
                "columns": columns,
                "foreign_keys": fks,
                "row_count": row_count,
            }

        conn.close()

        return {
            "tables": schema_details,
            "total_tables": len(tables),
            "total_rows": total_rows,
            "optimization_recommendations": [
                "Ensure composite index on transactions(account_id, transaction_date) for fast filtering",
                "Add foreign key index on accounts(customer_id)",
            ],
        }


class SQLExecutor:
    @staticmethod
    def execute_query(sql: str, allow_write: bool = False) -> Dict[str, Any]:
        validation = SQLGuard.validate_sql(sql, allow_write=allow_write)
        if not validation["is_safe"]:
            raise SecurityViolationError(f"SQL Security violation: {', '.join(validation['warnings'])}")

        conn = db_manager.get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(sql)
            if cursor.description:
                columns = [col[0] for col in cursor.description]
                rows = [dict(zip(columns, row)) for row in cursor.fetchall()]
                conn.close()
                return {
                    "success": True,
                    "sql": sql,
                    "columns": columns,
                    "row_count": len(rows),
                    "data": rows,
                    "risk_level": validation["risk_level"],
                }
            else:
                conn.commit()
                affected = cursor.rowcount
                conn.close()
                return {
                    "success": True,
                    "sql": sql,
                    "affected_rows": affected,
                    "risk_level": validation["risk_level"],
                }
        except Exception as e:
            conn.close()
            return {
                "success": False,
                "sql": sql,
                "error": str(e),
                "risk_level": validation["risk_level"],
            }
