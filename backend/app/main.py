"""Owner: Anggota 2 (Benchmark & API)

Entrypoint aplikasi FastAPI, konfigurasi CORS, dan registrasi router.
Jalankan dengan: uvicorn app.main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import CORS_ORIGINS
from app.routers import benchmark, search

app = FastAPI(
    title="Tubes AKA — Binary Search News API",
    description="API perbandingan Binary Search Iteratif vs Rekursif pada dataset judul berita Indonesia.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# TODO: Tambahkan lifespan event untuk memuat & mengurutkan dataset sekali di awal
# menggunakan app.data.loader agar proses load/sort tidak ikut terukur saat search/benchmark.

app.include_router(search.router, prefix="/api", tags=["Search"])
app.include_router(benchmark.router, prefix="/api", tags=["Benchmark"])


@app.get("/", tags=["Health"])
def root() -> dict[str, str]:
    """Endpoint pengecekan status server."""
    return {"status": "ok", "message": "Binary Search AKA API is running"}
