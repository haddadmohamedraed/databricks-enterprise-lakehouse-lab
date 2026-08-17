-- Object hierarchy and metadata
SHOW CATALOGS;
SHOW SCHEMAS IN lakehouse_lab;
SHOW TABLES IN lakehouse_lab.gold;
SHOW VOLUMES IN lakehouse_lab.bronze;

-- Privilege-aware metadata API
SELECT table_catalog, table_schema, table_name, table_type
FROM lakehouse_lab.information_schema.tables
ORDER BY table_schema, table_name;

-- Example grants: adapt principal to your workspace.
-- GRANT USE CATALOG ON CATALOG lakehouse_lab TO `data-analysts`;
-- GRANT USE SCHEMA ON SCHEMA lakehouse_lab.gold TO `data-analysts`;
-- GRANT SELECT ON SCHEMA lakehouse_lab.gold TO `data-analysts`;
-- GRANT SELECT ON VIEW lakehouse_lab.semantic.sales_metrics TO `business-users`;

-- Inspect grants
SHOW GRANTS ON CATALOG lakehouse_lab;
SHOW GRANTS ON SCHEMA lakehouse_lab.gold;
