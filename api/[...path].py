"""Vercel Python ASGI entrypoint untuk FastAPI backend."""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.data.loader import clean_news_dataframe, load_raw_csv, sort_news_records  # noqa: E402
from app.main import app  # noqa: E402


def _ensure_dataset_loaded() -> None:
    """Muat dataset sekali saat cold start (antisipasi bila ASGI lifespan tidak dipicu)."""
    if getattr(app.state, "dataset_loaded", False) and getattr(app.state, "total", 0) > 0:
        return
    try:
        raw_df = load_raw_csv()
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
