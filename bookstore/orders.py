import sqlite3

MAX_QUANTITY = 100


def validate_quantity(quantity: int) -> None:
    """Raise ValueError unless 1 <= quantity <= MAX_QUANTITY."""
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise ValueError("quantity must be an integer")
    if quantity < 1 or quantity > MAX_QUANTITY:
        raise ValueError(f"quantity must be between 1 and {MAX_QUANTITY}")


def create_book(conn: sqlite3.Connection, title: str, price_cents: int) -> int:
    cur = conn.execute("INSERT INTO books (title, price_cents) VALUES (?, ?)", (title, price_cents))
    conn.commit()
    return cur.lastrowid


def create_order(conn: sqlite3.Connection, user_id: int, book_id: int, quantity: int) -> int:
    validate_quantity(quantity)
    cur = conn.execute(
        "INSERT INTO orders (user_id, book_id, quantity) VALUES (?, ?, ?)",
        (user_id, book_id, quantity),
    )
    conn.commit()
    return cur.lastrowid


def order_total_cents(conn: sqlite3.Connection, order_id: int) -> int:
    row = conn.execute(
        "SELECT o.quantity, b.price_cents FROM orders o JOIN books b ON b.id = o.book_id WHERE o.id = ?",
        (order_id,),
    ).fetchone()
    if row is None:
        raise KeyError(order_id)
    return row["quantity"] * row["price_cents"]
