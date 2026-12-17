"""Owner: Anggota 2 (Benchmark & API)

Router untuk endpoint pencarian berita (GET /api/search).
"""

from collections.abc import Sequence
from functools import partial
import re

from fastapi import APIRouter, Depends, HTTPException, Query

from app.algorithms import (
    BoundMethod,
    find_date_range,
    find_prefix_range,
    lower_bound,
    lower_bound_recursive,
)
from app.benchmark.runner import measure_average_ns, sample_evenly_with_records
from app.routers.dependencies import DatasetState, get_loaded_dataset
from app.schemas import NewsItem, SearchMethod, SearchResponse

router = APIRouter()

DATE_QUERY_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MAX_SEARCH_RESULTS = 50
SEARCH_TIMING_REPEAT = 200


def _run_range_and_lower_steps(
    keys: Sequence[str],
    query: str,
    is_date: bool,
    method: BoundMethod,
) -> tuple[int, int, int]:
    """Jalankan pencarian rentang dan hitung jumlah langkah lower_bound."""
    if is_date:
        start, end, _ = find_date_range(keys, query, method=method)
        lb_target = query.strip()
    else:
        start, end, _ = find_prefix_range(keys, query, method=method)
        lb_target = re.sub(r"^[\W_]+", "", query.strip().lower())

    if not lb_target or not keys:
        return start, end, 0

    lb_fn = lower_bound if method == "iterative" else lower_bound_recursive
    _, steps = lb_fn(keys, lb_target)
    return start, end, steps


@router.get("/search", response_model=SearchResponse)
def search_news(
    q: str = Query(..., min_length=1, description="Kata kunci prefix judul atau tanggal berita"),
    method: SearchMethod = Query(
        default="iterative",
        description="Metode Binary Search: iterative, recursive, atau both",
    ),
    n: int | None = Query(
        default=None,
        ge=1,
        description="Jumlah data yang dipakai (diambil merata dari dataset terurut; default seluruh data)",
    ),
    dataset: DatasetState = Depends(get_loaded_dataset),
) -> SearchResponse:
    """Cari berita menggunakan Binary Search Iteratif dan/atau Rekursif."""
    if n is not None and n > dataset.total:
        raise HTTPException(
            status_code=422,
            detail=f"Ukuran n maksimal {dataset.total}.",
        )

    is_date = DATE_QUERY_PATTERN.fullmatch(q.strip()) is not None
    keys = dataset.date_keys if is_date else dataset.title_keys
    records = dataset.date_records if is_date else dataset.title_records

    if n is not None:
        sub_keys, sub_records = sample_evenly_with_records(keys, records, n)
    else:
        sub_keys, sub_records = keys, records

    if method == "both":
        start, end, steps = _run_range_and_lower_steps(sub_keys, q, is_date, "iterative")
        rec_start, rec_end, rec_steps = _run_range_and_lower_steps(
            sub_keys, q, is_date, "recursive"
        )
        if (start, end, steps) != (rec_start, rec_end, rec_steps):
            raise HTTPException(
                status_code=500,
                detail="Hasil iteratif dan rekursif tidak konsisten",
            )
        measured_method: BoundMethod = "iterative"
    else:
        start, end, steps = _run_range_and_lower_steps(sub_keys, q, is_date, method)
        measured_method = method

    range_fn = find_date_range if is_date else find_prefix_range
    time_ns = measure_average_ns(
        partial(range_fn, method=measured_method),
        sub_keys,
        [q] * SEARCH_TIMING_REPEAT,
        repeat=SEARCH_TIMING_REPEAT,
    )

    total_matches = end - start
    matched_records = sub_records[start : min(end, start + MAX_SEARCH_RESULTS)]
    results = [NewsItem(**item) for item in matched_records]

    return SearchResponse(
        query=q,
        method=method,
        results=results,
        total=total_matches,
        steps=steps,
        time_ns=time_ns,
    )
