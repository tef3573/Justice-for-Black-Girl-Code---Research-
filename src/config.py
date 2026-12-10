from pathlib import Path

# Project Root & Subdirectories
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT_DIR / "data" / "raw"
DATA_PROCESSED = ROOT_DIR / "data" / "processed"
OUT_FIGURES = ROOT_DIR / "outputs" / "figures"
OUT_MAPS = ROOT_DIR / "outputs" / "maps"
OUT_TABLES = ROOT_DIR / "outputs" / "tables"

# Coordinate Reference Systems (CRS)
CRS_WGS84 = "EPSG:4326"      # Lat/Lon for Folium web maps & raw coordinates
CRS_ALBERS = "EPSG:5070"     # NAD83 / Conus Albers (meters) for accurate distance/buffer math
CRS_WEB_MERC = "EPSG:3857"   # Web Mercator for Contextily basemap tiles

# FBI SHR / NIBRS Intimate Partner Relationship Codes
IPH_RELATIONSHIPS = {
    "SE",  # Spouse
    "CS",  # Common-Law Spouse
    "XS",  # Ex-Spouse
    "BG",  # Boyfriend/Girlfriend
    "HR",  # Homosexual Relationship
}

# Youth & Young Adult Age Brackets (Justice for Black Girls focus)
AGE_BINS = [0, 12, 17, 24, 34, 49, 120]
AGE_LABELS = ["0-12", "13-17", "18-24", "25-34", "35-49", "50+"]
