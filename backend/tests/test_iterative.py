"""Owner: Anggota 1 (Algoritma & Data)

Unit test untuk Binary Search versi ITERATIF (app.algorithms.iterative).
"""

import pytest

from app.algorithms.iterative import binary_search_iterative


@pytest.mark.skip(reason="TODO: Aktifkan setelah binary_search_iterative diimplementasikan")
def test_iterative_found_middle() -> None:
    """Uji skenario best-case saat target berada tepat di tengah array (steps == 1).

    TODO (Anggota 1):
    - Siapkan list terurut berisi elemen ganjil (mis. 5 judul berita).
    - Panggil binary_search_iterative pada elemen tengah.
    - Pastikan index sesuai dan steps == 1.
    """
    _ = binary_search_iterative
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: Aktifkan setelah binary_search_iterative diimplementasikan")
def test_iterative_found_edges() -> None:
    """Uji pencarian elemen paling awal (indeks 0) dan paling akhir (indeks n - 1).

    TODO (Anggota 1):
    - Pastikan elemen pertama dan elemen terakhir ditemukan dengan indeks yang benar.
    """
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: Aktifkan setelah binary_search_iterative diimplementasikan")
def test_iterative_not_found_and_empty() -> None:
    """Uji skenario target tidak ada di array dan array kosong.

    TODO (Anggota 1):
    - Pastikan target yang tidak ada mengembalikan index == -1.
    - Pastikan array kosong [] mengembalikan (-1, 0).
    """
    raise NotImplementedError
