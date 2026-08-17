-- Run this manually if you can create catalogs.
CREATE CATALOG IF NOT EXISTS lakehouse_lab
COMMENT 'Databricks enterprise lakehouse hands-on lab';

-- If CREATE CATALOG is denied, use a catalog where you can create schemas.
SELECT current_catalog();
