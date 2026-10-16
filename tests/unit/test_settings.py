import pytest

from lakehouse_lab.settings import (
    DataProfile,
    get_environment_profile,
    get_scenario_profile
)


def test_dev_profile():
    profile = get_environment_profile("dev")

    assert isinstance(profile, DataProfile)

    assert profile.customers == 200
    assert profile.orders == 1200
    assert profile.events == 500

    assert profile.duplicate_orders == 2


def test_test_profile():
    profile = get_environment_profile("test")

    assert profile.customers == 500
    assert profile.orders == 3000
    assert profile.events == 1000

    assert profile.duplicate_orders == 3

    assert profile.fixed_now is not None


def test_prod_profile():
    profile = get_environment_profile("prod")

    assert profile.customers == 2000
    assert profile.orders == 10000
    assert profile.events == 5000

    assert profile.duplicate_orders == 1


def test_environment_name_is_case_insensitive():
    lower = get_environment_profile("dev")
    upper = get_environment_profile("DEV")

    assert lower == upper


def test_unknown_environment_fails():
    with pytest.raises(
        ValueError,
        match="Unsupported environment",
    ):
        get_environment_profile("staging")

def test_dev_uses_dev_stress_scenario():
    profile = get_environment_profile(
        "dev"
    )

    assert (
        profile.scenario_profile
        == "dev_stress"
    )


def test_uses_validation_scenario():
    profile = get_environment_profile(
        "test"
    )

    assert (
        profile.scenario_profile
        == "test_validation"
    )


def test_prod_uses_baseline_scenario():
    profile = get_environment_profile(
        "prod"
    )

    assert (
        profile.scenario_profile
        == "baseline"
    )


def test_baseline_scenario_is_clean():
    scenario = get_scenario_profile(
        "baseline"
    )

    assert scenario.bad_data.enabled is False
    assert scenario.schema_drift.enabled is False
    assert scenario.skew.enabled is False


def test_dev_stress_scenario():
    scenario = get_scenario_profile(
        "dev_stress"
    )

    assert scenario.bad_data.enabled is True
    assert scenario.schema_drift.enabled is True
    assert scenario.skew.enabled is True

    assert (
        scenario.skew.hot_customer_rate
        == 0.35
    )


def test_unknown_scenario_fails():
    import pytest

    with pytest.raises(
        ValueError,
        match="Unsupported scenario profile",
    ):
        get_scenario_profile(
            "does_not_exist"
        )