
import sqlite3

from app.config import settings


SAMPLE_TICKETS = [
    ("High", "Delivery", "Open",
     "Customer reports that the order has not arrived."),
    ("Medium", "Refund", "In Progress",
     "Customer requested a refund for the order."),
    ("Low", "Product", "Resolved",
     "Customer reported a minor product quality issue."),
    ("High", "Payment", "Open",
     "Customer reports that payment was deducted twice."),
    ("Medium", "Order Cancellation", "In Progress",
     "Customer requested cancellation of the order."),
    ("Low", "General Inquiry", "Resolved",
     "Customer requested an update about the order."),
    ("High", "Delivery", "In Progress",
     "Customer received an incomplete delivery."),
    ("Medium", "Refund", "Open",
     "Customer is waiting for the refund to be processed."),
    ("Low", "Product", "Open",
     "Customer requested additional product information."),
    ("High", "Payment", "Resolved",
     "Payment issue was investigated and resolved."),
    ("Medium", "Delivery", "Open",
     "Customer reports a delay in the expected delivery."),
    ("Low", "General Inquiry", "In Progress",
     "Customer requested clarification about an order."),
    ("High", "Refund", "Open",
     "Customer reports that the refund has not been received."),
    ("Medium", "Product", "Resolved",
     "Product-related complaint has been resolved."),
    ("Low", "Payment", "Open",
     "Customer needs assistance understanding a payment."),
    ("High", "Order Cancellation", "In Progress",
     "Customer requested urgent cancellation assistance."),
    ("Medium", "Delivery", "Resolved",
     "Delivery issue was resolved by the support team."),
    ("Low", "General Inquiry", "Open",
     "Customer requested general order assistance."),
    ("High", "Product", "In Progress",
     "Customer reported receiving a damaged product."),
    ("Medium", "Refund", "Resolved",
     "Refund request has been successfully resolved."),
]


def seed_sample_tickets() -> int:
    """Insert sample tickets if the tickets table is empty."""

    conn = sqlite3.connect(settings.db_path)

    try:
        # Check whether tickets already exist.
        existing_count = conn.execute(
            "SELECT COUNT(*) FROM tickets"
        ).fetchone()[0]

        if existing_count > 0:
            print(
                f"[database] Found {existing_count} existing tickets. "
                "Skipping sample data."
            )
            return 0

        # Retrieve real order IDs from the Olist orders table.
        order_rows = conn.execute("""
            SELECT order_id
            FROM orders
            WHERE order_id IS NOT NULL
            ORDER BY rowid
            LIMIT 20
        """).fetchall()

        if not order_rows:
            print(
                "[database] No orders found. "
                "Skipping sample ticket insertion."
            )
            return 0

        # Match each sample ticket with a real order ID.
        tickets_to_insert = []

        for index, (order_row,) in enumerate(order_rows):
            priority, category, status, notes = SAMPLE_TICKETS[index]

            tickets_to_insert.append(
                (order_row, priority, category, status, notes)
            )

        # Insert all sample tickets.
        conn.executemany("""
            INSERT INTO tickets (
                order_id,
                priority,
                category,
                status,
                notes
            )
            VALUES (?, ?, ?, ?, ?)
        """, tickets_to_insert)

        conn.commit()

        inserted_count = len(tickets_to_insert)

        print(
            f"[database] Inserted {inserted_count} sample tickets."
        )

        return inserted_count

    finally:
        conn.close()
