"""Owner: Anggota 1 (Algoritma & Data)

Fungsi batas bawah (lower_bound) dan batas atas (upper_bound) berbasis Binary Search
versi iteratif dan rekursif untuk mendukung pencarian rentang tanggal publikasi dan
pencarian prefix judul berita.
"""

import re
from collections.abc import Callable, Sequence
from typing import Any, Literal

BoundMethod = Literal["iterative", "recursive"]
BoundFn = Callable[[Sequence[Any], Any], tuple[int, int]]


def lower_bound(arr: Sequence[Any], target: Any) -> tuple[int, int]:
    """Temukan indeks pertama pada `arr` terurut di mana `arr[i] >= target` secara iteratif.

    Args:
        arr: Sequence terurut menaik.
        target: Nilai batas bawah yang dicari.

    Returns:
        Tuple `(index, steps)` di mana `index` berada pada rentang `[0, len(arr)]`.
    """
    low = 0
    high = len(arr)
    steps = 0

    while low < high:
        steps += 1
        mid = (low + high) // 2
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid

    return low, steps


def upper_bound(arr: Sequence[Any], target: Any) -> tuple[int, int]:
    """Temukan indeks pertama pada `arr` terurut di mana `arr[i] > target` secara iteratif.

    Args:
        arr: Sequence terurut menaik.
        target: Nilai batas atas yang dicari.

    Returns:
        Tuple `(index, steps)` di mana `index` berada pada rentang `[0, len(arr)]`.
    """
    low = 0
    high = len(arr)
    steps = 0

    while low < high:
        steps += 1
        mid = (low + high) // 2
        if arr[mid] <= target:
            low = mid + 1
        else:
            high = mid

    return low, steps


def lower_bound_recursive(
    arr: Sequence[Any],
    target: Any,
    low: int = 0,
    high: int | None = None,
) -> tuple[int, int]:
    """Temukan indeks pertama pada `arr` terurut di mana `arr[i] >= target` secara rekursif.

    Menggunakan parameter indeks `low` dan `high` tanpa slicing list agar tetap O(log n).
    """
    if high is None:
        high = len(arr)

    if low >= high:
        return low, 0

    mid = (low + high) // 2
    if arr[mid] < target:
        index, sub_steps = lower_bound_recursive(arr, target, mid + 1, high)
    else:
        index, sub_steps = lower_bound_recursive(arr, target, low, mid)

    return index, 1 + sub_steps


def upper_bound_recursive(
    arr: Sequence[Any],
    target: Any,
    low: int = 0,
    high: int | None = None,
) -> tuple[int, int]:
    """Temukan indeks pertama pada `arr` terurut di mana `arr[i] > target` secara rekursif.

    Menggunakan parameter indeks `low` dan `high` tanpa slicing list agar tetap O(log n).
    """
    if high is None:
        high = len(arr)

    if low >= high:
        return low, 0

    mid = (low + high) // 2
    if arr[mid] <= target:
        index, sub_steps = upper_bound_recursive(arr, target, mid + 1, high)
    else:
        index, sub_steps = upper_bound_recursive(arr, target, low, mid)

    return index, 1 + sub_steps


_BOUND_METHODS: dict[BoundMethod, tuple[BoundFn, BoundFn]] = {
    "iterative": (lower_bound, upper_bound),
    "recursive": (lower_bound_recursive, upper_bound_recursive),
}


def _select_bound_fns(method: BoundMethod) -> tuple[BoundFn, BoundFn]:
    """Pilih pasangan fungsi `(lower_bound, upper_bound)` sesuai metode."""
    if method not in _BOUND_METHODS:
        raise ValueError(f"Metode bound tidak valid: {method!r}. Gunakan 'iterative' atau 'recursive'.")
    return _BOUND_METHODS[method]


def find_prefix_range(
    sorted_titles: Sequence[str],
    prefix: str,
    method: BoundMethod = "iterative",
) -> tuple[int, int, int]:
    """Temukan rentang indeks `[start, end)` judul yang diawali `prefix` (case-insensitive).

    Jika `prefix` kosong setelah normalisasi (`strip().lower()`), kembalikan `(0, 0, 0)`.

    Returns:
        Tuple `(start_idx, end_idx, total_steps)`.
    """
    lb_fn, ub_fn = _select_bound_fns(method)
    # Samakan dengan kunci judul di loader: huruf kecil, tanpa tanda baca di awal.
    normalized = re.sub(r"^[\W_]+", "", prefix.strip().lower())
    if not normalized or not sorted_titles:
        return 0, 0, 0

    start_idx, start_steps = lb_fn(sorted_titles, normalized)
    end_idx, end_steps = ub_fn(sorted_titles, f"{normalized}\U0010ffff")
    return start_idx, end_idx, start_steps + end_steps


def find_date_range(
    sorted_dates: Sequence[str],
    start_date: str,
    end_date: str | None = None,
    method: BoundMethod = "iterative",
) -> tuple[int, int, int]:
    """Temukan rentang indeks `[start, end)` berita pada tanggal atau rentang tanggal tertentu.

    Jika `end_date is None`, mencari satu tanggal spesifik (`end_date = start_date`).
    Jika `start_date > end_date` atau input tanggal kosong, kembalikan `(0, 0, 0)`.

    Returns:
        Tuple `(start_idx, end_idx, total_steps)`.
    """
    lb_fn, ub_fn = _select_bound_fns(method)
    start_norm = start_date.strip()
    end_norm = (start_date if end_date is None else end_date).strip()

    if not start_norm or not end_norm or start_norm > end_norm or not sorted_dates:
        return 0, 0, 0

    start_idx, start_steps = lb_fn(sorted_dates, start_norm)
    end_idx, end_steps = ub_fn(sorted_dates, end_norm)
    return start_idx, end_idx, start_steps + end_steps