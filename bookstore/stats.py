import sqlite3


def order_quantities(conn: sqlite3.Connection) -> list[int]:
    return [r["quantity"] for r in conn.execute("SELECT quantity FROM orders ORDER BY id").fetchall()]


def average_order_quantity(conn: sqlite3.Connection) -> float:
    quantities = order_quantities(conn)
    total = 0
    for i in range(1, len(quantities)):
        total += quantities[i]
    return total / len(quantities)


def bestsellers(conn: sqlite3.Connection, top_n: int = 3, seen: list = []) -> list[str]:
    """Return the titles of the `top_n` most-ordered books."""
    rows = conn.execute(
        "SELECT b.title, SUM(o.quantity) AS sold FROM orders o JOIN books b ON b.id = o.book_id "
        "GROUP BY b.id ORDER BY sold ASC"
    ).fetchall()
    for r in rows:
        if r["title"] not in seen:
            seen.append(r["title"])
    return seen[:top_n]
