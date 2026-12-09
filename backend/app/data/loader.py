"""Owner: Anggota 1 (Algoritma & Data)

Loader dataset Indonesian News Title (Kaggle: https://www.kaggle.com/datasets/ibamibrahim/indonesian-news-title,
kolom CSV: date, url, title, category).
Proses load CSV, cleaning, dan sorting dilakukan SEKALI saat startup server agar
tidak ikut terukur dalam pengukuran running time Binary Search.
"""

from pathlib import Path
from typing import Literal

import pandas as pd

from app.config import DEFAULT_RAW_CSV_NAME, PROCESSED_DATA_DIR, RAW_DATA_DIR

SortKey = Literal["title", "date"]


def load_raw_csv(csv_path: Path | None = None) -> pd.DataFrame:
    """Baca file CSV mentah dari `backend/data/raw/`.

    TODO (Anggota 1):
    - Gunakan `csv_path` jika diberikan, atau default ke `RAW_DATA_DIR / DEFAULT_RAW_CSV_NAME`.
    - Validasi file eksis dan memiliki kolom wajib: `date`, `url`, `title`, `category`.
    - Kembalikan DataFrame pandas mentah.
    """
    raise NotImplementedError("TODO: Implementasikan load_raw_csv oleh Anggota 1")


def clean_news_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Bersihkan dataset berita (hapus nilai kosong, duplikat, normalisasi format).

    TODO (Anggota 1):
    - Hapus baris dengan `title` atau `date` kosong/NaN.
    - Strip whitespace berlebih pada `title`, `category`, `url`.
    - Parsing & seragamkan format kolom `date` (di CSV mentah berformat `MM/DD/YYYY`, mis. `02/26/2020`) ke string ISO `YYYY-MM-DD`.
    - Buat kolom kunci pencarian yang dinormalisasi jika diperlukan (mis. `title_key = title.str.lower()`).
    - Hapus duplikat berdasarkan kombinasi kolom yang relevan.
    """
    raise NotImplementedError("TODO: Implementasikan clean_news_dataframe oleh Anggota 1")


def sort_news_records(df: pd.DataFrame, sort_by: SortKey = "title") -> tuple[list[str], list[dict[str, str]]]:
    """Urutkan dataset sekali di awal dan pisahkan kunci pencarian agar akses Binary Search cepat.

    Args:
        df: DataFrame yang sudah dibersihkan.
        sort_by: Kolom pengurutan (`"title"` atau `"date"`).

    Returns:
        Tuple `(sorted_keys, sorted_records)`:
        - `sorted_keys`: List string terurut (judul lowercase atau tanggal ISO) untuk input Binary Search.
        - `sorted_records`: List dict `{title, date, url, category}` sejajar dengan indeks `sorted_keys`.

    TODO (Anggota 1):
    - Urutkan `df` berdasarkan kunci yang dipilih secara ascending.
    - Konversi ke `sorted_keys` dan `sorted_records` (list Python murni agar overhead indexing O(1)).
    """
    raise NotImplementedError("TODO: Implementasikan sort_news_records oleh Anggota 1")


def save_processed_csv(df: pd.DataFrame, filename: str = "news_cleaned_sorted.csv") -> Path:
    """Simpan hasil cleaning ke `backend/data/processed/` untuk caching lokal (opsional).

    TODO (Anggota 1):
    - Simpan `df` ke `PROCESSED_DATA_DIR / filename` tanpa index.
    - Kembalikan path file hasil penyimpanan.
    """
    raise NotImplementedError("TODO: Implementasikan save_processed_csv oleh Anggota 1")
