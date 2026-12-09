"""Owner: Anggota 2 (Benchmark & API)

Router untuk endpoint benchmark running time (GET /api/benchmark).
Sementara mengembalikan data dummy sesuai docs/api-contract.md agar server bisa dijalankan.
"""

from fastapi import APIRouter, HTTPException, Query

from app.config import DEFAULT_BENCHMARK_REPEAT, DEFAULT_BENCHMARK_SIZES
from app.schemas import BenchmarkResponse, BenchmarkRow, BenchmarkScenario, SearchMethod

router = APIRouter()


def _parse_sizes(sizes_str: str) -> list[int]:
    """Parse string ukuran n dipisahkan koma (mis. '10,100,1000') menjadi list[int]."""
    try:
        parsed = [int(item.strip()) for item in sizes_str.split(",") if item.strip()]
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="Parameter 'sizes' harus berupa bilangan bulat dipisahkan koma.") from exc

    if not parsed or any(n <= 0 for n in parsed):
        raise HTTPException(status_code=422, detail="Setiap ukuran n pada 'sizes' harus lebih besar dari 0.")
    return parsed


@router.get("/benchmark", response_model=BenchmarkResponse)
def run_benchmark_endpoint(
    sizes: str = Query(
        default=",".join(str(n) for n in DEFAULT_BENCHMARK_SIZES),
        description="Daftar ukuran input n dipisahkan koma, contoh: 10,100,1000",
    ),
    method: SearchMethod = Query(
        default="both",
        description="Metode yang diukur: iterative, recursive, atau both",
    ),
    scenario: BenchmarkScenario = Query(
        default="average",
        description="Skenario uji: best, average, atau worst",
    ),
    repeat: int = Query(
        default=DEFAULT_BENCHMARK_REPEAT,
        ge=1,
        le=100000,
        description="Jumlah pengulangan pengukuran per ukuran n",
    ),
) -> BenchmarkResponse:
    """Jalankan benchmark Binary Search Iteratif vs Rekursif pada variasi ukuran n.

    TODO (Anggota 2):
    - Ambil array kunci terurut dari dataset (app.data.loader) yang sudah dimuat di awal.
    - Validasi agar setiap ukuran n tidak melebihi panjang dataset yang tersedia.
    - Panggil app.benchmark.runner.run_benchmark(...) dengan skenario dari app.benchmark.scenarios.
    - (Opsional) Simpan hasil benchmark ke CSV di backend/results/ untuk kebutuhan laporan.
    - Kembalikan hasil pengukuran aktual menggantikan data dummy di bawah ini.
    """
    parsed_sizes = _parse_sizes(sizes)

    dummy_rows: list[BenchmarkRow] = []
    for idx, n in enumerate(parsed_sizes, start=1):
        dummy_rows.append(
            BenchmarkRow(
                n=n,
                iterative_ns=round(500.0 + idx * 280.0, 2) if method in ("iterative", "both") else None,
                recursive_ns=round(750.0 + idx * 430.0, 2) if method in ("recursive", "both") else None,
            )
        )

    return BenchmarkResponse(
        scenario=scenario,
        repeat=repeat,
        rows=dummy_rows,
    )
