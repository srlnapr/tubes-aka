"""Vercel Python ASGI entrypoint untuk FastAPI backend."""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.data_state import ensure_dataset_loaded  # noqa: E402
from app.main import app  # noqa: E402

ensure_dataset_loaded(app)
