from load_bronze import run_bronze_load
from load_silver import run_silver_load
from load_gold import run_gold_load

def run_pipeline():
  run_bronze_load()
  run_silver_load()
  run_gold_load()

if __name__ == "__main__":
  run_pipeline()
