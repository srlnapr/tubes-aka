"""Owner: Anggota 1 (Algoritma & Data)

Unit test untuk Binary Search versi REKURSIF (app.algorithms.recursive).
"""

import pytest

from app.algorithms.recursive import binary_search_recursive


@pytest.mark.skip(reason="TODO: Aktifkan setelah binary_search_recursive diimplementasikan")
def test_recursive_found_middle() -> None:
    """Uji skenario best-case saat target berada tepat di tengah array (steps == 1).

    TODO (Anggota 1):
    - Siapkan list terurut dan cari elemen tengah menggunakan binary_search_recursive.
    - Pastikan index benar dan steps == 1.
    """
    _ = binary_search_recursive
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: Aktifkan setelah binary_search_recursive diimplementasikan")
def test_recursive_found_edges() -> None:
    """Uji pencarian elemen pertama, elemen terakhir, dan array berisi 1 elemen.

    TODO (Anggota 1):
    - Pastikan low/high bekerja benar tanpa slicing list.
    """
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: Aktifkan setelah binary_search_recursive diimplementasikan")
def test_recursive_not_found_and_empty() -> None:
    """Uji skenario target tidak ditemukan dan array kosong.

    TODO (Anggota 1):
    - Pastikan target tidak ditemukan mengembalikan index == -1.
    - Pastikan array kosong [] mengembalikan (-1, 0).
    """
    raise NotImplementedError
