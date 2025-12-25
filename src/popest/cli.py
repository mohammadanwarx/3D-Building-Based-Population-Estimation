"""Simple CLI entrypoint for demo runs."""
import argparse
from pathlib import Path
from .acquisition import fetch_building_data
from .estimation import estimate_population, total_population
from .output import save_csv


def _parse_bbox(bbox_str: str):
    try:
        parts = [float(x) for x in bbox_str.split(',')]
        if len(parts) != 4:
            raise ValueError
        return tuple(parts)
    except Exception:
        raise argparse.ArgumentTypeError("bbox must be four comma-separated floats: minx,miny,maxx,maxy")


def main(argv=None):
    parser = argparse.ArgumentParser("popest")
    parser.add_argument("source", help="Path to building CSV or GIS file (shp,gpkg,geojson)")
    parser.add_argument("--out", default="pop_estimates.csv", help="Output CSV file")
    parser.add_argument("--bbox", type=_parse_bbox, help="Bounding box as minx,miny,maxx,maxy")
    parser.add_argument("--statistic", type=float, help="Statistic used by estimation (float or int)")
    parser.add_argument("--stat-mode", choices=["area_density", "fixed"], default="area_density", help="How to interpret --statistic")
    args = parser.parse_args(argv)

    df = fetch_building_data(args.source, bbox=args.bbox)
    df = estimate_population(df, method=args.stat_mode, statistic=args.statistic)
    print(f"Estimated total population: {total_population(df):.0f}")
    out_path = save_csv(df, args.out)
    print(f"Saved estimates to {out_path}")


if __name__ == "__main__":
    main()