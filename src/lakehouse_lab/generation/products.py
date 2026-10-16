PRODUCTS = [
    (1, "Classic Bag", "BAGS", 5200.0),
    (2, "Silk Scarf", "ACCESSORIES", 620.0),
    (3, "Eau de Parfum", "FRAGRANCE", 180.0),
    (4, "Jacket", "READY_TO_WEAR", 6800.0),
    (5, "Watch", "WATCHES", 9100.0),
]


def generate_products() -> list[dict]:
    return [
        {
            "product_id": product_id,
            "product_name": product_name,
            "category": category,
            "unit_price": unit_price,
        }
        for (
            product_id,
            product_name,
            category,
            unit_price,
        ) in PRODUCTS
    ]