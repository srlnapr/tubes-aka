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

from app.config import DEFAULT_RAW_CSV_NAME, RAW_DATA_DIR  # noqa: E402
from app.data.loader import clean_news_dataframe, load_raw_csv, sort_news_records  # noqa: E402
from app.main import app  # noqa: E402

KAGGLE_DATASET_ZIP_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/ibamibrahim/indonesian-news-title"
)
TMP_CSV_PATH = Path("/tmp") / DEFAULT_RAW_CSV_NAME


def _resolve_csv_path() -> Path | None:
    """Cari CSV lokal hasil bundle; bila tidak ada (auto-deploy GitHub), unduh sekali ke /tmp."""
    bundled = RAW_DATA_DIR / DEFAULT_RAW_CSV_NAME
    if bundled.is_file():
        return bundled
    if TMP_CSV_PATH.is_file():
        return TMP_CSV_PATH

    try:
        req = urllib.request.Request(
            KAGGLE_DATASET_ZIP_URL,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = resp.read()
        with zipfile.ZipFile(BytesIO(payload)) as zf:
            csv_names = [name for name in zf.namelist() if name.lower().endswith(".csv")]
            if not csv_names:
                return None
            TMP_CSV_PATH.write_bytes(zf.read(csv_names[0]))
        return TMP_CSV_PATH
    except Exception:
        return None


def _ensure_dataset_loaded() -> None:
    """Muat dataset sekali saat cold start (antisipasi bila ASGI lifespan tidak dipicu)."""
    if getattr(app.state, "dataset_loaded", False) and getattr(app.state, "total", 0) > 0:
        return

    csv_path = _resolve_csv_path()
    if csv_path is None:
        app.state.dataset_loaded = False
        app.state.total = 0
        return

    try:
        raw_df = load_raw_csv(csv_path)
        cleaned_df = clean_news_dataframe(raw_df)
        title_keys, title_records = sort_news_records(cleaned_df, "title")
        date_keys, date_records = sort_news_records(cleaned_df, "date")

        app.state.title_keys = title_keys
        app.state.title_records = title_records
        app.state.date_keys = date_keys
        app.state.date_records = date_records
        app.state.total = len(title_keys)
        app.state.date_min = date_keys[0] if date_keys else ""
        app.state.date_max = date_keys[-1] if date_keys else ""
        app.state.dataset_loaded = app.state.total > 0
    except FileNotFoundError:
        app.state.dataset_loaded = False
        app.state.total = 0


_ensure_dataset_loaded()
