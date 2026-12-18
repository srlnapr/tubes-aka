"""Owner: Anggota 2 (Benchmark & API)

Unit & integration tests untuk FastAPI endpoints (/api/info, /api/search, /api/benchmark)
serta modul benchmark (scenarios & runner) menggunakan TestClient.
"""

from collections.abc import Iterator
import csv
import gzip
import math
from pathlib import Path
import shutil

from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

from app import config as app_config
from app.algorithms import binary_search_iterative, binary_search_recursive
from app.benchmark.scenarios import get_scenario_targets, pick_best_target, pick_worst_target
from app.data import loader
from app.main import app
from app.routers import benchmark as benchmark_router
from app.routers.dependencies import get_loaded_dataset


def _write_sample_csv(csv_path: Path) -> None:
    """Buat dataset berita sintetis yang mencakup judul Erick Thohir dan tanggal 2020-04-03."""
    rows: list[tuple[str, str, str, str]] = [
        ("01/01/2020", "https://example.com/1", "Anggaran Infrastruktur Naik", "ekonomi"),
        ("04/03/2020", "https://example.com/2", "Erick Thohir Tunjuk Direksi Baru BUMN", "ekonomi"),
        ("04/03/2020", "https://example.com/3", "Erick Thohir Bahas Transformasi Digital", "nasional"),
        ("04/03/2020", "https://example.com/4", "Kebijakan Fiskal Kuartal Kedua", "ekonomi"),
        ("06/13/2020", "https://example.com/5", "Vaksinasi Nasional Terus Diperluas", "kesehatan"),
    ]
    for i in range(60):
        day = (i % 28) + 1
        month = (i % 2) + 1
        rows.append(
            (
                f"{month:02d}/{day:02d}/2020",
                f"https://example.com/berita-{i}",
                f"Berita Ekonomi Nasional Seri {i:03d}",
                "ekonomi" if i % 2 == 0 else "nasional",
            )
        )

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "url", "title", "category"])
        writer.writerows(rows)


@pytest.fixture()
def api_client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    """Siapkan TestClient dengan dataset sementara dan direktori results terisolasi."""
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    _write_sample_csv(raw_dir / loader.DEFAULT_RAW_CSV_NAME)

    results_dir = tmp_path / "results"
    monkeypatch.setattr(loader, "RAW_DATA_DIR", raw_dir)
    monkeypatch.setattr(benchmark_router, "RESULTS_DIR", results_dir)
    app.state.dataset_loaded = False

    with TestClient(app) as client:
        yield client


def test_missing_dataset_returns_503(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Server tetap hidup dan endpoint mengembalikan HTTP 503 jika CSV belum tersedia."""
    empty_raw_dir = tmp_path / "empty_raw"
    empty_raw_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(loader, "RAW_DATA_DIR", empty_raw_dir)
    app.state.dataset_loaded = False

    with TestClient(app) as client:
        health = client.get("/")
        assert health.status_code == 200

        expected_msg = "Dataset belum tersedia di backend/data/raw/indonesian-news-title.csv"
        for url in ("/api/info", "/api/search?q=ekonomi", "/api/benchmark?sizes=1,5"):
            res = client.get(url)
            assert res.status_code == 503
            assert res.json()["detail"] == expected_msg


def test_info_endpoint(api_client: TestClient) -> None:
    """GET /api/info mengembalikan total > 0 dan rentang tanggal terurut."""
    res = api_client.get("/api/info")
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 65
    assert data["date_min"] == "2020-01-01"
    assert data["date_max"] == "2020-06-13"


def test_search_by_title_prefix(api_client: TestClient) -> None:
    """Pencarian judul yang ada mengembalikan hasil, total > 0, dan steps logaritmik."""
    info = api_client.get("/api/info").json()
    total_data = info["total"]

    res = api_client.get("/api/search", params={"q": "erick thohir", "method": "iterative"})
    assert res.status_code == 200
    data = res.json()
    assert data["total"] > 0
    assert len(data["results"]) == data["total"]
    assert all(item["title"].lower().startswith("erick thohir") for item in data["results"])
    assert data["steps"] <= math.floor(math.log2(total_data)) + 2
    assert data["time_ns"] > 0


def test_search_by_date(api_client: TestClient) -> None:
    """Pencarian tanggal 2020-04-03 hanya mengembalikan berita dengan date == '2020-04-03'."""
    res = api_client.get("/api/search", params={"q": "2020-04-03", "method": "recursive"})
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 3
    assert len(data["results"]) == 3
    assert all(item["date"] == "2020-04-03" for item in data["results"])


def test_search_not_found(api_client: TestClient) -> None:
    """Pencarian yang tidak ada mengembalikan results kosong dan total 0."""
    res = api_client.get("/api/search", params={"q": "zzzzzz", "method": "iterative"})
    assert res.status_code == 200
    data = res.json()
    assert data["results"] == []
    assert data["total"] == 0


def test_search_method_both_consistent_and_optional_n(api_client: TestClient) -> None:
    """method=both konsisten antara iteratif & rekursif, dan parameter n membatasi ukuran data."""
    res_both = api_client.get("/api/search", params={"q": "berita ekonomi", "method": "both"})
    assert res_both.status_code == 200
    both_data = res_both.json()

    res_iter = api_client.get("/api/search", params={"q": "berita ekonomi", "method": "iterative"})
    assert res_iter.status_code == 200
    iter_data = res_iter.json()

    assert both_data["total"] == 60
    assert len(both_data["results"]) == 50  # Maksimal 50 hasil dikembalikan
    assert both_data["steps"] == iter_data["steps"]
    assert both_data["results"] == iter_data["results"]

    res_sub = api_client.get("/api/search", params={"q": "berita ekonomi", "method": "iterative", "n": 20})
    assert res_sub.status_code == 200
    assert res_sub.json()["total"] <= 20

    res_over = api_client.get("/api/search", params={"q": "berita", "n": 999999})
    assert res_over.status_code == 422


def test_benchmark_best_scenario_and_csv_export(
    api_client: TestClient,
    tmp_path: Path,
) -> None:
    """Benchmark scenario=best menghasilkan iterative_ns & recursive_ns > 0 dan menulis CSV."""
    res = api_client.get(
        "/api/benchmark",
        params={"sizes": "5,15,30", "method": "both", "scenario": "best", "repeat": 200},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["scenario"] == "best"
    assert data["repeat"] == 200
    assert len(data["rows"]) == 3
    for row in data["rows"]:
        assert row["iterative_ns"] is not None and row["iterative_ns"] > 0
        assert row["recursive_ns"] is not None and row["recursive_ns"] > 0

    csv_file = tmp_path / "results" / "benchmark_best_both.csv"
    assert csv_file.exists()
    with csv_file.open("r", encoding="utf-8") as f:
        reader = list(csv.reader(f))
    assert reader[0] == ["n", "iterative_ns", "recursive_ns"]
    assert len(reader) == 4


def test_benchmark_n_exceeds_total_returns_422(api_client: TestClient) -> None:
    """Benchmark dengan n lebih besar dari total mengembalikan 422."""
    total = api_client.get("/api/info").json()["total"]
    res = api_client.get(
        "/api/benchmark",
        params={"sizes": f"5,{total + 1}", "method": "both", "scenario": "average", "repeat": 50},
    )
    assert res.status_code == 422
    assert res.json()["detail"] == f"Ukuran n maksimal {total}."


def test_benchmark_method_iterative_sets_recursive_null(api_client: TestClient) -> None:
    """method=iterative mengembalikan recursive_ns bernilai null (None)."""
    res = api_client.get(
        "/api/benchmark",
        params={"sizes": "10,20", "method": "iterative", "scenario": "worst", "repeat": 100},
    )
    assert res.status_code == 200
    rows = res.json()["rows"]
    assert len(rows) == 2
    for row in rows:
        assert row["iterative_ns"] is not None and row["iterative_ns"] > 0
        assert row["recursive_ns"] is None


def test_scenario_targets_properties() -> None:
    """Verifikasi perilaku target best (1 langkah), average (reproducible), dan worst (sentinel)."""
    arr = [f"item-{i:03d}" for i in range(31)]

    best_target = pick_best_target(arr)
    idx_iter, steps_iter = binary_search_iterative(arr, best_target)
    idx_rec, steps_rec = binary_search_recursive(arr, best_target)
    assert idx_iter == 15 and steps_iter == 1
    assert idx_rec == 15 and steps_rec == 1

    avg_a = get_scenario_targets(arr, "average", repeat=10, seed=42)
    avg_b = get_scenario_targets(arr, "average", repeat=10, seed=42)
    assert len(avg_a) == 10
    assert avg_a == avg_b

    worst_target = pick_worst_target(arr)
    assert binary_search_iterative(arr, worst_target)[0] == -1
    assert binary_search_recursive(arr, worst_target)[0] == -1


def test_resolve_raw_csv_path_finds_gz_fallback(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """resolve_raw_csv_path() menemukan .csv.gz bila .csv tidak ada dan None bila kosong."""
    raw_dir = tmp_path / "raw_only_gz"
    raw_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(app_config, "RAW_DATA_DIR", raw_dir)

    assert app_config.resolve_raw_csv_path() is None

    csv_tmp = tmp_path / "sample.csv"
    _write_sample_csv(csv_tmp)
    gz_path = raw_dir / app_config.DEFAULT_RAW_CSV_GZ_NAME
    with csv_tmp.open("rb") as src, gzip.open(gz_path, "wb", compresslevel=9) as dst:
        shutil.copyfileobj(src, dst)

    assert app_config.resolve_raw_csv_path() == gz_path

    # Jika .csv juga ada, .csv diprioritaskan
    csv_path = raw_dir / app_config.DEFAULT_RAW_CSV_NAME
    shutil.copyfile(csv_tmp, csv_path)
    assert app_config.resolve_raw_csv_path() == csv_path


def test_get_loaded_dataset_lazy_loads_when_state_false(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """get_loaded_dataset memuat dataset otomatis dari .csv.gz saat app.state.dataset_loaded == False."""
    raw_dir = tmp_path / "lazy_raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    csv_tmp = tmp_path / "sample.csv"
    _write_sample_csv(csv_tmp)
    gz_path = raw_dir / app_config.DEFAULT_RAW_CSV_GZ_NAME
    with csv_tmp.open("rb") as src, gzip.open(gz_path, "wb", compresslevel=9) as dst:
        shutil.copyfileobj(src, dst)

    monkeypatch.setattr(loader, "RAW_DATA_DIR", raw_dir)

    fresh_app = FastAPI()
    fresh_app.state.dataset_loaded = False

    class _DummyRequest:
        app = fresh_app

    dataset = get_loaded_dataset(_DummyRequest())  # type: ignore[arg-type]
    assert dataset.total == 65
    assert dataset.date_min == "2020-01-01"
    assert dataset.date_max == "2020-06-13"
    assert fresh_app.state.dataset_loaded is True
