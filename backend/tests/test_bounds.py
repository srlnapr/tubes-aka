"""Owner: Anggota 1 (Algoritma & Data)

Unit test untuk lower_bound, upper_bound (iteratif & rekursif), find_prefix_range,
dan find_date_range (app.algorithms.bounds).
"""

import pytest

from app.algorithms.bounds import (
    find_date_range,
    find_prefix_range,
    lower_bound,
    lower_bound_recursive,
    upper_bound,
    upper_bound_recursive,
)


def test_lower_and_upper_bound_with_duplicates() -> None:
    """Uji lower_bound dan upper_bound (iteratif & rekursif) pada array dengan elemen duplikat."""
    arr = ["a", "b", "b", "b", "d", "e"]

    lb_idx, lb_steps = lower_bound(arr, "b")
    ub_idx, ub_steps = upper_bound(arr, "b")
    assert lb_idx == 1
    assert ub_idx == 4
    assert arr[lb_idx:ub_idx] == ["b", "b", "b"]
    assert lb_steps >= 1
    assert ub_steps >= 1
    assert lower_bound_recursive(arr, "b") == (lb_idx, lb_steps)
    assert upper_bound_recursive(arr, "b") == (ub_idx, ub_steps)

    # Nilai di antara elemen ('c') serta di luar batas bawah & atas
    for target in ("0", "a", "b", "c", "d", "e", "z"):
        assert lower_bound(arr, target) == lower_bound_recursive(arr, target)
        assert upper_bound(arr, target) == upper_bound_recursive(arr, target)

    # Array kosong
    assert lower_bound([], "a") == lower_bound_recursive([], "a") == (0, 0)
    assert upper_bound([], "a") == upper_bound_recursive([], "a") == (0, 0)


def test_find_prefix_range() -> None:
    """Uji pencarian rentang prefix judul berita (iteratif vs rekursif, case-insensitive)."""
    titles = [
        "ekonom prediksi inflasi turun",
        "ekonomi digital tumbuh pesat",
        "ekonomi kreatif dorong ekspor",
        "ekonomi syariah berkembang",
        "ekspor batu bara meningkat",
        "olahraga nasional raih emas",
    ]

    iter_res = find_prefix_range(titles, "  Ekonomi ", method="iterative")
    rec_res = find_prefix_range(titles, "  Ekonomi ", method="recursive")
    assert iter_res == rec_res
    start, end, steps = iter_res
    assert titles[start:end] == [
        "ekonomi digital tumbuh pesat",
        "ekonomi kreatif dorong ekspor",
        "ekonomi syariah berkembang",
    ]
    assert steps > 0

    # Prefix tidak ditemukan
    assert find_prefix_range(titles, "teknologi", method="iterative") == find_prefix_range(
        titles, "teknologi", method="recursive"
    )
    miss_start, miss_end, _ = find_prefix_range(titles, "teknologi", method="recursive")
    assert miss_start == miss_end

    # Prefix kosong atau array kosong
    assert find_prefix_range(titles, "   ", method="recursive") == (0, 0, 0)
    assert find_prefix_range([], "ekonomi", method="recursive") == (0, 0, 0)

    with pytest.raises(ValueError):
        find_prefix_range(titles, "ekonomi", method="invalid")  # type: ignore[arg-type]


def test_find_date_range() -> None:
    """Uji pencarian satu tanggal spesifik dan rentang tanggal (iteratif vs rekursif)."""
    dates = [
        "2020-02-24",
        "2020-02-26",
        "2020-02-26",
        "2020-02-28",
        "2020-03-01",
    ]

    # Satu tanggal spesifik
    iter_one = find_date_range(dates, "2020-02-26", method="iterative")
    rec_one = find_date_range(dates, "2020-02-26", method="recursive")
    assert iter_one == rec_one
    start_one, end_one, steps_one = rec_one
    assert (start_one, end_one) == (1, 3)
    assert dates[start_one:end_one] == ["2020-02-26", "2020-02-26"]
    assert steps_one > 0

    # Rentang tanggal
    iter_rng = find_date_range(dates, "2020-02-26", "2020-02-28", method="iterative")
    rec_rng = find_date_range(dates, "2020-02-26", "2020-02-28", method="recursive")
    assert iter_rng == rec_rng
    assert rec_rng[:2] == (1, 4)

    # Rentang tidak valid (start > end) atau tanggal tidak ditemukan
    assert find_date_range(dates, "2020-03-05", "2020-02-01", method="recursive") == (0, 0, 0)
    miss_s, miss_e, _ = find_date_range(dates, "2020-02-27", method="recursive")
    assert miss_s == miss_e

    with pytest.raises(ValueError):
        find_date_range(dates, "2020-02-26", method="invalid")  # type: ignore[arg-type]

def test_find_prefix_range_ignores_leading_punctuation_in_prefix() -> None:
    """Prefix seperti '"Tiger King' disamakan dengan kunci judul (tanpa tanda baca di awal)."""
    titles = ["corona bikin panik", "tiger king': gebrakan", "tiger king tertipu"]
    for method in ("iterative", "recursive"):
        start, end, _ = find_prefix_range(titles, '"Tiger King', method)
        assert (start, end) == (1, 3)
