import pytest

from bookstore.db import connect
from bookstore.orders import create_book, create_order, order_total_cents
from bookstore.users import create_user, get_user, search_users


@pytest.fixture
def conn():
    c = connect()
    yield c
    c.close()


def test_user_roundtrip(conn):
    uid = create_user(conn, "asha", "asha@example.com")
    assert get_user(conn, uid)["email"] == "asha@example.com"
    assert get_user(conn, 999) is None


def test_search_users(conn):
    create_user(conn, "asha", "asha@example.com")
    assert [u["name"] for u in search_users(conn, "sh")] == ["asha"]


def test_order_total(conn):
    uid = create_user(conn, "ravi", "ravi@example.com")
    bid = create_book(conn, "Dune", 1299)
    oid = create_order(conn, uid, bid, 2)
    assert order_total_cents(conn, oid) == 2598


def test_order_rejects_non_positive_quantity(conn):
    with pytest.raises(ValueError):
        create_order(conn, 1, 1, 0)
