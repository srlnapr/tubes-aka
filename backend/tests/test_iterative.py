"""Owner: Anggota 1 (Algoritma & Data)

Unit test untuk Binary Search versi ITERATIF (app.algorithms.iterative).
"""

from app.algorithms.iterative import binary_search_iterative


def test_iterative_found_middle() -> None:
    """Uji skenario best-case saat target berada tepat di tengah array (steps == 1)."""
    titles = [
        "anggaran pendidikan naik",
        "berita ekonomi nasional",
        "cuaca ekstrem landa jawa",
        "dampak inflasi global",
        "ekspor kopi meningkat",
    ]
    index, steps = binary_search_iterative(titles, "cuaca ekstrem landa jawa")
    assert index == 2
    assert steps == 1


def test_iterative_found_edges() -> None:
    """Uji pencarian elemen paling awal (indeks 0), paling akhir (indeks n - 1), dan array 1 elemen."""
    titles = [
        "alpha",
        "beta",
        "charlie",
        "delta",
        "echo",
        "foxtrot",
    ]
    first_idx, first_steps = binary_search_iterative(titles, "alpha")
    last_idx, last_steps = binary_search_iterative(titles, "foxtrot")
    assert first_idx == 0
    assert first_steps > 1
    assert last_idx == len(titles) - 1
    assert last_steps > 1

    single_idx, single_steps = binary_search_iterative(["tunggal"], "tunggal")
    assert single_idx == 0
    assert single_steps == 1


def test_iterative_not_found_and_empty() -> None:
    """Uji skenario target tidak ada di array dan array kosong."""
    titles = ["berita a", "berita c", "berita e", "berita g"]

    for missing in ("berita 0", "berita d", "berita z"):
        index, steps = binary_search_iterative(titles, missing)
        assert index == -1
        assert steps >= 1

    empty_idx, empty_steps = binary_search_iterative([], "berita a")
    assert (empty_idx, empty_steps) == (-1, 0)