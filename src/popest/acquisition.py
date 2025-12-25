"""Data acquisition and preprocessing helpers."""
from typing import Any, Optional, Tuple
import pandas as pd


def fetch_building_data(source: str, bbox: Optional[Tuple[float, float, float, float]] = None) -> pd.DataFrame:
    """Fetch building footprint / attribute data from `source`.

    Supported inputs:
    - CSV tables (simple tabular data)
    - Shapefile / GeoPackage / GeoJSON when geopandas is available

    If `bbox` is provided it should be a tuple (minx, miny, maxx, maxy) and data
    with geometries will be filtered to that box.
    """
    try:
        # CSV fallback
        if source.endswith('.csv'):
            df = pd.read_csv(source)
            return df

        # GIS files (shapefile, gpkg, geojson)
        if source.endswith(('.shp', '.gpkg', '.geojson')):
            try:
                import geopandas as gpd
            except Exception:
                raise RuntimeError("Reading GIS files requires geopandas")

            gdf = gpd.read_file(source)

            # if bbox provided, filter by geometry bounds
            if bbox is not None and 'geometry' in gdf.columns:
                minx, miny, maxx, maxy = bbox
                b = gdf.geometry.bounds
                mask = (b['minx'] <= maxx) & (b['maxx'] >= minx) & (b['miny'] <= maxy) & (b['maxy'] >= miny)
                gdf = gdf[mask].copy()

            # ensure area column exists (note: area units depend on CRS)
            if 'area' not in gdf.columns and gdf.geometry.notnull().all():
                try:
                    gdf['area'] = gdf.geometry.area
                except Exception:
                    gdf['area'] = None

            return pd.DataFrame(gdf)

    except Exception:
        pass

    # default empty table
    return pd.DataFrame(columns=["id", "geometry", "area", "height", "usage"])