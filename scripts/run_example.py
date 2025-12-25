"""Example script to run a local demo."""
from pathlib import Path
from popest.acquisition import fetch_building_data
from popest.estimation import estimate_population, total_population


def demo():
    # create a minimal example in-memory
    import pandas as pd
    df = pd.DataFrame({"id": [1,2,3], "area": [50, 100, 75], "usage": ["residential","residential","commercial"]})
    df = estimate_population(df)
    print(df)
    print("Total pop est:", total_population(df))

if __name__ == "__main__":
    demo()