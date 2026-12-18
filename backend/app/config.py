"""Owner: Anggota 2 (Benchmark & API)

Konfigurasi path dataset dan parameter default untuk aplikasi backend.
(Konfigurasi path dataset juga digunakan oleh Anggota 1 pada data/loader.py.)
"""

import os
from pathlib import Path

# Direktori dasar backend/
BASE_DIR: Path = Path(__file__).resolve().parent.parent

# Lokasi dataset CSV (taruh file CSV Kaggle secara manual di RAW_DATA_DIR)
RAW_DATA_DIR: Path = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR: Path = BASE_DIR / "data" / "processed"
RESULTS_DIR: Path = Path("/tmp/results") if os.environ.get("VERCEL") else BASE_DIR / "results"

# Nama file default dataset mentah & terproses
# Sumber: https://www.kaggle.com/datasets/ibamibrahim/indonesian-news-title
DEFAULT_RAW_CSV_NAME: str = "indonesian-news-title.csv"
DEFAULT_RAW_CSV_GZ_NAME: str = "indonesian-news-title.csv.gz"
DEFAULT_PROCESSED_CSV_NAME: str = "news_cleaned_sorted.csv"

# Parameter default benchmark
DEFAULT_BENCHMARK_SIZES: list[int] = [10, 100, 1000, 10000, 50000]
DEFAULT_BENCHMARK_REPEAT: int = 1000

# Origin frontend yang diizinkan oleh CORS (Vite default: localhost:5173)
CORS_ORIGINS: list[str] = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]


def resolve_raw_csv_path(raw_dir: Path | None = None) -> Path | None:
    """Cari file dataset mentah (.csv lebih diprioritaskan, lalu .csv.gz)."""
    base_dir = Path(raw_dir) if raw_dir is not None else RAW_DATA_DIR
    csv_path = base_dir / DEFAULT_RAW_CSV_NAME
    if csv_path.is_file():
        return csv_path
    gz_path = base_dir / DEFAULT_RAW_CSV_GZ_NAME
    if gz_path.is_file():
        return gz_path
    return None
