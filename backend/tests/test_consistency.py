"""Owner: Anggota 1 (Algoritma & Data)

Uji konsistensi: hasil (index dan steps) dari Binary Search ITERATIF
wajib sama persis dengan Binary Search REKURSIF untuk semua input uji.
"""

import pytest

from app.algorithms.iterative import binary_search_iterative
from app.algorithms.recursive import binary_search_recursive


@pytest.mark.skip(reason="TODO: Aktifkan setelah iterative dan recursive diimplementasikan")
def test_iterative_matches_recursive_all_elements() -> None:
    """Pastikan hasil iteratif == hasil rekursif untuk setiap elemen pada array terurut.

    TODO (Anggota 1):
    - Buat array terurut (mis. 100 judul berita atau tanggal sintetis).
    - Untuk setiap elemen sebagai target, bandingkan output:
      binary_search_iterative(arr, target) == binary_search_recursive(arr, target)
    """
    _ = (binary_search_iterative, binary_search_recursive)
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: Aktifkan setelah iterative dan recursive diimplementasikan")
def test_iterative_matches_recursive_missing_targets() -> None:
    """Pastikan hasil iteratif == hasil rekursif untuk target yang tidak ada (lebih kecil, di antara, lebih besar).

    TODO (Anggota 1):
    - Uji beberapa target yang tidak terdapat di array.
    - Pastikan keduanya mengembalikan index == -1 dan jumlah steps yang konsisten.
    """
    raise NotImplementedError
