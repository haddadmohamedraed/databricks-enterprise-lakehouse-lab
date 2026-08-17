-- Replace lakehouse_lab if needed.
USE CATALOG lakehouse_lab;
USE SCHEMA ops;

CREATE OR REPLACE TABLE delta_lab (
  id BIGINT,
  business_key STRING,
  amount DECIMAL(18,2),
  updated_at TIMESTAMP
) USING DELTA;

INSERT INTO delta_lab VALUES
(1,'A',100.00,current_timestamp()),
(2,'B',200.00,current_timestamp());

DESCRIBE HISTORY delta_lab;

UPDATE delta_lab SET amount = amount * 1.10 WHERE business_key = 'A';
DELETE FROM delta_lab WHERE business_key = 'B';

MERGE INTO delta_lab t
USING (SELECT 1 id,'A' business_key,125.00 amount,current_timestamp() updated_at
       UNION ALL SELECT 3,'C',300.00,current_timestamp()) s
ON t.business_key=s.business_key
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;

DESCRIBE HISTORY delta_lab;
SELECT * FROM delta_lab VERSION AS OF 1;

-- Schema evolution demonstration
ALTER TABLE delta_lab ADD COLUMN source_system STRING;

-- Optimization: availability/behavior varies by managed-table features and runtime.
OPTIMIZE delta_lab;

-- Inspect metadata and current table properties.
DESCRIBE DETAIL delta_lab;
SHOW TBLPROPERTIES delta_lab;
