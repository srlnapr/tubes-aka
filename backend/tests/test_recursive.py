"""Owner: Anggota 1 (Algoritma & Data)

Unit test untuk Binary Search versi REKURSIF (app.algorithms.recursive).
"""

from app.algorithms.recursive import binary_search_recursive


def test_recursive_found_middle() -> None:
    """Uji skenario best-case saat target berada tepat di tengah array (steps == 1)."""
    titles = [
        "anggaran pendidikan naik",
        "berita ekonomi nasional",
        "cuaca ekstrem landa jawa",
        "dampak inflasi global",
        "ekspor kopi meningkat",
    ]
    index, steps = binary_search_recursive(titles, "cuaca ekstrem landa jawa")
    assert index == 2
    assert steps == 1


def test_recursive_found_edges() -> None:
    """Uji pencarian elemen pertama, elemen terakhir, array 1 elemen, dan subrange low/high."""
    titles = [
        "alpha",
        "beta",
        "charlie",
        "delta",
        "echo",
        "foxtrot",
    ]
    first_idx, first_steps = binary_search_recursive(titles, "alpha")
    last_idx, last_steps = binary_search_recursive(titles, "foxtrot")
    assert first_idx == 0
    assert first_steps > 1
    assert last_idx == len(titles) - 1
    assert last_steps > 1

    single_idx, single_steps = binary_search_recursive(["tunggal"], "tunggal")
    assert single_idx == 0
    assert single_steps == 1

    # Pastikan parameter low/high bekerja pada sub-rentang tanpa slicing
    sub_idx, _ = binary_search_recursive(titles, "delta", low=2, high=4)
    assert sub_idx == 3
    out_of_sub_idx, _ = binary_search_recursive(titles, "alpha", low=2, high=4)
    assert out_of_sub_idx == -1


def test_recursive_not_found_and_empty() -> None:
    """Uji skenario target tidak ditemukan dan array kosong."""
    titles = ["berita a", "berita c", "berita e", "berita g"]

    for missing in ("berita 0", "berita d", "berita z"):
        index, steps = binary_search_recursive(titles, missing)
        assert index == -1
        assert steps >= 1

    empty_idx, empty_steps = binary_search_recursive([], "berita a")
    assert (empty_idx, empty_steps) == (-1, 0)