// Owner: Anggota 3 (Frontend)
// Komponen Header: judul Tugas Besar AKA dan daftar nama anggota tim.

import { Badge } from "@/components/ui/badge";

export interface HeaderProps {
  title?: string;
  members?: string[];
}

/**
 * Menampilkan judul proyek dan informasi anggota tim.
 *
 * TODO (Anggota 3):
 * - Ganti placeholder nama anggota dengan nama & NIM anggota tim yang sebenarnya.
 * - Tambahkan informasi singkat mata kuliah dan indikator status koneksi API backend.
 */
export function Header({
  title = "Perbandingan Binary Search Iteratif vs Rekursif",
  members = ["Anggota 1 (Algoritma & Data)", "Anggota 2 (Benchmark & API)", "Anggota 3 (Frontend)"],
}: HeaderProps) {
  return (
    <header className="border-b bg-card">
      <div className="mx-auto flex max-w-5xl flex-col gap-2 px-4 py-5">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h1 className="text-xl font-semibold tracking-tight">{title}</h1>
          <Badge variant="secondary">Tubes AKA</Badge>
        </div>
        <p className="text-sm text-muted-foreground">
          Dataset: Indonesian News Title (Kaggle) — Pengujian kompleksitas O(log n)
        </p>
        <div className="flex flex-wrap gap-2 pt-1">
          {members.map((member) => (
            <Badge key={member} variant="outline">
              {member}
            </Badge>
          ))}
        </div>
      </div>
    </header>
  );
}
