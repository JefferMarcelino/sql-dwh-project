from pathlib import Path
from sqlalchemy import text
from db import get_engine
from time import perf_counter

engine = get_engine()

SILVER_PATH = Path(__file__).resolve().parents[1] / "scripts" / "silver"


def execute_sql_file(path):
  start = perf_counter()

  print(f"Loading {path.stem}...")

  sql = path.read_text(encoding="utf-8")

  with engine.begin() as conn:
    conn.execute(text(sql))

  elapsed = perf_counter() - start

  print(f"✔ {path.stem} completed in {elapsed:.2f}s")

  return elapsed


def run_silver_load():
  total_start = perf_counter()

  timings = {}

  sql_files = sorted(
    p for p in SILVER_PATH.glob("*.sql")
    if not p.name.startswith("ddl")
  )

  for file in sql_files:
    timings[file.stem] = execute_sql_file(file)

  total_elapsed = perf_counter() - total_start

  print(f"\nTOTAL SILVER LOAD TIME: {total_elapsed:.2f}s")


if __name__ == "__main__":
  run_silver_load()
