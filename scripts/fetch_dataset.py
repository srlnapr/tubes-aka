"""Unduh dataset Kaggle Indonesian News Title saat build Vercel jika CSV lokal belum ada."""

from io import BytesIO
from pathlib import Path
import urllib.request
import zipfile

ROOT_DIR = Path(__file__).resolve().parent.parent
TARGET_CSV = ROOT_DIR / "backend" / "data" / "raw" / "indonesian-news-title.csv"
KAGGLE_ZIP_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/ibamibrahim/indonesian-news-title"
)


def main() -> None:
    if TARGET_CSV.is_file() and TARGET_CSV.stat().st_size > 0:
        print(f"[fetch_dataset] CSV sudah tersedia: {TARGET_CSV} ({TARGET_CSV.stat().st_size} B)")
        return

    TARGET_CSV.parent.mkdir(parents=True, exist_ok=True)
    print(f"[fetch_dataset] Mengunduh dataset dari Kaggle ke {TARGET_CSV}...")
    req = urllib.request.Request(KAGGLE_ZIP_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        payload = resp.read()

    with zipfile.ZipFile(BytesIO(payload)) as zf:
        csv_names = [name for name in zf.namelist() if name.lower().endswith(".csv")]
        if not csv_names:
            raise RuntimeError("Arsip ZIP Kaggle tidak berisi file CSV.")
        TARGET_CSV.write_bytes(zf.read(csv_names[0]))

    print(f"[fetch_dataset] Selesai: {TARGET_CSV} ({TARGET_CSV.stat().st_size} B)")


if __name__ == "__main__":
    main()
