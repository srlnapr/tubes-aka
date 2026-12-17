"""Owner: Anggota 2 (Benchmark & API)

Entrypoint aplikasi FastAPI, konfigurasi CORS, dan registrasi router.
Jalankan dengan: uvicorn app.main:app --reload
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import CORS_ORIGINS
from app.data.loader import clean_news_dataframe, load_raw_csv, sort_news_records
from app.routers import benchmark, info, search


def _reset_dataset_state(fastapi_app: FastAPI) -> None:
    """Inisialisasi state dataset kosong sebelum atau saat CSV belum tersedia."""
    fastapi_app.state.dataset_loaded = False
    fastapi_app.state.title_keys = []
    fastapi_app.state.title_records = []
    fastapi_app.state.date_keys = []
    fastapi_app.state.date_records = []
    fastapi_app.state.total = 0
    fastapi_app.state.date_min = ""
    fastapi_app.state.date_max = ""


@asynccontextmanager
async def lifespan(fastapi_app: FastAPI) -> AsyncIterator[None]:
    """Muat, bersihkan, dan urutkan dataset sekali saat startup server."""
    _reset_dataset_state(fastapi_app)
    try:
        raw_df = load_raw_csv()
        cleaned_df = clean_news_dataframe(raw_df)
        title_keys, title_records = sort_news_records(cleaned_df, "title")
        date_keys, date_records = sort_news_records(cleaned_df, "date")

        fastapi_app.state.title_keys = title_keys
        fastapi_app.state.title_records = title_records
        fastapi_app.state.date_keys = date_keys
        fastapi_app.state.date_records = date_records
        fastapi_app.state.total = len(title_keys)
        fastapi_app.state.date_min = date_keys[0] if date_keys else ""
        fastapi_app.state.date_max = date_keys[-1] if date_keys else ""
        fastapi_app.state.dataset_loaded = fastapi_app.state.total > 0
    except FileNotFoundError:
        _reset_dataset_state(fastapi_app)

    yield


app = FastAPI(
    title="Tubes AKA — Binary Search News API",
    description="API perbandingan Binary Search Iteratif vs Rekursif pada dataset judul berita Indonesia.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(info.router, prefix="/api", tags=["Info"])
app.include_router(search.router, prefix="/api", tags=["Search"])
app.include_router(benchmark.router, prefix="/api", tags=["Benchmark"])


@app.get("/", tags=["Health"])
def root() -> dict[str, str]:
    """Endpoint pengecekan status server."""
    return {"status": "ok", "message": "Binary Search AKA API is running"}
