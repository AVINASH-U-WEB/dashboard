
import sqlite3

from app.config import settings


def initialize_ticket_table() -> None:
    """Create the tickets table and its index if they do not exist."""

    conn = sqlite3.connect(settings.db_path)

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id TEXT NOT NULL,
                priority TEXT NOT NULL,
                category TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Open',
                notes TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_tickets_order_id
            ON tickets(order_id)
        """)

        conn.commit()

        print("[database] Tickets table is ready.")

    finally:
        conn.close()
