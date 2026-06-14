import pandas as pd
from pathlib import Path
from db import get_engine
from time import perf_counter

engine = get_engine()

BASE_PATH = Path(__file__).resolve().parents[1] / "datasets"


def load_table(file_path, table_name, schema="bronze"):
  start = perf_counter()

  print(f"Loading {table_name}...")

  df = pd.read_csv(file_path)

  df.to_sql(
    table_name,
    engine,
    schema=schema,
    if_exists="replace",
    index=False
  )

  elapsed = perf_counter() - start
  print(f"✔ {table_name}: {len(df)} rows loaded in {elapsed:.2f}s")

  return elapsed


def run_bronze_load():
  total_start = perf_counter()

  crm = BASE_PATH / "source_crm"
  erp = BASE_PATH / "source_erp"

  timings = {}

  timings["crm_cust_info"] = load_table(crm / "cust_info.csv", "crm_cust_info")
  timings["crm_prd_info"] = load_table(crm / "prd_info.csv", "crm_prd_info")
  timings["crm_sales_details"] = load_table(crm / "sales_details.csv", "crm_sales_details")

  timings["erp_loc_a101"] = load_table(erp / "LOC_A101.csv", "erp_loc_a101")
  timings["erp_cust_az12"] = load_table(erp / "CUST_AZ12.csv", "erp_cust_az12")
  timings["erp_px_cat_g1v2"] = load_table(erp / "PX_CAT_G1V2.csv", "erp_px_cat_g1v2")

  total_elapsed = perf_counter() - total_start

  print(f"\nTOTAL PIPELINE TIME: {total_elapsed:.2f}s")


if __name__ == "__main__":
  run_bronze_load()
