"""Owner: Anggota 2 (Benchmark & API)

Model Pydantic untuk validasi request dan serialisasi response API.
Format field wajib mengikuti kontrak di docs/api-contract.md.
"""

from typing import Literal

from pydantic import BaseModel, Field

SearchMethod = Literal["iterative", "recursive", "both"]
BenchmarkScenario = Literal["best", "average", "worst"]


class NewsItem(BaseModel):
    """Representasi satu item berita dari dataset."""

    title: str = Field(..., description="Judul berita")
    date: str = Field(..., description="Tanggal publikasi berita (mis. YYYY-MM-DD)")
    url: str = Field(..., description="URL sumber berita")
    category: str = Field(..., description="Kategori berita")


class InfoResponse(BaseModel):
    """Response untuk endpoint GET /api/info."""

    total: int = Field(..., ge=0, description="Total baris berita yang dimuat")
    date_min: str = Field(..., description="Tanggal berita paling awal (YYYY-MM-DD)")
    date_max: str = Field(..., description="Tanggal berita paling akhir (YYYY-MM-DD)")


class SearchResponse(BaseModel):
    """Response untuk endpoint GET /api/search."""

    query: str = Field(..., description="Kata kunci atau tanggal yang dicari")
    method: SearchMethod = Field(..., description="Metode pencarian yang digunakan")
    results: list[NewsItem] = Field(default_factory=list, description="Daftar berita hasil pencarian")
    total: int | None = Field(default=None, ge=0, description="Jumlah total berita yang cocok")
    steps: int = Field(..., ge=0, description="Jumlah langkah perbandingan algoritma")
    time_ns: float = Field(..., ge=0, description="Waktu eksekusi pencarian dalam nanodetik")


class BenchmarkRow(BaseModel):
    """Satu baris hasil benchmark untuk ukuran input n tertentu."""

    n: int = Field(..., gt=0, description="Ukuran array input")
    iterative_ns: float | None = Field(
        default=None,
        description="Rata-rata waktu Binary Search Iteratif (nanodetik), None jika tidak diuji",
    )
    recursive_ns: float | None = Field(
        default=None,
        description="Rata-rata waktu Binary Search Rekursif (nanodetik), None jika tidak diuji",
    )


class BenchmarkResponse(BaseModel):
    """Response untuk endpoint GET /api/benchmark."""

    scenario: BenchmarkScenario = Field(..., description="Skenario uji: best, average, atau worst")
    repeat: int = Field(..., gt=0, description="Jumlah pengulangan pengukuran per ukuran n")
    rows: list[BenchmarkRow] = Field(default_factory=list, description="Hasil pengukuran tiap ukuran n")
