"""Owner: Anggota 1 (Algoritma & Data)

Unit test untuk loader, cleaner, dan sorter dataset berita (app.data.loader).
"""

from pathlib import Path

import pandas as pd
import pytest

from app.data import loader


def test_load_raw_csv_success_and_validation(tmp_path: Path) -> None:
    """Uji pembacaan CSV mentah dan validasi kolom wajib / file hilang."""
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text(
        "date,url,title,category\n"
        "02/26/2020,https://example.com/1,Ekonomi Digital Tumbuh,ekonomi\n",
        encoding="utf-8",
    )

    df = loader.load_raw_csv(csv_file)
    assert len(df) == 1
    assert list(df.columns) == ["date", "url", "title", "category"]

    with pytest.raises(FileNotFoundError):
        loader.load_raw_csv(tmp_path / "tidak_ada.csv")

    invalid_csv = tmp_path / "invalid.csv"
    invalid_csv.write_text("date,title\n02/26/2020,Berita\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Kolom wajib"):
        loader.load_raw_csv(invalid_csv)


def test_clean_news_dataframe() -> None:
    """Uji pembersihan nilai kosong, whitespace, normalisasi tanggal MM/DD/YYYY -> YYYY-MM-DD, dan duplikat."""
    raw_df = pd.DataFrame(
        [
            {
                "date": "02/26/2020",
                "url": " https://example.com/1 ",
                "title": "  Ekonomi   Digital  ",
                "category": " ekonomi ",
            },
            {
                # Duplikat berbeda huruf kapital & spasi
                "date": "2020-02-26",
                "url": "https://example.com/1",
                "title": "ekonomi digital",
                "category": "ekonomi",
            },
            {
                # Judul kosong -> harus dibuang
                "date": "02/27/2020",
                "url": "https://example.com/2",
                "title": "   ",
                "category": "nasional",
            },
            {
                # Tanggal tidak valid -> harus dibuang
                "date": "bukan-tanggal",
                "url": "https://example.com/3",
                "title": "Berita Valid",
                "category": "nasional",
            },
            {
                # Category/URL NaN tetap dipertahankan jika title & date valid
                "date": "05/10/2023",
                "url": None,
                "title": "Berita Teknologi",
                "category": None,
            },
        ]
    )

    cleaned = loader.clean_news_dataframe(raw_df)
    assert len(cleaned) == 2
    assert cleaned.loc[0, "title"] == "Ekonomi Digital"
    assert cleaned.loc[0, "title_key"] == "ekonomi digital"
    assert cleaned.loc[0, "date"] == "2020-02-26"
    assert cleaned.loc[0, "url"] == "https://example.com/1"
    assert cleaned.loc[0, "category"] == "ekonomi"

    assert cleaned.loc[1, "date"] == "2023-05-10"
    assert cleaned.loc[1, "url"] == ""
    assert cleaned.loc[1, "category"] == ""


def test_sort_news_records_by_title_and_date() -> None:
    """Uji pengurutan berdasarkan title dan date menghasilkan keys & records sejajar."""
    cleaned = loader.clean_news_dataframe(
        pd.DataFrame(
            [
                {
                    "date": "05/12/2023",
                    "url": "https://example.com/b",
                    "title": "Teknologi AI",
                    "category": "tekno",
                },
                {
                    "date": "05/10/2023",
                    "url": "https://example.com/a",
                    "title": "Ekonomi Nasional",
                    "category": "ekonomi",
                },
                {
                    "date": "05/08/2023",
                    "url": "https://example.com/c",
                    "title": "Olahraga Asia",
                    "category": "olahraga",
                },
            ]
        )
    )

    keys_title, recs_title = loader.sort_news_records(cleaned, sort_by="title")
    assert keys_title == ["ekonomi nasional", "olahraga asia", "teknologi ai"]
    assert [r["title"] for r in recs_title] == ["Ekonomi Nasional", "Olahraga Asia", "Teknologi AI"]

    keys_date, recs_date = loader.sort_news_records(cleaned, sort_by="date")
    assert keys_date == ["2023-05-08", "2023-05-10", "2023-05-12"]
    assert [r["title"] for r in recs_date] == ["Olahraga Asia", "Ekonomi Nasional", "Teknologi AI"]

    with pytest.raises(ValueError):
        loader.sort_news_records(cleaned, sort_by="invalid")  # type: ignore[arg-type]


def test_save_processed_csv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Uji penyimpanan CSV hasil cleaning ke direktori processed."""
    monkeypatch.setattr(loader, "PROCESSED_DATA_DIR", tmp_path)
    df = pd.DataFrame([{"date": "2023-05-10", "url": "u", "title": "T", "category": "c", "title_key": "t"}])

    out_path = loader.save_processed_csv(df, "out.csv")
    assert out_path == tmp_path / "out.csv"
    assert out_path.exists()
    loaded = pd.read_csv(out_path)
    assert len(loaded) == 1

def test_title_key_ignores_leading_punctuation() -> None:
    """Judul yang diawali tanda kutip atau kurung tetap bisa dicari dengan kata pertamanya."""
    raw_df = pd.DataFrame(
        [
            {"date": "04/03/2020", "url": "https://example.com/1", "title": "'Tiger King': Gebrakan Dokumenter", "category": "hot"},
            {"date": "04/04/2020", "url": "https://example.com/2", "title": "\"Corona\" Bikin Panik", "category": "news"},
            {"date": "04/05/2020", "url": "https://example.com/3", "title": "Erick Thohir Rombak BUMN", "category": "finance"},
        ]
    )
    cleaned = loader.clean_news_dataframe(raw_df)
    keys, records = loader.sort_news_records(cleaned, "title")

    assert keys == ["corona\" bikin panik", "erick thohir rombak bumn", "tiger king': gebrakan dokumenter"]
    assert records[2]["title"] == "'Tiger King': Gebrakan Dokumenter"
