"""Owner: Anggota 1 (Algoritma & Data)

Implementasi Binary Search versi ITERATIF dengan kompleksitas waktu O(log n)
dan kompleksitas ruang O(1).
"""

from collections.abc import Sequence
from typing import Any


def binary_search_iterative(arr: Sequence[Any], target: Any) -> tuple[int, int]:
    """Cari `target` pada sequence terurut `arr` secara iteratif.

    Args:
        arr: Sequence elemen yang sudah diurutkan menaik (ascending).
        target: Nilai kunci yang dicari (mis. judul berita atau tanggal).

    Returns:
        Tuple `(index, steps)`:
        - `index`: Indeks elemen yang cocok jika ditemukan, atau `-1` jika tidak ada.
        - `steps`: Jumlah iterasi/perbandingan yang dilakukan.
    """
    low = 0
    high = len(arr) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        mid_val = arr[mid]

        if mid_val == target:
            return mid, steps
        if mid_val < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps