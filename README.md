# Tugas Besar AKA — Perbandingan Binary Search Iteratif vs Rekursif

Aplikasi web untuk membandingkan performa algoritma **Binary Search Iteratif** dan **Binary Search Rekursif** dalam mencari judul berita yang telah diurutkan (berdasarkan tanggal publikasi atau judul).

## Deskripsi Proyek

- **Topik**: Analisis kompleksitas dan perbandingan *running time* Binary Search Iteratif vs Rekursif ($O(\log n)$).
- **Dataset**: [*Indonesian News Title Dataset* (Kaggle)](https://www.kaggle.com/datasets/ibamibrahim/indonesian-news-title) (format CSV dengan kolom `date`, `url`, `title`, `category`) — referensi tambahan: [Project Gutenberg](https://www.gutenberg.org).
  - Letakkan file CSV mentah secara manual di `backend/data/raw/` (tidak ikut di-commit ke Git).
- **Fitur Utama Website**:
  1. Antarmuka utama dengan tab **Pencarian Berita** dan **Benchmark**
  2. Pilihan metode pencarian (`iterative`, `recursive`, atau `both`)
  3. Input daftar ukuran data $n$ serta skenario uji (*best*, *average*, *worst*)
  4. Tabel perbandingan *running time* (nanodetik)
  5. Grafik *running time* (*line chart*) beserta kurva teoretis $\log_2 n$

### Tech Stack
- **Backend**: Python 3.11+, FastAPI, Uvicorn, pandas, pytest
- **Frontend**: React, Vite, TypeScript, Tailwind CSS, shadcn/ui, Recharts

---

## Pembagian Folder & Tanggung Jawab Tim

| Anggota | Peran | Folder / File yang Dimiliki |
| --- | --- | --- |
| **Anggota 1** | Algoritma & Data | `backend/app/algorithms/`, `backend/app/data/loader.py`, `backend/tests/` |
| **Anggota 2** | Benchmark & API | `backend/app/benchmark/`, `backend/app/routers/`, `backend/app/main.py`, `backend/app/schemas.py`, `backend/app/config.py` |
| **Anggota 3** | Frontend | Seluruh `frontend/` |

Kontrak komunikasi API terdokumentasi di [`docs/api-contract.md`](docs/api-contract.md).

---

## Setup & Menjalankan Proyek

### 1. Backend (FastAPI)

```bash
cd backend

# Buat dan aktifkan virtual environment
# Windows (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux:
# python3 -m venv venv
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Jalankan server development
uvicorn app.main:app --reload
```

Backend akan berjalan di `http://127.0.0.1:8000` dan dokumentasi interaktif Swagger tersedia di `http://127.0.0.1:8000/docs`.

> **Catatan Dataset**: Taruh file CSV dataset Kaggle secara manual ke dalam folder `backend/data/raw/` sebelum mengimplementasikan dan menjalankan data loader.

### 2. Frontend (React + Vite + TypeScript)

```bash
cd frontend

# Install dependencies
npm install

# (Opsional) Salin file environment contoh
# Windows (PowerShell): Copy-Item .env.example .env
# macOS / Linux: cp .env.example .env

# Jalankan dev server
npm run dev
```

Frontend akan berjalan di `http://localhost:5173`. Selama API backend masih dalam tahap pengembangan, frontend memanfaatkan data dummy dari `frontend/src/lib/mock.ts`.

---

## Menjalankan Unit Test (Backend)

Dari dalam folder `backend/` (dengan virtual environment aktif):

```bash
pytest
```

Atau dengan output detail:

```bash
pytest -v
```

---

## Alur Kerja Git (Branching & Pull Request)

Agar ketiga anggota tim bisa bekerja paralel tanpa konflik:

1. **Sinkronisasi `main` terlebih dahulu**:
   ```bash
   git checkout main
   git pull origin main
   ```
2. **Buat branch sesuai peran / fitur masing-masing**:
   - Anggota 1: `feat/algoritma-data` (mis. `git checkout -b feat/anggota1-algoritma`)
   - Anggota 2: `feat/benchmark-api` (mis. `git checkout -b feat/anggota2-benchmark-api`)
   - Anggota 3: `feat/frontend-ui` (mis. `git checkout -b feat/anggota3-frontend`)
3. **Kerjakan hanya file di folder kepemilikan masing-masing**, lalu commit secara berkala dengan pesan yang jelas:
   ```bash
   git add <file-yang-diubah>
   git commit -m "feat(algorithms): implement iterative binary search"
   ```
4. **Push branch ke remote**:
   ```bash
   git push -u origin <nama-branch>
   ```
5. **Buat Pull Request (PR) ke `main`** di GitHub:
   - Minta minimal 1 anggota lain melakukan *review*.
   - Pastikan test (`pytest` / `npm run build`) lolos sebelum *merge*.
   - Jika ada perubahan format API, diskusikan terlebih dahulu dan perbarui `docs/api-contract.md`.
