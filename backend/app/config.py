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
# TODO: Sesuaikan nama file CSV jika berbeda setelah dataset ditaruh di backend/data/raw/
DEFAULT_RAW_CSV_NAME: str = "indonesian-news-title.csv"
DEFAULT_PROCESSED_CSV_NAME: str = "news_cleaned_sorted.csv"

# Parameter default benchmark
DEFAULT_BENCHMARK_SIZES: list[int] = [10, 100, 1000, 10000, 50000]
DEFAULT_BENCHMARK_REPEAT: int = 1000

# Origin frontend yang diizinkan oleh CORS (Vite default: localhost:5173)
CORS_ORIGINS: list[str] = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
