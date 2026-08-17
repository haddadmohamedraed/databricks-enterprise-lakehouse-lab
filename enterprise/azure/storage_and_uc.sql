-- REFERENCE ONLY. Requires Azure Databricks + cloud resources/permissions.
-- The exact identity syntax depends on your workspace/account setup.

-- CREATE STORAGE CREDENTIAL my_adls_credential ...;
-- CREATE EXTERNAL LOCATION raw_ext
-- URL 'abfss://raw@<storage-account>.dfs.core.windows.net/'
-- WITH (STORAGE CREDENTIAL my_adls_credential);
-- GRANT READ FILES ON EXTERNAL LOCATION raw_ext TO `data-engineers`;

-- Then create external volumes/tables or managed catalogs with cloud-backed storage as appropriate.
