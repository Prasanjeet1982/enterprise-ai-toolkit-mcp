"""
SQLite Database Connection and Synthetic BFSI Database Seeder.
"""

import sqlite3
from typing import Dict, Any, List
from ..config import settings
from ..observability import logger


class DatabaseManager:
    def __init__(self, db_path: str = "./bfsi_demo.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        """Creates sample enterprise BFSI database with customers, accounts, loans, and transactions."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                risk_segment TEXT DEFAULT 'LOW',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                account_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                account_type TEXT NOT NULL,
                balance REAL DEFAULT 0.0,
                status TEXT DEFAULT 'ACTIVE',
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                account_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                transaction_type TEXT NOT NULL,
                merchant TEXT,
                status TEXT DEFAULT 'COMPLETED',
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_id) REFERENCES accounts(account_id)
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS loans (
                loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                principal_amount REAL NOT NULL,
                interest_rate REAL NOT NULL,
                status TEXT DEFAULT 'CURRENT',
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );
        """)

        # Seed data if empty
        cursor.execute("SELECT COUNT(*) FROM customers;")
        if cursor.fetchone()[0] == 0:
            cursor.executemany("""
                INSERT INTO customers (first_name, last_name, email, risk_segment) VALUES (?, ?, ?, ?);
            """, [
                ("Alice", "Smith", "alice.smith@acme.com", "LOW"),
                ("Bob", "Johnson", "bob.j@fintech.io", "MEDIUM"),
                ("Carol", "Williams", "carol.w@globalcorp.org", "LOW"),
                ("David", "Brown", "david.b@enterprise.com", "HIGH"),
                ("Eve", "Davis", "eve.d@techpartners.net", "LOW"),
            ])

            cursor.executemany("""
                INSERT INTO accounts (customer_id, account_type, balance) VALUES (?, ?, ?);
            """, [
                (1, "CHECKING", 15420.50),
                (1, "SAVINGS", 85000.00),
                (2, "CHECKING", 3200.75),
                (3, "CHECKING", 450000.00),
                (4, "COMMERCIAL", 1250000.00),
                (5, "SAVINGS", 98000.00),
            ])

            cursor.executemany("""
                INSERT INTO transactions (account_id, amount, transaction_type, merchant) VALUES (?, ?, ?, ?);
            """, [
                (1, 1500.00, "DEPOSIT", "Payroll Direct Deposit"),
                (1, -85.50, "DEBIT", "Cloud Hosting LLC"),
                (3, 10000.00, "WIRE_IN", "Venture Capital Partner"),
                (4, -125000.00, "WIRE_OUT", "Supplier Payment Inc"),
                (5, 500000.00, "DEPOSIT", "Commercial Loan Disbursal"),
            ])

            cursor.executemany("""
                INSERT INTO loans (customer_id, principal_amount, interest_rate) VALUES (?, ?, ?);
            """, [
                (1, 250000.00, 0.045),
                (4, 1000000.00, 0.055),
            ])

        conn.commit()
        conn.close()

    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn


db_manager = DatabaseManager()
