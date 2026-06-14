TRUNCATE TABLE silver.erp_cust_az12;

INSERT INTO silver.erp_cust_az12 (
  cid,
  bdate,
  gen
)
SELECT 
  CASE WHEN cid LIKE 'NAS%'
    THEN SUBSTRING(cid, 4, LENGTH(cid))
    ELSE cid
  END AS cid,
  CASE WHEN CAST(bdate AS DATE) > NOW()::date
    THEN NULL
    ELSE CAST(bdate AS DATE)
  END AS bdate,
  CASE
    WHEN UPPER(TRIM(gen)) IN ('F', 'FEMALE') THEN 'Female'
    WHEN UPPER(TRIM(gen)) IN ('M', 'MALE') THEN 'Male'
    ELSE 'N/A'
  END AS gen
FROM bronze.erp_cust_az12;
