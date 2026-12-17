"""Owner: Anggota 2 (Benchmark & API)

Router untuk endpoint benchmark running time (GET /api/benchmark).
"""

from fastapi import APIRouter, Depends, HTTPException, Query

from app.benchmark.runner import export_benchmark_csv, run_benchmark
from app.config import DEFAULT_BENCHMARK_REPEAT, DEFAULT_BENCHMARK_SIZES, RESULTS_DIR
from app.routers.dependencies import DatasetState, get_loaded_dataset
from app.schemas import BenchmarkResponse, BenchmarkScenario, SearchMethod

router = APIRouter()


def _parse_sizes(sizes_str: str) -> list[int]:
    """Parse string ukuran n dipisahkan koma (mis. '10,100,1000') menjadi list[int]."""
    try:
        parsed = [int(item.strip()) for item in sizes_str.split(",") if item.strip()]
    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail="Parameter 'sizes' harus berupa bilangan bulat dipisahkan koma.",
        ) from exc

    if not parsed or any(n <= 0 for n in parsed):
        raise HTTPException(
            status_code=422,
            detail="Setiap ukuran n pada 'sizes' harus lebih besar dari 0.",
        )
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
    dataset: DatasetState = Depends(get_loaded_dataset),
) -> BenchmarkResponse:
    """Jalankan benchmark Binary Search Iteratif vs Rekursif pada variasi ukuran n."""
    parsed_sizes = _parse_sizes(sizes)
    if any(n > dataset.total for n in parsed_sizes):
        raise HTTPException(
            status_code=422,
            detail=f"Ukuran n maksimal {dataset.total}.",
        )

    rows = run_benchmark(
        sorted_keys=dataset.title_keys,
        sizes=parsed_sizes,
        method=method,
        scenario=scenario,
        repeat=repeat,
    )

    csv_path = RESULTS_DIR / f"benchmark_{scenario}_{method}.csv"
    export_benchmark_csv(rows, csv_path)

    return BenchmarkResponse(
        scenario=scenario,
        repeat=repeat,
        rows=rows,
    )
