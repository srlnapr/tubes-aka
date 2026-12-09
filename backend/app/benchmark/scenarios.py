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


def pick_best_target(sorted_arr: Sequence[T]) -> T:
    """Ambil elemen tepat di tengah array untuk skenario best-case O(1).

    TODO (Anggota 2):
    - Validasi array tidak kosong.
    - Kembalikan elemen pada indeks (len(sorted_arr) - 1) // 2.
    """
    raise NotImplementedError("TODO: Implementasikan pick_best_target oleh Anggota 2")


def pick_average_targets(
    sorted_arr: Sequence[T],
    count: int,
    seed: int = 42,
) -> list[T]:
    """Pilih sejumlah target secara acak dari array untuk skenario average-case O(log n).

    TODO (Anggota 2):
    - Gunakan random.Random(seed) agar eksperimen reproducible untuk laporan.
    - Kembalikan list berisi `count` elemen yang diambil secara acak dari `sorted_arr`.
    """
    raise NotImplementedError("TODO: Implementasikan pick_average_targets oleh Anggota 2")


def pick_worst_target(sorted_arr: Sequence[str]) -> str:
    """Hasilkan target yang dijamin tidak ada di array untuk skenario worst-case O(log n).

    TODO (Anggota 2):
    - Kembalikan nilai string sentinel yang pasti tidak ada di `sorted_arr`
      (mis. string yang lebih besar dari elemen terakhir atau tidak pernah muncul di dataset).
    """
    raise NotImplementedError("TODO: Implementasikan pick_worst_target oleh Anggota 2")


def get_scenario_targets(
    sorted_arr: Sequence[str],
    scenario: BenchmarkScenario,
    repeat: int,
    seed: int = 42,
) -> list[str]:
    """Kembalikan daftar target sepanjang `repeat` sesuai skenario yang diminta.

    TODO (Anggota 2):
    - Dispatch ke pick_best_target / pick_average_targets / pick_worst_target sesuai `scenario`.
    """
    raise NotImplementedError("TODO: Implementasikan get_scenario_targets oleh Anggota 2")
