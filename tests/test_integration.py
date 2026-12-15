"""PostgreSQL integration and Streamlit page smoke tests for Finlytics."""

import os
import unittest
from pathlib import Path

import psycopg
from streamlit.testing.v1 import AppTest

import database

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted((ROOT / "pages").glob("[1-9]_*.py"))


class DatabaseIntegrationTests(unittest.TestCase):
    def test_required_tables_exist(self):
        expected = {
            "transactions", "income_records", "budgets",
            "financial_goals", "goal_contributions",
        }
        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            rows = conn.execute(
                "SELECT table_name FROM information_schema.tables "
                "WHERE table_schema = 'public'"
            ).fetchall()
        self.assertTrue(expected.issubset({row[0] for row in rows}))

    def test_transaction_insert_read_delete(self):
        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            row = conn.execute(
                """INSERT INTO transactions
                   (date, amount, category, description, payment_method)
                   VALUES (CURRENT_DATE, 123.45, 'CI', 'temporary test', 'UPI')
                   RETURNING transaction_id"""
            ).fetchone()
            conn.commit()
        transaction_id = row[0]
        try:
            records = database.get_all_transactions()
            self.assertTrue(any(record[0] == transaction_id for record in records))
        finally:
            with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
                conn.execute(
                    "DELETE FROM transactions WHERE transaction_id = %s",
                    (transaction_id,),
                )
                conn.commit()


class StreamlitPageSmokeTests(unittest.TestCase):
    def test_all_nine_pages_render_without_uncaught_exceptions(self):
        self.assertEqual(len(PAGES), 9, "Expected nine numbered Streamlit pages.")
        failures = []
        for page in PAGES:
            with self.subTest(page=page.name):
                app = AppTest.from_file(str(page), default_timeout=30).run()
                if app.exception:
                    failures.append(
                        page.name + ": " +
                        "; ".join(str(error.message) for error in app.exception)
                    )
        self.assertFalse(failures, "\\n".join(failures))


if __name__ == "__main__":
    unittest.main()
