"""Owner: Anggota 2 (Benchmark & API)

Engine pengukuran running time Binary Search Iteratif vs Rekursif
menggunakan time.perf_counter_ns() dengan pengulangan (repeat) dan rata-rata.
"""

from collections.abc import Callable, Sequence
from pathlib import Path
import time
from typing import TypeVar

from app.schemas import BenchmarkRow, BenchmarkScenario, SearchMethod

T = TypeVar("T")


def measure_average_ns(
    search_fn: Callable[[Sequence[T], T], tuple[int, int]],
    arr: Sequence[T],
    targets: Sequence[T],
    repeat: int = 1000,
) -> float:
    """Ukur rata-rata waktu eksekusi (nanodetik) fungsi pencarian selama `repeat` kali.

    TODO (Anggota 2):
    - Pastikan pemilihan target dan persiapan subarray dilakukan SEBELUM pengukuran waktu.
    - Lakukan warm-up singkat (opsional) agar hasil pengukuran lebih stabil.
    - Gunakan time.perf_counter_ns() untuk mencatat selisih waktu tiap iterasi (atau total loop / repeat).
    - Kembalikan nilai rata-rata waktu dalam satuan nanodetik (float).
    """
    raise NotImplementedError("TODO: Implementasikan measure_average_ns oleh Anggota 2")


def run_benchmark(
    sorted_keys: Sequence[T],
    sizes: Sequence[int],
    method: SearchMethod = "both",
    scenario: BenchmarkScenario = "average",
    repeat: int = 1000,
) -> list[BenchmarkRow]:
    """Jalankan benchmark pada berbagai ukuran n untuk metode dan skenario terpilih.

    TODO (Anggota 2):
    - Untuk setiap n dalam `sizes`, ambil irisan/prefix `sub_arr = sorted_keys[:n]` SEBELUM timer dimulai.
    - Hasilkan target uji menggunakan app.benchmark.scenarios.get_scenario_targets(...).
    - Jika method in ("iterative", "both"), ukur binary_search_iterative dengan measure_average_ns.
    - Jika method in ("recursive", "both"), ukur binary_search_recursive dengan measure_average_ns.
    - Kembalikan list[BenchmarkRow] sesuai urutan `sizes`.
    """
    raise NotImplementedError("TODO: Implementasikan run_benchmark oleh Anggota 2")


def export_benchmark_csv(rows: Sequence[BenchmarkRow], output_path: Path) -> Path:
    """Simpan hasil benchmark ke file CSV di backend/results/ untuk bahan laporan.

    TODO (Anggota 2):
    - Tulis kolom: n, iterative_ns, recursive_ns ke `output_path` menggunakan csv atau pandas.
    - Pastikan direktori parent tersedia dan kembalikan `output_path`.
    """
    raise NotImplementedError("TODO: Implementasikan export_benchmark_csv oleh Anggota 2")
