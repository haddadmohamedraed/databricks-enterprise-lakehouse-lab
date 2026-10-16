from lakehouse_lab.data_generator_V2 import (
    generate_environment_data,
)


def test_dev_dataset_sizes():
    data = generate_environment_data("dev")

    assert len(data["customers"]) == 200
    assert len(data["orders"]) == 1202
    assert len(data["events"]) == 500
    assert len(data["products"]) == 5


def test_test_dataset_sizes():
    data = generate_environment_data("test")

    assert len(data["customers"]) == 500
    assert len(data["orders"]) == 3003
    assert len(data["events"]) == 1000
    assert len(data["products"]) == 5


def test_prod_dataset_sizes():
    data = generate_environment_data("prod")

    assert len(data["customers"]) == 2000
    assert len(data["orders"]) == 10001
    assert len(data["events"]) == 5000
    assert len(data["products"]) == 5

def test_environment_is_deterministic():
    first = generate_environment_data("test")
    second = generate_environment_data("test")

    assert first == second

def test_dev_orders_contain_expected_duplicates():
    data = generate_environment_data("dev")

    orders = data["orders"]

    order_ids = [
        order["order_id"]
        for order in orders
    ]

    duplicate_count = (
        len(order_ids)
        - len(set(order_ids))
    )

    assert duplicate_count == 2