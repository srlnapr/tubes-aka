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

    TODO (Anggota 1):
    - Inisialisasi `low = 0`, `high = len(arr) - 1`, `steps = 0`.
    - Selama `low <= high`:
      - Increment `steps`.
      - Hitung `mid = (low + high) // 2`.
      - Bandingkan `arr[mid]` dengan `target` dan perbarui `low`/`high` atau kembalikan `(mid, steps)`.
    - Jika tidak ditemukan, kembalikan `(-1, steps)`.
    """
    raise NotImplementedError("TODO: Implementasikan binary_search_iterative oleh Anggota 1")
