"""Owner: Anggota 2 (Benchmark & API)

Engine pengukuran running time Binary Search Iteratif vs Rekursif
menggunakan time.perf_counter_ns() dengan pengulangan (repeat) dan rata-rata.
"""

from collections.abc import Callable, Sequence
import csv
import gc
from pathlib import Path
import time
from typing import Any, TypeVar

from app.algorithms import binary_search_iterative, binary_search_recursive
from app.benchmark.scenarios import get_scenario_targets
from app.schemas import BenchmarkRow, BenchmarkScenario, SearchMethod

T = TypeVar("T")
R = TypeVar("R")

WARMUP_CALLS = 50


def sample_evenly(keys: Sequence[T], n: int) -> Sequence[T]:
    """Ambil sub-array terurut berukuran `n` secara merata dari `keys`."""
    total = len(keys)
    if n <= 0 or n > total:
        raise ValueError(f"Ukuran n harus antara 1 dan {total}.")
    if n == total:
        return keys
    return [keys[(i * total) // n] for i in range(n)]


def sample_evenly_with_records(
    keys: Sequence[T],
    records: Sequence[R],
    n: int,
) -> tuple[Sequence[T], Sequence[R]]:
    """Ambil sub-array `keys` dan `records` sejajar berukuran `n` secara merata."""
    total = len(keys)
    if total != len(records):
        raise ValueError("Panjang keys dan records harus sama.")
    if n <= 0 or n > total:
        raise ValueError(f"Ukuran n harus antara 1 dan {total}.")
    if n == total:
        return keys, records

    indices = [(i * total) // n for i in range(n)]
    return [keys[idx] for idx in indices], [records[idx] for idx in indices]


def measure_average_ns(
    search_fn: Callable[[Sequence[T], Any], Any],
    arr: Sequence[T],
    targets: Sequence[Any],
    repeat: int = 1000,
) -> float:
    """Ukur rata-rata waktu eksekusi (nanodetik) fungsi pencarian selama `repeat` kali."""
    if repeat <= 0:
        raise ValueError("Parameter repeat harus lebih besar dari 0.")
    if not targets:
        raise ValueError("Daftar target tidak boleh kosong.")

    if len(targets) == repeat:
        eval_targets = targets
    elif len(targets) > repeat:
        eval_targets = targets[:repeat]
    else:
        target_count = len(targets)
        eval_targets = [targets[i % target_count] for i in range(repeat)]

    warmup_count = min(WARMUP_CALLS, repeat)
    for i in range(warmup_count):
        search_fn(arr, eval_targets[i])

    gc_was_enabled = gc.isenabled()
    gc.disable()
    try:
        start_ns = time.perf_counter_ns()
        for target in eval_targets:
            search_fn(arr, target)
        elapsed_ns = time.perf_counter_ns() - start_ns
    finally:
        if gc_was_enabled:
            gc.enable()

    return elapsed_ns / repeat


def run_benchmark(
    sorted_keys: Sequence[str],
    sizes: Sequence[int],
    method: SearchMethod = "both",
    scenario: BenchmarkScenario = "average",
    repeat: int = 1000,
) -> list[BenchmarkRow]:
    """Jalankan benchmark pada berbagai ukuran n untuk metode dan skenario terpilih."""
    rows: list[BenchmarkRow] = []

    for n in sizes:
        sub_arr = sample_evenly(sorted_keys, n)
        targets = get_scenario_targets(sub_arr, scenario=scenario, repeat=repeat)

        iterative_ns = (
            measure_average_ns(binary_search_iterative, sub_arr, targets, repeat=repeat)
            if method in ("iterative", "both")
            else None
        )
        recursive_ns = (
            measure_average_ns(binary_search_recursive, sub_arr, targets, repeat=repeat)
            if method in ("recursive", "both")
            else None
        )

        rows.append(
            BenchmarkRow(
                n=n,
                iterative_ns=iterative_ns,
                recursive_ns=recursive_ns,
            )
        )

    return rows


def export_benchmark_csv(rows: Sequence[BenchmarkRow], output_path: Path) -> Path:
    """Simpan hasil benchmark ke file CSV di backend/results/ untuk bahan laporan."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["n", "iterative_ns", "recursive_ns"])
        for row in rows:
            writer.writerow([row.n, row.iterative_ns, row.recursive_ns])
    return output_path
