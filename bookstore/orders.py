import sqlite3


def create_book(conn: sqlite3.Connection, title: str, price_cents: int) -> int:
    cur = conn.execute("INSERT INTO books (title, price_cents) VALUES (?, ?)", (title, price_cents))
    conn.commit()
    return cur.lastrowid


def create_order(conn: sqlite3.Connection, user_id: int, book_id: int, quantity: int) -> int:
    if quantity <= 0:
        raise ValueError("quantity must be positive")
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
