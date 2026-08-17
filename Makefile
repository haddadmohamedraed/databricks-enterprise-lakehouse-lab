PROFILE ?= databricks-free
TARGET ?= dev
CATALOG ?= lakehouse_lab

.PHONY: test validate wheel bundle-validate deploy run pipeline destroy

test:
	pytest -q

validate:
	python scripts/validate_repo.py

wheel:
	python -m pip wheel --no-deps --no-build-isolation . -w dist

bundle-validate:
	DATABRICKS_CONFIG_PROFILE=$(PROFILE) databricks bundle validate -t $(TARGET) --var catalog=$(CATALOG)

deploy:
	DATABRICKS_CONFIG_PROFILE=$(PROFILE) databricks bundle deploy -t $(TARGET) --var catalog=$(CATALOG)

run:
	DATABRICKS_CONFIG_PROFILE=$(PROFILE) databricks bundle run e2e_lakehouse -t $(TARGET) --var catalog=$(CATALOG)

pipeline:
	DATABRICKS_CONFIG_PROFILE=$(PROFILE) databricks bundle run quality_pipeline_lab -t $(TARGET) --var catalog=$(CATALOG)

destroy:
	DATABRICKS_CONFIG_PROFILE=$(PROFILE) databricks bundle destroy -t $(TARGET) --var catalog=$(CATALOG)
