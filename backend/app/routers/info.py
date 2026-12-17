"""Owner: Anggota 2 (Benchmark & API)

Router untuk endpoint metadata dataset (GET /api/info).
"""

from fastapi import APIRouter, Depends

from app.routers.dependencies import DatasetState, get_loaded_dataset
from app.schemas import InfoResponse

router = APIRouter()


@router.get("/info", response_model=InfoResponse)
def get_dataset_info(
    dataset: DatasetState = Depends(get_loaded_dataset),
) -> InfoResponse:
    """Kembalikan jumlah total baris dataset dan rentang tanggal publikasi."""
    return InfoResponse(
        total=dataset.total,
        date_min=dataset.date_min,
        date_max=dataset.date_max,
    )
