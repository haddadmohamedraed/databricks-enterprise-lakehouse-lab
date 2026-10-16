import random


COUNTRIES = [
    "FR",
    "DE",
    "IT",
    "GB",
    "ES",
]


SEGMENTS = [
    "NEW",
    "LOYAL",
    "VIP",
]


def generate_customers(
    n: int = 200,
    seed: int = 42,
) -> list[dict]:

    randomizer = random.Random(seed)

    rows = []

    for customer_id in range(1, n + 1):
        rows.append(
            {
                "customer_id": customer_id,
                "email": (
                    f"customer{customer_id}@example.com"
                ),
                "country": randomizer.choice(
                    COUNTRIES
                ),
                "segment": randomizer.choice(
                    SEGMENTS
                ),
            }
        )

    return rows