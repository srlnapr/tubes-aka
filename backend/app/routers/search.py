"""Owner: Anggota 2 (Benchmark & API)

Router untuk endpoint pencarian berita (GET /api/search).
Sementara mengembalikan data dummy sesuai docs/api-contract.md agar server bisa dijalankan.
"""

from fastapi import APIRouter, Query

from app.schemas import NewsItem, SearchMethod, SearchResponse

router = APIRouter()


@router.get("/search", response_model=SearchResponse)
def search_news(
    q: str = Query(..., min_length=1, description="Kata kunci prefix judul atau tanggal berita"),
    method: SearchMethod = Query(
        default="iterative",
        description="Metode Binary Search: iterative, recursive, atau both",
    ),
) -> SearchResponse:
    """Cari berita menggunakan Binary Search Iteratif dan/atau Rekursif.

    TODO (Anggota 2):
    - Ambil dataset yang sudah terurut dari cache in-memory (app.data.loader).
    - Deteksi apakah `q` berupa tanggal (YYYY-MM-DD) atau prefix judul berita.
    - Panggil fungsi pencarian dari app.algorithms (iterative / recursive / bounds).
    - Ukur waktu eksekusi pencarian (hanya algoritma, tanpa I/O) memakai time.perf_counter_ns().
    - Jika method == "both", jalankan keduanya dan pastikan hasilnya konsisten.
    - Kembalikan hasil sebenarnya menggantikan data dummy di bawah ini.
    """
    dummy_results = [
        NewsItem(
            title=f"[Dummy] Contoh Berita Terkait '{q}' — Ekonomi Digital Indonesia",
            date="2023-05-10",
            url="https://example.com/berita/dummy-1",
            category="ekonomi",
        ),
        NewsItem(
            title=f"[Dummy] Perkembangan '{q}' pada Sektor Teknologi Nasional",
            date="2023-05-12",
            url="https://example.com/berita/dummy-2",
            category="teknologi",
        ),
    ]

    return SearchResponse(
        query=q,
        method=method,
        results=dummy_results,
        steps=10,
        time_ns=1250.0,
    )
