"""Owner: Anggota 2 (Benchmark & API)

Helper dan dependency bersama untuk mengakses dataset yang dimuat di `app.state`.
"""

from dataclasses import dataclass
from typing import Any

from fastapi import HTTPException, Request

from app.data_state import ensure_dataset_loaded

DATASET_UNAVAILABLE_MESSAGE = (
    "Dataset belum tersedia di backend/data/raw/indonesian-news-title.csv"
)


@dataclass(frozen=True)
class DatasetState:
    """Snapshot referensi dataset terurut yang dimuat sekali saat startup."""

    title_keys: list[str]
    title_records: list[dict[str, str]]
    date_keys: list[str]
    date_records: list[dict[str, str]]
    total: int
    date_min: str
    date_max: str


def get_loaded_dataset(request: Request) -> DatasetState:
    """Ambil dataset dari `app.state`, memuatnya otomatis bila belum dimuat."""
    ensure_dataset_loaded(request.app)

    state: Any = request.app.state
    if not getattr(state, "dataset_loaded", False) or getattr(state, "total", 0) <= 0:
        raise HTTPException(status_code=503, detail=DATASET_UNAVAILABLE_MESSAGE)

    return DatasetState(
        title_keys=state.title_keys,
        title_records=state.title_records,
        date_keys=state.date_keys,
        date_records=state.date_records,
        total=state.total,
        date_min=state.date_min,
        date_max=state.date_max,
    )
