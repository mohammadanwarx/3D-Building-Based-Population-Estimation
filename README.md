# 3D-Building-Based-Population-Estimation

A short blueprint for a Python project that implements building-based population estimation.

## Project purpose ✅
This repository contains a scaffold and starter source files for building-based population estimation workflows: data acquisition, population estimation models, mapping utilities, and output/export helpers.

## What I added 🔧
- Standard Python layout with package under `src/popest/`
- Modules: `acquisition`, `estimation`, `mapping`, `output`, and a `cli` entrypoint
- Example script: `scripts/run_example.py`
- Basic tests under `tests/` (pytest)
- Packaging helper: `pyproject.toml`, `requirements.txt`, and `.gitignore`

## Project structure 📁
```
.
├── pyproject.toml
├── requirements.txt
├── README.md
├── .gitignore
├── src/
│   └── popest/
│       ├── __init__.py
│       ├── acquisition.py
│       ├── estimation.py
│       ├── mapping.py
│       ├── output.py
│       └── cli.py
├── scripts/
│   └── run_example.py
├── tests/
│   └── test_estimation.py
└── docs/
```

## Quick start 💡
1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. Run the example script:

```bash
python scripts/run_example.py
```

3. Or use the CLI (example CSV or GIS file required):

```bash
# CSV example
python -m popest.cli path/to/buildings.csv --out estimates.csv

# Shapefile/GeoJSON with bbox and a density statistic
python -m popest.cli path/to/buildings.shp --bbox 24.5,59.3,24.7,59.4 --statistic 0.0015 --stat-mode area_density --out estimates.csv

# Use a fixed number of people per building
python -m popest.cli path/to/buildings.csv --statistic 3 --stat-mode fixed --out estimates.csv
```

## Notes & next steps ✨
- The implementations are *stubs* / templates. Replace the simple heuristics with real ingestion (Geo package reading), ML-based estimation, and mapping with geopandas/folium.
- Add CI (GitHub Actions) and more tests before production use.

---

If you want, I can now:
- add a GitHub Actions CI workflow for pytest, or
- expand the estimation module with a simple ML baseline and examples.

Let me know which you want me to do next.