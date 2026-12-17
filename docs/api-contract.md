# API Contract — Binary Search News Benchmark

Dokumen ini menjadi acuan bersama antara **Backend (Anggota 2)** dan **Frontend (Anggota 3)**.
Base URL lokal (development): `http://127.0.0.1:8000`

---

## 1. Pencarian Berita (`GET /api/search`)

Mencari judul berita atau berita berdasarkan tanggal pada dataset yang sudah diurutkan menggunakan Binary Search versi iteratif, rekursif, atau keduanya.

### Request

```http
GET /api/search?q=<kata kunci atau tanggal>&method=iterative|recursive|both&n=<opsional>
```

#### Query Parameters

| Parameter | Tipe | Wajib | Default | Keterangan |
| --- | --- | --- | --- | --- |
| `q` | `string` | Ya | - | Kata kunci prefix judul berita atau tanggal publikasi (mis. `2023-05-10` atau `ekonomi`) |
| `method` | `string` | Tidak | `iterative` | Metode pencarian: `iterative`, `recursive`, atau `both` |
| `n` | `integer` | Tidak | seluruh data | Jumlah data terurut yang dipakai (diambil merata sepanjang dataset, minimal `1`, maksimal `total`) |

#### Contoh Request

```http
GET /api/search?q=ekonomi&method=iterative
```

### Response (`200 OK`)

```json
{
  "query": "ekonomi",
  "method": "iterative",
  "results": [
    {
      "title": "Ekonomi Digital Indonesia Tumbuh Pesat di Kuartal Pertama",
      "date": "2023-05-10",
      "url": "https://example.com/berita/ekonomi-digital-indonesia",
      "category": "ekonomi"
    },
    {
      "title": "Ekonomi Kreatif Dorong Ekspor UMKM Nasional",
      "date": "2023-05-12",
      "url": "https://example.com/berita/ekonomi-kreatif-umkm",
      "category": "ekonomi"
    }
  ],
  "total": 2,
  "steps": 14,
  "time_ns": 4200
}
```

#### Penjelasan Field Response

| Field | Tipe | Keterangan |
| --- | --- | --- |
| `query` | `string` | Kata kunci atau tanggal yang dicari |
| `method` | `"iterative" \| "recursive" \| "both"` | Metode Binary Search yang digunakan |
| `results` | `NewsItem[]` | Maksimal 50 berita pertama yang cocok (kosong `[]` jika tidak ditemukan) |
| `results[].title` | `string` | Judul berita |
| `results[].date` | `string` | Tanggal publikasi berita (ISO `YYYY-MM-DD` atau sesuai format hasil cleaning) |
| `results[].url` | `string` | URL sumber berita |
| `results[].category` | `string` | Kategori berita |
| `total` | `number \| null` | *(Opsional)* Jumlah seluruh berita yang cocok dalam rentang `[start, end)` |
| `steps` | `number` | Jumlah perbandingan pencarian posisi pertama (`lower_bound` atau `lower_bound_recursive`) |
| `time_ns` | `number` | Rata-rata waktu eksekusi pencarian rentang (*lower bound + upper bound*) dalam nanodetik (`time.perf_counter_ns()`) |

> **Catatan**: Jika `method=both`, backend menjalankan kedua metode untuk memverifikasi konsistensi hasil dan mengembalikan `results` yang identik; `steps` dan `time_ns` dapat merepresentasikan ringkasan atau rata-rata (atau disesuaikan bersama tim bila ingin menambah field detail per metode di masa depan).

---

## 2. Benchmark Running Time (`GET /api/benchmark`)

Menjalankan pengujian *running time* Binary Search Iteratif vs Rekursif pada berbagai ukuran input $n$ dan skenario (*best*, *average*, *worst*) dengan pengulangan sebanyak `repeat` kali.

### Request

```http
GET /api/benchmark?sizes=10,100,1000&method=iterative|recursive|both&scenario=best|average|worst&repeat=1000
```

#### Query Parameters

| Parameter | Tipe | Wajib | Default | Keterangan |
| --- | --- | --- | --- | --- |
| `sizes` | `string` | Tidak | `10,100,1000,10000,50000` | Daftar ukuran input $n$ dipisahkan koma |
| `method` | `string` | Tidak | `both` | Metode yang diuji: `iterative`, `recursive`, atau `both` |
| `scenario` | `string` | Tidak | `average` | Skenario target: `best` (target di tengah), `average` (acak), `worst` (tidak ditemukan) |
| `repeat` | `integer` | Tidak | `1000` | Jumlah pengulangan per ukuran $n$ untuk menghitung rata-rata waktu |

#### Contoh Request

```http
GET /api/benchmark?sizes=10,100,1000&method=both&scenario=average&repeat=1000
```

### Response (`200 OK`)

```json
{
  "scenario": "average",
  "repeat": 1000,
  "rows": [
    {
      "n": 10,
      "iterative_ns": 620.5,
      "recursive_ns": 940.2
    },
    {
      "n": 100,
      "iterative_ns": 980.0,
      "recursive_ns": 1510.4
    },
    {
      "n": 1000,
      "iterative_ns": 1420.8,
      "recursive_ns": 2290.6
    }
  ]
}
```

#### Penjelasan Field Response

| Field | Tipe | Keterangan |
| --- | --- | --- |
| `scenario` | `"best" \| "average" \| "worst"` | Skenario benchmark yang dijalankan |
| `repeat` | `number` | Jumlah pengulangan per ukuran $n$ |
| `rows` | `BenchmarkRow[]` | Daftar hasil pengukuran per ukuran $n$ |
| `rows[].n` | `number` | Jumlah elemen array yang diuji |
| `rows[].iterative_ns` | `number \| null` | Rata-rata waktu Binary Search Iteratif dalam nanodetik (`null` jika `method=recursive`) |
| `rows[].recursive_ns` | `number \| null` | Rata-rata waktu Binary Search Rekursif dalam nanodetik (`null` jika `method=iterative`) |

---

## 3. Metadata Dataset (`GET /api/info`)

Mengembalikan jumlah total baris dataset yang telah dimuat dan rentang tanggal publikasi berita (`date_min` sampai `date_max`).

### Request

```http
GET /api/info
```

### Response (`200 OK`)

```json
{
  "total": 91009,
  "date_min": "2020-01-01",
  "date_max": "2020-06-13"
}
```

#### Penjelasan Field Response

| Field | Tipe | Keterangan |
| --- | --- | --- |
| `total` | `number` | Jumlah total berita valid setelah cleaning |
| `date_min` | `string` | Tanggal publikasi paling awal (`YYYY-MM-DD`) |
| `date_max` | `string` | Tanggal publikasi paling akhir (`YYYY-MM-DD`) |

---

## 4. Error Response Format (Standar FastAPI)

### `422 Unprocessable Entity` (Parameter tidak valid)

Validasi tipe/enum parameter standar FastAPI:

```json
{
  "detail": [
    {
      "loc": ["query", "method"],
      "msg": "Input should be 'iterative', 'recursive' or 'both'",
      "type": "literal_error"
    }
  ]
}
```

Validasi batas ukuran input `n` melebihi jumlah data yang tersedia (`total`) pada `/api/search` atau `/api/benchmark`:

```json
{
  "detail": "Ukuran n maksimal 91009."
}
```

### `503 Service Unavailable` (Dataset belum tersedia)

Dikembalikan oleh `/api/info`, `/api/search`, dan `/api/benchmark` jika file CSV mentah belum diletakkan di `backend/data/raw/indonesian-news-title.csv`:

```json
{
  "detail": "Dataset belum tersedia di backend/data/raw/indonesian-news-title.csv"
}
```
