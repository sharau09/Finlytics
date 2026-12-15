"""CRUD integration tests for every persisted Finlytics module."""

import os
import unittest
from datetime import date
from decimal import Decimal

import psycopg


class DatabaseCrudIntegrationTests(unittest.TestCase):
    def test_transactions_income_budgets_goals_and_contributions_crud(self):
        """Exercise create/read/update/delete against the CI PostgreSQL schema."""
        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            # Transaction CRUD
            transaction = conn.execute(
                """INSERT INTO transactions
                   (date, amount, category, description, payment_method)
                   VALUES (%s, %s, %s, %s, %s)
                   RETURNING transaction_id""",
                (date(2026, 1, 5), Decimal("120.00"), "CI-CRUD",
                 "before update", "UPI"),
            ).fetchone()
            transaction_id = transaction[0]
            conn.execute(
                """UPDATE transactions
                   SET amount = %s, description = %s
                   WHERE transaction_id = %s""",
                (Decimal("150.00"), "after update", transaction_id),
            )
            updated = conn.execute(
                "SELECT amount, description FROM transactions WHERE transaction_id = %s",
                (transaction_id,),
            ).fetchone()
            self.assertEqual(updated, (Decimal("150.00"), "after update"))
            conn.execute("DELETE FROM transactions WHERE transaction_id = %s",
                         (transaction_id,))
            self.assertIsNone(conn.execute(
                "SELECT 1 FROM transactions WHERE transaction_id = %s",
                (transaction_id,),
            ).fetchone())

            # Income CRUD
            income_id = conn.execute(
                """INSERT INTO income_records
                   (income_date, amount, source, description, payment_method)
                   VALUES (%s, %s, %s, %s, %s) RETURNING income_id""",
                (date(2026, 1, 5), Decimal("2500.00"), "CI-CRUD",
                 "before update", "Bank Transfer"),
            ).fetchone()[0]
            conn.execute(
                "UPDATE income_records SET amount = %s WHERE income_id = %s",
                (Decimal("2750.00"), income_id),
            )
            self.assertEqual(conn.execute(
                "SELECT amount FROM income_records WHERE income_id = %s",
                (income_id,),
            ).fetchone()[0], Decimal("2750.00"))
            conn.execute("DELETE FROM income_records WHERE income_id = %s",
                         (income_id,))
            self.assertIsNone(conn.execute(
                "SELECT 1 FROM income_records WHERE income_id = %s",
                (income_id,),
            ).fetchone())

            # Budget CRUD and the application's month/category upsert rule
            month = date(2026, 1, 1)
            budget_id = conn.execute(
                """INSERT INTO budgets (budget_month, category, budget_amount)
                   VALUES (%s, %s, %s) RETURNING budget_id""",
                (month, "CI-CRUD", Decimal("500.00")),
            ).fetchone()[0]
            conn.execute(
                """INSERT INTO budgets (budget_month, category, budget_amount)
                   VALUES (%s, %s, %s)
                   ON CONFLICT (budget_month, category)
                   DO UPDATE SET budget_amount = EXCLUDED.budget_amount""",
                (month, "CI-CRUD", Decimal("650.00")),
            )
            self.assertEqual(conn.execute(
                "SELECT budget_amount FROM budgets WHERE budget_id = %s",
                (budget_id,),
            ).fetchone()[0], Decimal("650.00"))
            conn.execute("DELETE FROM budgets WHERE budget_id = %s", (budget_id,))
            self.assertIsNone(conn.execute(
                "SELECT 1 FROM budgets WHERE budget_id = %s", (budget_id,)
            ).fetchone())

            # Financial goal and contribution CRUD, including FK cascade
            goal_id = conn.execute(
                """INSERT INTO financial_goals (goal_name, target_amount, target_date)
                   VALUES (%s, %s, %s) RETURNING goal_id""",
                ("CI CRUD goal", Decimal("10000.00"), date(2026, 12, 31)),
            ).fetchone()[0]
            contribution_id = conn.execute(
                """INSERT INTO goal_contributions
                   (goal_id, amount, contribution_date, note)
                   VALUES (%s, %s, %s, %s) RETURNING contribution_id""",
                (goal_id, Decimal("500.00"), date(2026, 1, 5), "initial"),
            ).fetchone()[0]
            conn.execute(
                "UPDATE goal_contributions SET amount = %s WHERE contribution_id = %s",
                (Decimal("750.00"), contribution_id),
            )
            self.assertEqual(conn.execute(
                "SELECT amount FROM goal_contributions WHERE contribution_id = %s",
                (contribution_id,),
            ).fetchone()[0], Decimal("750.00"))
            conn.execute(
                "UPDATE financial_goals SET target_amount = %s WHERE goal_id = %s",
                (Decimal("12000.00"), goal_id),
            )
            self.assertEqual(conn.execute(
                "SELECT target_amount FROM financial_goals WHERE goal_id = %s",
                (goal_id,),
            ).fetchone()[0], Decimal("12000.00"))
            conn.execute("DELETE FROM financial_goals WHERE goal_id = %s", (goal_id,))
            self.assertIsNone(conn.execute(
                "SELECT 1 FROM goal_contributions WHERE contribution_id = %s",
                (contribution_id,),
            ).fetchone(), "Deleting a goal should cascade-delete its contributions.")
            self.assertIsNone(conn.execute(
                "SELECT 1 FROM financial_goals WHERE goal_id = %s", (goal_id,)
            ).fetchone())


if __name__ == "__main__":
    unittest.main()
