"""Output helpers to save/export results."""
import pandas as pd


def save_csv(buildings: pd.DataFrame, path: str) -> str:
    """Save DataFrame to CSV and return path."""
    buildings.to_csv(path, index=False)
    return path


def save_geojson(buildings: pd.DataFrame, path: str) -> str:
    """Save Geo-enabled DataFrame if available (stub)."""
    # If geopandas is installed, user can replace this implementation
    try:
        import geopandas as gpd
        gdf = gpd.GeoDataFrame(buildings)
        gdf.to_file(path, driver="GeoJSON")
        return path
    except Exception:
        raise RuntimeError("Geo export requires geopandas and proper geometry column")