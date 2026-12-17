"""Owner: Anggota 2 (Benchmark & API)

Generator skenario target untuk pengujian Binary Search:
- best: target berada tepat di indeks tengah (ditemukan dalam 1 langkah).
- average: target dipilih acak dari elemen yang ada pada array.
- worst: target tidak ada di dalam array (pencarian sampai ruang pencarian habis).
"""

from collections.abc import Sequence
import random
from typing import TypeVar

from app.schemas import BenchmarkScenario

T = TypeVar("T")

_WORST_SENTINEL = "\U0010ffff"


def _validate_non_empty(sorted_arr: Sequence[object]) -> None:
    """Pastikan sequence input tidak kosong sebelum memilih target."""
    if not sorted_arr:
        raise ValueError("Array input tidak boleh kosong.")


def pick_best_target(sorted_arr: Sequence[T]) -> T:
    """Ambil elemen tepat di tengah array untuk skenario best-case O(1)."""
    _validate_non_empty(sorted_arr)
    return sorted_arr[(len(sorted_arr) - 1) // 2]


def pick_average_targets(
    sorted_arr: Sequence[T],
    count: int,
    seed: int = 42,
) -> list[T]:
    """Pilih sejumlah target secara acak dari array untuk skenario average-case O(log n)."""
    _validate_non_empty(sorted_arr)
    if count < 0:
        raise ValueError("Jumlah target tidak boleh negatif.")
    if count == 0:
        return []

    rng = random.Random(seed)
    return rng.choices(sorted_arr, k=count)


def pick_worst_target(sorted_arr: Sequence[str]) -> str:
    """Hasilkan target string sentinel yang dijamin tidak ada di array untuk skenario worst-case."""
    if sorted_arr and sorted_arr[-1] >= _WORST_SENTINEL:
        return f"{sorted_arr[-1]}{_WORST_SENTINEL}"
    return _WORST_SENTINEL


def get_scenario_targets(
    sorted_arr: Sequence[str],
    scenario: BenchmarkScenario,
    repeat: int,
    seed: int = 42,
) -> list[str]:
    """Kembalikan daftar target sepanjang `repeat` sesuai skenario yang diminta."""
    _validate_non_empty(sorted_arr)
    if repeat < 0:
        raise ValueError("Jumlah pengulangan (repeat) tidak boleh negatif.")
    if repeat == 0:
        return []

    if scenario == "best":
        return [pick_best_target(sorted_arr)] * repeat
    if scenario == "average":
        return pick_average_targets(sorted_arr, repeat, seed=seed)
    if scenario == "worst":
        return [pick_worst_target(sorted_arr)] * repeat

    raise ValueError(f"Skenario benchmark tidak valid: {scenario!r}")
