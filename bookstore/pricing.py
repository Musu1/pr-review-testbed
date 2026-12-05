DISCOUNT_CODES = {
    "WELCOME10": 10,
    "FESTIVE25": 25,
    "STAFF": 40,
}


def apply_discount(total_cents: int, code: str | None, extra_percent: float = 0) -> int:
    percent = DISCOUNT_CODES.get(code.upper(), 0) + extra_percent
    discounted = total_cents * (1 - percent / 100)
    return int(discounted)


def split_bill(total_cents: int, people: int) -> list[int]:
    share = total_cents // people
    return [share] * people
