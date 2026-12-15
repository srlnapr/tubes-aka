"""Owner: Anggota 1 (Algoritma & Data)

Loader dataset Indonesian News Title (Kaggle: https://www.kaggle.com/datasets/ibamibrahim/indonesian-news-title,
kolom CSV: date, url, title, category).
Proses load CSV, cleaning, dan sorting dilakukan SEKALI saat startup server agar
tidak ikut terukur dalam pengukuran running time Binary Search.
"""

from pathlib import Path
from typing import Literal

import pandas as pd

from app.config import (
    DEFAULT_PROCESSED_CSV_NAME,
    DEFAULT_RAW_CSV_NAME,
    PROCESSED_DATA_DIR,
    RAW_DATA_DIR,
)

SortKey = Literal["title", "date"]
REQUIRED_COLUMNS: tuple[str, ...] = ("date", "url", "title", "category")


def _make_title_key(titles: pd.Series) -> pd.Series:
    """Buat kunci pencarian judul: huruf kecil, tanpa tanda baca di awal judul.

    Contoh: "'Tiger King': Gebrakan Dokumenter" menjadi "tiger king': gebrakan dokumenter",
    sehingga pencarian awalan "Tiger King" tetap menemukan judul yang diawali tanda kutip.
    """
    return titles.str.lower().str.replace(r"^[\W_]+", "", regex=True)


def _validate_required_columns(df: pd.DataFrame) -> None:
    """Pastikan DataFrame memiliki seluruh kolom wajib dataset berita."""
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Kolom wajib tidak ditemukan pada dataset: {', '.join(missing)}")


def load_raw_csv(csv_path: Path | None = None) -> pd.DataFrame:
    """Baca file CSV mentah dari `backend/data/raw/`."""
    target_path = Path(csv_path) if csv_path is not None else RAW_DATA_DIR / DEFAULT_RAW_CSV_NAME
    if not target_path.exists():
        raise FileNotFoundError(f"File dataset CSV tidak ditemukan: {target_path}")
    if not target_path.is_file():
        raise ValueError(f"Path dataset bukan file: {target_path}")

    df = pd.read_csv(target_path)
    _validate_required_columns(df)
    return df


def clean_news_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Bersihkan dataset berita (hapus nilai kosong, duplikat, normalisasi format)."""
    _validate_required_columns(df)

    cleaned = df.copy()
    if cleaned.empty:
        if "title_key" not in cleaned.columns:
            cleaned["title_key"] = pd.Series(dtype="object")
        return cleaned

    cleaned = cleaned.dropna(subset=["title", "date"]).copy()

    cleaned["title"] = (
        cleaned["title"]
        .astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )
    cleaned["date"] = cleaned["date"].astype(str).str.strip()
    cleaned["url"] = cleaned["url"].fillna("").astype(str).str.strip()
    cleaned["category"] = cleaned["category"].fillna("").astype(str).str.strip()

    cleaned = cleaned[(cleaned["title"] != "") & (cleaned["date"] != "")].copy()
    if cleaned.empty:
        cleaned["title_key"] = pd.Series(dtype="object")
        return cleaned.reset_index(drop=True)

    # CSV mentah Kaggle umumnya memakai format MM/DD/YYYY (mis. 02/26/2020),
    # namun format ISO YYYY-MM-DD tetap didukung oleh format="mixed".
    parsed_dates = pd.to_datetime(
        cleaned["date"],
        format="mixed",
        dayfirst=False,
        errors="coerce",
    )
    valid_mask = parsed_dates.notna()
    cleaned = cleaned[valid_mask].copy()
    cleaned["date"] = parsed_dates[valid_mask].dt.strftime("%Y-%m-%d")

    cleaned["title_key"] = _make_title_key(cleaned["title"])
    cleaned = cleaned.drop_duplicates(
        subset=["title_key", "date", "url"],
        keep="first",
    )
    return cleaned.reset_index(drop=True)


def sort_news_records(df: pd.DataFrame, sort_by: SortKey = "title") -> tuple[list[str], list[dict[str, str]]]:
    """Urutkan dataset sekali di awal dan pisahkan kunci pencarian agar akses Binary Search cepat.

    Args:
        df: DataFrame yang sudah dibersihkan.
        sort_by: Kolom pengurutan (`"title"` atau `"date"`).

    Returns:
        Tuple `(sorted_keys, sorted_records)`:
        - `sorted_keys`: List string terurut (judul lowercase atau tanggal ISO) untuk input Binary Search.
        - `sorted_records`: List dict `{title, date, url, category}` sejajar dengan indeks `sorted_keys`.
    """
    if sort_by not in ("title", "date"):
        raise ValueError(f"Parameter sort_by tidak valid: {sort_by!r}. Gunakan 'title' atau 'date'.")

    _validate_required_columns(df)
    if df.empty:
        return [], []

    working = df if "title_key" in df.columns else df.assign(
        title_key=_make_title_key(df["title"].astype(str).str.strip())
    )

    if sort_by == "title":
        sorted_df = working.sort_values(
            by=["title_key", "date"],
            ascending=True,
            kind="mergesort",
        )
        sorted_keys = sorted_df["title_key"].astype(str).tolist()
    else:
        sorted_df = working.sort_values(
            by=["date", "title_key"],
            ascending=True,
            kind="mergesort",
        )
        sorted_keys = sorted_df["date"].astype(str).tolist()

    sorted_records = [
        {
            "title": title,
            "date": date,
            "url": url,
            "category": category,
        }
        for title, date, url, category in zip(
            sorted_df["title"].fillna("").astype(str).tolist(),
            sorted_df["date"].fillna("").astype(str).tolist(),
            sorted_df["url"].fillna("").astype(str).tolist(),
            sorted_df["category"].fillna("").astype(str).tolist(),
            strict=True,
        )
    ]
    return sorted_keys, sorted_records


def save_processed_csv(df: pd.DataFrame, filename: str = DEFAULT_PROCESSED_CSV_NAME) -> Path:
    """Simpan hasil cleaning ke `backend/data/processed/` untuk caching lokal (opsional)."""
    output_path = PROCESSED_DATA_DIR / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return output_path