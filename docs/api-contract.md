# API Contract — Binary Search News Benchmark

Dokumen ini menjadi acuan bersama antara **Backend (Anggota 2)** dan **Frontend (Anggota 3)**.
Base URL lokal (development): `http://127.0.0.1:8000`

---

## 1. Pencarian Berita (`GET /api/search`)

Mencari judul berita atau berita berdasarkan tanggal pada dataset yang sudah diurutkan menggunakan Binary Search versi iteratif, rekursif, atau keduanya.

### Request

```http
GET /api/search?q=<kata kunci atau tanggal>&method=iterative|recursive|both
```

#### Query Parameters

| Parameter | Tipe | Wajib | Default | Keterangan |
| --- | --- | --- | --- | --- |
| `q` | `string` | Ya | - | Kata kunci prefix judul berita atau tanggal publikasi (mis. `2023-05-10` atau `ekonomi`) |
| `method` | `string` | Tidak | `iterative` | Metode pencarian: `iterative`, `recursive`, atau `both` |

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
  "steps": 14,
  "time_ns": 4200
}
```

#### Penjelasan Field Response

| Field | Tipe | Keterangan |
| --- | --- | --- |
| `query` | `string` | Kata kunci atau tanggal yang dicari |
| `method` | `"iterative" \| "recursive" \| "both"` | Metode Binary Search yang digunakan |
| `results` | `NewsItem[]` | Daftar berita yang cocok (kosong `[]` jika tidak ditemukan) |
| `results[].title` | `string` | Judul berita |
| `results[].date` | `string` | Tanggal publikasi berita (ISO `YYYY-MM-DD` atau sesuai format hasil cleaning) |
| `results[].url` | `string` | URL sumber berita |
| `results[].category` | `string` | Kategori berita |
| `steps` | `number` | Jumlah langkah/perbandingan yang dilakukan algoritma |
| `time_ns` | `number` | Waktu eksekusi pencarian dalam nanodetik (`time.perf_counter_ns()`) |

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

## 3. Error Response Format (Standar FastAPI)

### `422 Unprocessable Entity` (Parameter tidak valid)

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
