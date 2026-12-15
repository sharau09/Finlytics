"""PostgreSQL connection helpers for Finlytics.

Configuration is read from DATABASE_URL or Streamlit secrets. No credentials
are hard-coded in the source code.
"""

from __future__ import annotations

import os
from typing import Any

import psycopg


def _streamlit_database_settings() -> dict[str, Any]:
    """Read optional [database] settings from .streamlit/secrets.toml."""
    try:
        import streamlit as st
        settings = st.secrets.get("database", {})
        return dict(settings) if settings else {}
    except Exception:
        return {}


def get_connection() -> psycopg.Connection:
    """Open a PostgreSQL connection using environment or Streamlit secrets."""
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        return psycopg.connect(database_url)

    settings = _streamlit_database_settings()
    env_map = {
        "dbname": "PGDATABASE", "user": "PGUSER", "password": "PGPASSWORD",
        "host": "PGHOST", "port": "PGPORT", "sslmode": "PGSSLMODE",
    }
    params: dict[str, Any] = {}
    for key, env_key in env_map.items():
        value = os.getenv(env_key) or settings.get(key)
        if value not in (None, ""):
            params[key] = value

    if not params.get("dbname") or not params.get("user"):
        raise RuntimeError(
            "Database configuration is missing. Set DATABASE_URL, or provide "
            "PGDATABASE and PGUSER (plus password/host as required), or add a "
            "[database] section to .streamlit/secrets.toml. See README.md."
        )
    return psycopg.connect(**params)


def get_all_transactions() -> list[tuple]:
    """Return all expense transactions ordered by transaction ID."""
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT transaction_id, date, amount, category,
                       description, payment_method
                FROM transactions
                ORDER BY transaction_id;
                """
            )
            return cursor.fetchall()
