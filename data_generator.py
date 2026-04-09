import pandas as pd
import numpy as np

def generate_data():
    dates = pd.date_range(start="2026-01-01", periods=90)

    data = pd.DataFrame({
        "Date": dates,
        "Energy": np.random.randint(4000, 6000, 90),
        "Solar": np.random.randint(1000, 2500, 90),
    })

    data["Grid"] = data["Energy"] - data["Solar"]
    data["Peak Demand"] = np.random.randint(900, 1500, 90)

    return data