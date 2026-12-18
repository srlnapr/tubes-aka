"""Owner: Anggota 2 (Benchmark & API)

Pemuatan dataset yang idempoten dan thread-safe untuk FastAPI lifespan,
serverless cold start (Vercel), maupun pemuatan malas di dependency router.
"""

import threading

from fastapi import FastAPI

from app import config as app_config
from app.data import loader as app_loader

_LOAD_LOCK = threading.Lock()


def _set_empty_state(fastapi_app: FastAPI) -> None:
    """Set state dataset kosong saat file dataset tidak ditemukan."""
    fastapi_app.state.dataset_loaded = False
    fastapi_app.state.title_keys = []
    fastapi_app.state.title_records = []
    fastapi_app.state.date_keys = []
    fastapi_app.state.date_records = []
    fastapi_app.state.total = 0
    fastapi_app.state.date_min = ""
    fastapi_app.state.date_max = ""


def ensure_dataset_loaded(fastapi_app: FastAPI) -> bool:
    """Pastikan dataset sudah dimuat ke `fastapi_app.state` (aman dipanggil berulang kali)."""
    if getattr(fastapi_app.state, "dataset_loaded", False) and getattr(fastapi_app.state, "total", 0) > 0:
        return True

    with _LOAD_LOCK:
        if getattr(fastapi_app.state, "dataset_loaded", False) and getattr(fastapi_app.state, "total", 0) > 0:
            return True

        # Hormati monkeypatch pada loader.RAW_DATA_DIR (mis. pada unit test) bila berbeda dari config.
        raw_dir = (
            app_loader.RAW_DATA_DIR
            if app_loader.RAW_DATA_DIR != app_config.RAW_DATA_DIR
            else None
        )
        csv_path = app_config.resolve_raw_csv_path(raw_dir=raw_dir)
        if csv_path is None:
            _set_empty_state(fastapi_app)
            return False

        try:
            raw_df = app_loader.load_raw_csv(csv_path)
            cleaned_df = app_loader.clean_news_dataframe(raw_df)
            title_keys, title_records = app_loader.sort_news_records(cleaned_df, "title")
            date_keys, date_records = app_loader.sort_news_records(cleaned_df, "date")

            fastapi_app.state.title_keys = title_keys
            fastapi_app.state.title_records = title_records
            fastapi_app.state.date_keys = date_keys
            fastapi_app.state.date_records = date_records
            fastapi_app.state.total = len(title_keys)
            fastapi_app.state.date_min = date_keys[0] if date_keys else ""
            fastapi_app.state.date_max = date_keys[-1] if date_keys else ""
            fastapi_app.state.dataset_loaded = fastapi_app.state.total > 0
            return bool(fastapi_app.state.dataset_loaded)
        except FileNotFoundError:
            _set_empty_state(fastapi_app)
            return False
