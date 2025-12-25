"""Population estimation models and utilities."""
from typing import Iterable, Optional
import pandas as pd


def estimate_population(buildings: pd.DataFrame, method: str = "area_density", statistic: Optional[float] = None) -> pd.DataFrame:
    """Estimate population per building and return buildings with `pop_est` column.

    Methods supported:
    - "area_density" (default): `statistic` is persons per sqm (float)
    - "fixed": `statistic` is number of persons per building (int)

    If `statistic` is None, sensible defaults are used (0.002 persons/sqm or 1 person/building).
    """
    buildings = buildings.copy()
    if "area" not in buildings.columns:
        buildings["area"] = 0.0

    if method == "area_density":
        try:
            density = float(statistic) if statistic is not None else 0.002
        except Exception:
            density = 0.002
        buildings["pop_est"] = buildings["area"].fillna(0.0) * density

    elif method == "fixed":
        try:
            fixed = int(statistic) if statistic is not None else 1
        except Exception:
            fixed = 1
        buildings["pop_est"] = fixed

    else:
        raise ValueError(f"Unknown estimation method: {method}")

    return buildings


def total_population(buildings: pd.DataFrame) -> float:
    """Sum estimated population from `pop_est` column."""
    if "pop_est" not in buildings.columns:
        buildings = estimate_population(buildings)
    return float(buildings["pop_est"].sum())