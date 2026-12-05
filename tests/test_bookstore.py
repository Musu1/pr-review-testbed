import pytest

from bookstore.db import connect
from bookstore.orders import create_book, create_order, order_total_cents, validate_quantity
from bookstore.users import create_user, get_user


@pytest.fixture
def conn():
    c = connect()
    yield c
    c.close()


def test_user_roundtrip(conn):
    uid = create_user(conn, "asha", "asha@example.com")
    assert get_user(conn, uid)["email"] == "asha@example.com"
    assert get_user(conn, 999) is None


def test_order_total(conn):
    uid = create_user(conn, "ravi", "ravi@example.com")
    bid = create_book(conn, "Dune", 1299)
    oid = create_order(conn, uid, bid, 2)
    assert order_total_cents(conn, oid) == 2598


@pytest.mark.parametrize("bad", [0, -1, 101, 2.5, True, "3"])
def test_order_rejects_invalid_quantity(conn, bad):
    with pytest.raises(ValueError):
        create_order(conn, 1, 1, bad)


@pytest.mark.parametrize("ok", [1, 50, 100])
def test_validate_quantity_accepts_bounds(ok):
    validate_quantity(ok)
