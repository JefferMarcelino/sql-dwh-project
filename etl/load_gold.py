from pathlib import Path
from sqlalchemy import text
from time import perf_counter
from db import get_engine

engine = get_engine()

GOLD_PATH = Path(__file__).resolve().parents[1] / "scripts" / "gold"

GOLD_ORDER = [
  "dim_customers.sql",
  "dim_products.sql",
  "fact_sales.sql",
]

def execute_sql_file(path):
  start = perf_counter()

  print(f"Loading {path.stem}...")

  sql = path.read_text(encoding="utf-8")

  with engine.begin() as conn:
    conn.execute(text(sql))

  elapsed = perf_counter() - start

  print(f"✔ {path.stem} completed in {elapsed:.2f}s")

  return elapsed


def run_gold_load():
  total_start = perf_counter()

  timings = {}

  for file_name in GOLD_ORDER:
    file_path = GOLD_PATH / file_name

    if not file_path.exists():
      raise FileNotFoundError(
        f"Gold transformation not found: {file_path}"
      )

    timings[file_path.stem] = execute_sql_file(file_path)

  total_elapsed = perf_counter() - total_start

  print(f"\nTOTAL GOLD LOAD TIME: {total_elapsed:.2f}s")


if __name__ == "__main__":
  run_gold_load()
