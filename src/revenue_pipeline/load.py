import pandas as pd
from pathlib import Path

def load_data(data_dir="data"):
    data_dir = Path(data_dir)
    for name in ("customers.csv", "orders.csv"):
        if not (data_dir / name).exists():
            raise FileNotFoundError(f"Expected File Not Found {data_dir / name}")
            
    customers = pd.read_csv(data_dir / "customers.csv")
    orders = pd.read_csv(data_dir / "orders.csv")
    return customers, orders