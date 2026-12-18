"""Vercel Python ASGI entrypoint untuk FastAPI backend."""

from io import BytesIO
from pathlib import Path
import sys
import urllib.request
import zipfile

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app import config as app_config  # noqa: E402
from app.data import loader as app_loader  # noqa: E402

KAGGLE_DATASET_ZIP_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/ibamibrahim/indonesian-news-title"
)
TMP_DATA_DIR = Path("/tmp")
TMP_CSV_PATH = TMP_DATA_DIR / app_config.DEFAULT_RAW_CSV_NAME


def _ensure_csv_available() -> Path | None:
    """Pastikan CSV tersedia (prioritas bundle build-time; fallback unduh ke /tmp)."""
    bundled = app_config.RAW_DATA_DIR / app_config.DEFAULT_RAW_CSV_NAME
    if bundled.is_file():
        return bundled

    if not TMP_CSV_PATH.is_file():
        try:
            req = urllib.request.Request(
                KAGGLE_DATASET_ZIP_URL,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=25) as resp:
                payload = resp.read()
            with zipfile.ZipFile(BytesIO(payload)) as zf:
                csv_names = [n for n in zf.namelist() if n.lower().endswith(".csv")]
                if not csv_names:
                    return None
                TMP_CSV_PATH.write_bytes(zf.read(csv_names[0]))
        except Exception:
            return None

    # Arahkan RAW_DATA_DIR loader ke /tmp agar FastAPI lifespan juga menemukannya
    app_config.RAW_DATA_DIR = TMP_DATA_DIR
    app_loader.RAW_DATA_DIR = TMP_DATA_DIR
    return TMP_CSV_PATH


_csv_path = _ensure_csv_available()

from app.main import app  # noqa: E402

# Pre-load saat cold start untuk antisipasi jika ASGI lifespan tidak dipicu
if _csv_path is not None and not getattr(app.state, "dataset_loaded", False):
    raw_df = app_loader.load_raw_csv(_csv_path)
    cleaned_df = app_loader.clean_news_dataframe(raw_df)
    title_keys, title_records = app_loader.sort_news_records(cleaned_df, "title")
    date_keys, date_records = app_loader.sort_news_records(cleaned_df, "date")

    app.state.title_keys = title_keys
    app.state.title_records = title_records
    app.state.date_keys = date_keys
    app.state.date_records = date_records
    app.state.total = len(title_keys)
    app.state.date_min = date_keys[0] if date_keys else ""
    app.state.date_max = date_keys[-1] if date_keys else ""
    app.state.dataset_loaded = app.state.total > 0
