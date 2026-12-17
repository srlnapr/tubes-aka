"""Owner: Anggota 1 (Algoritma & Data)

Uji konsistensi: hasil (index dan steps) dari Binary Search ITERATIF
wajib sama persis dengan Binary Search REKURSIF untuk semua input uji.
"""

from app.algorithms.iterative import binary_search_iterative
from app.algorithms.recursive import binary_search_recursive


def test_iterative_matches_recursive_all_elements() -> None:
    """Pastikan hasil iteratif == hasil rekursif untuk setiap elemen pada array terurut."""
    for size in (1, 2, 15, 100):
        arr = [f"judul berita {i:04d}" for i in range(size)]
        for target in arr:
            iter_res = binary_search_iterative(arr, target)
            rec_res = binary_search_recursive(arr, target)
            assert iter_res == rec_res
            assert iter_res[0] != -1


def test_iterative_matches_recursive_missing_targets() -> None:
    """Pastikan hasil iteratif == hasil rekursif untuk target yang tidak ada (lebih kecil, di antara, lebih besar)."""
    arr = [f"2023-01-{day:02d}" for day in range(2, 30, 2)]
    missing_targets = [
        "2022-12-31",  # lebih kecil dari elemen pertama
        "2023-01-03",  # di antara elemen awal
        "2023-01-15",  # di antara elemen tengah
        "2023-01-27",  # di antara elemen akhir
        "2023-02-01",  # lebih besar dari elemen terakhir
    ]

    for target in missing_targets:
        iter_res = binary_search_iterative(arr, target)
        rec_res = binary_search_recursive(arr, target)
        assert iter_res == rec_res
        assert iter_res[0] == -1
        assert iter_res[1] >= 1

    assert binary_search_iterative([], "2023-01-01") == binary_search_recursive([], "2023-01-01") == (-1, 0)