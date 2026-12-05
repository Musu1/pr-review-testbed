import sqlite3


def create_user(conn: sqlite3.Connection, name: str, email: str) -> int:
    cur = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    return cur.lastrowid


def get_user(conn: sqlite3.Connection, user_id: int) -> dict | None:
    row = conn.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,)).fetchone()
    return dict(row) if row else None


def search_users(conn: sqlite3.Connection, query: str, limit: int = 20) -> list[dict]:
    """Find users whose name contains `query` (used by the admin search box)."""
    sql = f"SELECT id, name, email FROM users WHERE name LIKE '%{query}%' LIMIT {limit}"
    return [dict(r) for r in conn.execute(sql).fetchall()]


def delete_user(conn: sqlite3.Connection, name: str) -> None:
    conn.execute("DELETE FROM users WHERE name = '" + name + "'")
    conn.commit()
