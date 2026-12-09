"""Owner: Anggota 1 (Algoritma & Data)

Implementasi Binary Search versi REKURSIF dengan kompleksitas waktu O(log n)
dan kompleksitas ruang O(log n) karena call stack rekursi.
"""

from collections.abc import Sequence
from typing import Any


def binary_search_recursive(
    arr: Sequence[Any],
    target: Any,
    low: int = 0,
    high: int | None = None,
) -> tuple[int, int]:
    """Cari `target` pada sequence terurut `arr` secara rekursif menggunakan indeks `low` dan `high`.

    CATATAN PENTING (WAJIB):
    Versi rekursif ini WAJIB menggunakan parameter indeks `low` dan `high`,
    BUKAN slicing list seperti `arr[:mid]` atau `arr[mid + 1:]`.
    Slicing list menyalin sebagian array pada setiap pemanggilan rekursif sehingga
    kompleksitas waktunya memburuk menjadi O(n) (bukan O(log n)) dan merusak validitas
    perbandingan dengan versi iteratif.

    Args:
        arr: Sequence elemen yang sudah diurutkan menaik (ascending).
        target: Nilai kunci yang dicari.
        low: Batas bawah indeks pencarian (inklusif), default `0`.
        high: Batas atas indeks pencarian (inklusif); jika `None`, inisialisasi ke `len(arr) - 1`.

    Returns:
        Tuple `(index, steps)`:
        - `index`: Indeks elemen yang cocok jika ditemukan, atau `-1` jika tidak ada.
        - `steps`: Total langkah/perbandingan yang dilakukan selama rekursi.

    TODO (Anggota 1):
    - Tangani nilai default `high = len(arr) - 1` saat pemanggilan awal (`high is None`).
    - Base case: jika `low > high`, kembalikan `(-1, 0)`.
    - Hitung `mid = (low + high) // 2`.
    - Jika `arr[mid] == target`, kembalikan `(mid, 1)`.
    - Jika `arr[mid] < target`, panggil rekursif pada `(arr, target, mid + 1, high)` dan tambahkan 1 ke `steps`.
    - Jika `arr[mid] > target`, panggil rekursif pada `(arr, target, low, mid - 1)` dan tambahkan 1 ke `steps`.
    """
    raise NotImplementedError("TODO: Implementasikan binary_search_recursive oleh Anggota 1")
