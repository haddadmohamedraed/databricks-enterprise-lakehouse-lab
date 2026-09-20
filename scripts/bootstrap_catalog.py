#!/usr/bin/env python3

import json
import os
import subprocess
import sys
import time


CATALOG_NAME = os.environ["CATALOG_NAME"]
TARGET = os.environ["TARGET"]
CATALOG_RESOURCE_KEY = os.environ.get(
    "CATALOG_RESOURCE_KEY",
    "lakehouse",
)


def run(command: list[str], check: bool = True) -> subprocess.CompletedProcess:
    print(f"+ {' '.join(command)}")

    result = subprocess.run(
        command,
        text=True,
        capture_output=True,
    )

    if check and result.returncode != 0:
        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr, file=sys.stderr)

        raise SystemExit(result.returncode)

    return result


def find_sql_warehouse() -> str:
    """
    Use DATABRICKS_SQL_WAREHOUSE_ID when explicitly configured.

    Otherwise, automatically select an available SQL warehouse.
    """

    explicit_warehouse = os.environ.get(
        "DATABRICKS_SQL_WAREHOUSE_ID",
        "",
    ).strip()

    if explicit_warehouse:
        print(
            f"Using SQL warehouse from "
            f"DATABRICKS_SQL_WAREHOUSE_ID: {explicit_warehouse}"
        )
        return explicit_warehouse

    result = run(
        [
            "databricks",
            "warehouses",
            "list",
            "--output",
            "json",
        ]
    )

    data = json.loads(result.stdout)

    if isinstance(data, list):
        warehouses = data
    else:
        warehouses = data.get("warehouses", [])

    if not warehouses:
        raise RuntimeError(
            "No SQL warehouse was found. "
            "Set DATABRICKS_SQL_WAREHOUSE_ID explicitly."
        )

    # Prefer an already running warehouse.
    running = [
        warehouse
        for warehouse in warehouses
        if warehouse.get("state") == "RUNNING"
    ]

    warehouse = running[0] if running else warehouses[0]

    warehouse_id = warehouse.get("id")

    if not warehouse_id:
        raise RuntimeError(
            "Unable to determine the SQL warehouse ID."
        )

    print(
        f"Using SQL warehouse: "
        f"{warehouse.get('name', warehouse_id)} ({warehouse_id})"
    )

    return warehouse_id


def execute_sql(statement: str, warehouse_id: str) -> None:
    payload = {
        "warehouse_id": warehouse_id,
        "statement": statement,
        "wait_timeout": "50s",
    }

    result = run(
        [
            "databricks",
            "api",
            "post",
            "/api/2.0/sql/statements",
            "--json",
            json.dumps(payload),
        ]
    )

    response = json.loads(result.stdout)

    statement_id = response["statement_id"]
    state = response["status"]["state"]

    while state in {"PENDING", "RUNNING"}:
        time.sleep(2)

        result = run(
            [
                "databricks",
                "api",
                "get",
                f"/api/2.0/sql/statements/{statement_id}",
            ]
        )

        response = json.loads(result.stdout)
        state = response["status"]["state"]

    if state != "SUCCEEDED":
        error = response.get("status", {}).get("error", {})

        raise RuntimeError(
            f"SQL statement failed: {error}"
        )


def create_catalog() -> None:
    warehouse_id = find_sql_warehouse()

    # Escape backticks just in case the naming convention changes later.
    safe_catalog_name = CATALOG_NAME.replace("`", "``")

    sql = f"""
        CREATE CATALOG IF NOT EXISTS `{safe_catalog_name}`
        COMMENT 'Databricks Enterprise Lakehouse Lab - {TARGET} environment'
    """

    print(f"Ensuring catalog exists: {CATALOG_NAME}")

    execute_sql(
        statement=sql,
        warehouse_id=warehouse_id,
    )

    print(f"Catalog ready: {CATALOG_NAME}")


def bind_catalog() -> None:
    """
    Attach the SQL-created catalog to the catalog resource declared
    in 01_unity_catalog.yml.

    This allows subsequent bundle deploys to manage the catalog.
    """

    print(
        f"Binding {CATALOG_NAME} to "
        f"resources.catalogs.{CATALOG_RESOURCE_KEY}"
    )

    result = run(
        [
            "databricks",
            "bundle",
            "deployment",
            "bind",
            CATALOG_RESOURCE_KEY,
            CATALOG_NAME,
            "--target",
            TARGET,
            "--auto-approve",
        ],
        check=True,
    )

    if result.returncode == 0:
        print("Catalog binding ready.")
        return

    output = f"{result.stdout}\n{result.stderr}".lower()

    # Running bootstrap again after the first deployment should not
    # make the bootstrap fail merely because the resource is already
    # associated with the Bundle.
    if "already" in output and (
        "bound" in output or "managed" in output
    ):
        print("Catalog is already bound to the Bundle.")
        return

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr, file=sys.stderr)

    raise RuntimeError("Unable to bind catalog to Bundle.")


def main() -> None:
    print(f"Target : {TARGET}")
    print(f"Catalog: {CATALOG_NAME}")

    create_catalog()
    #bind_catalog()

    print("Catalog bootstrap completed successfully.")


if __name__ == "__main__":
    main()