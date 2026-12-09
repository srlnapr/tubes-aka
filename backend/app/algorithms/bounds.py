"""Owner: Anggota 1 (Algoritma & Data)

Fungsi batas bawah (lower_bound) dan batas atas (upper_bound) berbasis Binary Search
untuk mendukung pencarian rentang tanggal publikasi dan pencarian prefix judul berita.
"""

from collections.abc import Sequence
from typing import Any


def lower_bound(arr: Sequence[Any], target: Any) -> tuple[int, int]:
    """Temukan indeks pertama pada `arr` terurut di mana `arr[i] >= target`.

    Args:
        arr: Sequence terurut menaik.
        target: Nilai batas bawah yang dicari.

    Returns:
        Tuple `(index, steps)` di mana `index` berada pada rentang `[0, len(arr)]`.

    TODO (Anggota 1):
    - Implementasikan binary search batas bawah (mirip bisect_left) tanpa slicing list.
    - Hitung dan kembalikan jumlah langkah `steps`.
    """
    raise NotImplementedError("TODO: Implementasikan lower_bound oleh Anggota 1")


def upper_bound(arr: Sequence[Any], target: Any) -> tuple[int, int]:
    """Temukan indeks pertama pada `arr` terurut di mana `arr[i] > target`.

    Args:
        arr: Sequence terurut menaik.
        target: Nilai batas atas yang dicari.

    Returns:
        Tuple `(index, steps)` di mana `index` berada pada rentang `[0, len(arr)]`.

    TODO (Anggota 1):
    - Implementasikan binary search batas atas (mirip bisect_right) tanpa slicing list.
    - Hitung dan kembalikan jumlah langkah `steps`.
    """
    raise NotImplementedError("TODO: Implementasikan upper_bound oleh Anggota 1")


def find_prefix_range(sorted_titles: Sequence[str], prefix: str) -> tuple[int, int, int]:
    """Temukan rentang indeks `[start, end)` judul yang diawali `prefix` (case-insensitive).

    TODO (Anggota 1):
    - Normalisasi `prefix` (mis. lowercase + strip) sesuai normalisasi saat sorting di loader.py.
    - Gunakan `lower_bound` untuk mencari batas awal `prefix`.
    - Gunakan `upper_bound` untuk batas akhir (mis. `prefix + '\\uffff'`) atau pembanding prefix.
    - Kembalikan `(start_idx, end_idx, total_steps)`.
    """
    raise NotImplementedError("TODO: Implementasikan find_prefix_range oleh Anggota 1")


def find_date_range(
    sorted_dates: Sequence[str],
    start_date: str,
    end_date: str | None = None,
) -> tuple[int, int, int]:
    """Temukan rentang indeks `[start, end)` berita pada tanggal atau rentang tanggal tertentu.

    TODO (Anggota 1):
    - Jika `end_date is None`, anggap mencari satu tanggal spesifik (`end_date = start_date`).
    - Gunakan `lower_bound(sorted_dates, start_date)` dan `upper_bound(sorted_dates, end_date)`.
    - Kembalikan `(start_idx, end_idx, total_steps)`.
    """
    raise NotImplementedError("TODO: Implementasikan find_date_range oleh Anggota 1")
