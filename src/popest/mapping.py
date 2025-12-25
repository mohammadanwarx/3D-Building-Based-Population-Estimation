"""Mapping and visualization helpers."""
import pandas as pd


def summary_table(buildings: pd.DataFrame) -> pd.DataFrame:
    """Return a small summary table grouped by usage."""
    if buildings.empty:
        return pd.DataFrame()
    cols = [c for c in buildings.columns if c in ["usage", "pop_est"]]
    if not cols:
        return pd.DataFrame()
    return buildings.groupby("usage")["pop_est"].sum().reset_index()


def plot_simple_hist(buildings: pd.DataFrame):
    """Return counts per usage. Keep plotting optional to avoid heavy deps."""
    return buildings["usage"].value_counts() if "usage" in buildings.columns else None