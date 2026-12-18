"""Owner: Anggota 2 (Benchmark & API)

Entrypoint aplikasi FastAPI, konfigurasi CORS, dan registrasi router.
Jalankan dengan: uvicorn app.main:app --reload
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import CORS_ORIGINS
from app.data_state import ensure_dataset_loaded
from app.routers import benchmark, info, search


@asynccontextmanager
async def lifespan(fastapi_app: FastAPI) -> AsyncIterator[None]:
    """Muat, bersihkan, dan urutkan dataset sekali saat startup server."""
    ensure_dataset_loaded(fastapi_app)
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
