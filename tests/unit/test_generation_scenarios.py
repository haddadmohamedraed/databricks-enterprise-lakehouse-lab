from lakehouse_lab.generation.scenarios import (
    INVALID_COUNTRY,
    inject_bad_data,
    inject_order_skew
)

from lakehouse_lab.generation import (
    generate_environment_data,
)

from lakehouse_lab.settings import (
    BadDataScenario,
    SkewScenario
)

def test_disabled_bad_data_keeps_data_unchanged():

    customers = [
        {
            "customer_id": 1,
            "country": "FR",
        }
    ]

    orders = [
        {
            "order_id": 1,
            "customer_id": 1,
            "gross_amount": 100.0,
        }
    ]

    scenario = BadDataScenario(
        enabled=False,
    )

    result_customers, result_orders = (
        inject_bad_data(
            customers=customers,
            orders=orders,
            scenario=scenario,
            seed=42,
        )
    )

    assert result_customers == customers
    assert result_orders == orders


def test_bad_data_injection_is_deterministic():

    customers = [
        {
            "customer_id": i,
            "country": "FR",
        }
        for i in range(1, 101)
    ]

    orders = [
        {
            "order_id": i,
            "customer_id": i,
            "gross_amount": 100.0,
        }
        for i in range(1, 101)
    ]

    scenario = BadDataScenario(
        enabled=True,
        null_customer_rate=0.10,
        negative_amount_rate=0.10,
        invalid_country_rate=0.10,
    )

    first = inject_bad_data(
        customers,
        orders,
        scenario,
        seed=42,
    )

    second = inject_bad_data(
        customers,
        orders,
        scenario,
        seed=42,
    )

    assert first == second

def test_bad_data_injection_rates():

    customers = [
        {
            "customer_id": i,
            "country": "FR",
        }
        for i in range(1, 101)
    ]

    orders = [
        {
            "order_id": i,
            "customer_id": i,
            "gross_amount": 100.0,
        }
        for i in range(1, 101)
    ]

    scenario = BadDataScenario(
        enabled=True,
        null_customer_rate=0.10,
        negative_amount_rate=0.05,
        invalid_country_rate=0.02,
    )

    corrupted_customers, corrupted_orders = (
        inject_bad_data(
            customers,
            orders,
            scenario,
            seed=42,
        )
    )

    invalid_countries = [
        row
        for row in corrupted_customers
        if row["country"]
        == INVALID_COUNTRY
    ]

    null_customers = [
        row
        for row in corrupted_orders
        if row["customer_id"] is None
    ]

    negative_amounts = [
        row
        for row in corrupted_orders
        if row["gross_amount"] < 0
    ]

    assert len(invalid_countries) == 2
    assert len(null_customers) == 10
    assert len(negative_amounts) == 5

def test_dev_contains_expected_bad_data():

    data = generate_environment_data(
        "dev"
    )

    customers = data["customers"]
    orders = data["orders"]

    invalid_customer_ids = {
        row["customer_id"]
        for row in customers
        if row["country"]
        == INVALID_COUNTRY
    }

    null_customer_order_ids = {
        row["order_id"]
        for row in orders
        if row["customer_id"] is None
    }

    negative_amount_order_ids = {
        row["order_id"]
        for row in orders
        if row["gross_amount"] < 0
    }

    assert len(
        invalid_customer_ids
    ) == 2

    assert len(
        null_customer_order_ids
    ) == 24

    assert len(
        negative_amount_order_ids
    ) == 12

def test_prod_baseline_contains_no_bad_data():

    data = generate_environment_data(
        "prod"
    )

    assert all(
        customer["country"]
        != INVALID_COUNTRY
        for customer in data["customers"]
    )

    assert all(
        order["customer_id"]
        is not None
        for order in data["orders"]
    )

    assert all(
        order["gross_amount"] >= 0
        for order in data["orders"]
    )

def test_disabled_skew_keeps_orders_unchanged():

    orders = [
        {
            "order_id": i,
            "customer_id": i,
        }
        for i in range(1, 101)
    ]

    scenario = SkewScenario(
        enabled=False,
        hot_customer_id=1,
        hot_customer_rate=0.50,
    )

    result = inject_order_skew(
        orders,
        scenario,
        seed=42,
    )

    assert result == orders

def test_order_skew_is_deterministic():

    orders = [
        {
            "order_id": i,
            "customer_id": i + 1000,
        }
        for i in range(1, 101)
    ]

    scenario = SkewScenario(
        enabled=True,
        hot_customer_id=1,
        hot_customer_rate=0.35,
    )

    first = inject_order_skew(
        orders,
        scenario,
        seed=42,
    )

    second = inject_order_skew(
        orders,
        scenario,
        seed=42,
    )

    assert first == second

def test_order_skew_rate():

    orders = [
        {
            "order_id": i,
            "customer_id": i + 1000,
        }
        for i in range(1, 101)
    ]

    scenario = SkewScenario(
        enabled=True,
        hot_customer_id=1,
        hot_customer_rate=0.35,
    )

    result = inject_order_skew(
        orders,
        scenario,
        seed=42,
    )

    hot_orders = {
        row["order_id"]
        for row in result
        if row["customer_id"] == 1
    }

    assert len(hot_orders) == 35