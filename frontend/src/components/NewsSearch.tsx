// Owner: Anggota 3 (Frontend)
// Komponen NewsSearch: form pencarian berita (judul/tanggal) dan daftar hasil berupa card.

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import type { SearchMethod, SearchResponse } from "@/types";

export interface NewsSearchProps {
  data: SearchResponse;
  isLoading?: boolean;
  onSearch?: (query: string, method: SearchMethod) => void;
}

/**
 * Antarmuka pencarian judul/tanggal berita menggunakan Binary Search.
 *
 * TODO (Anggota 3):
 * - Tambahkan state lokal untuk input query dan pilihan method (iterative | recursive | both).
 * - Hubungkan form submit ke `onSearch(query, method)` yang memanggil `fetchSearchNews`.
 * - Tampilkan status loading, state kosong jika hasil tidak ditemukan, dan pesan error jika API gagal.
 * - Tampilkan ringkasan performa (jumlah steps & waktu eksekusi dalam nanodetik / mikrodetik).
 */
export function NewsSearch({ data, isLoading = false, onSearch }: NewsSearchProps) {
  void onSearch;

  return (
    <div className="space-y-4">
      <Card>
        <CardHeader>
          <CardTitle>Pencarian Judul / Tanggal Berita</CardTitle>
          <CardDescription>
            TODO: Hubungkan input pencarian dan pilihan metode ke GET /api/search.
          </CardDescription>
        </CardHeader>
        <CardContent className="flex flex-col gap-3 sm:flex-row">
          <Input
            readOnly
            value={data.query}
            placeholder="Masukkan prefix judul atau tanggal (YYYY-MM-DD)..."
            aria-label="Kata kunci pencarian berita"
          />
          <Button type="button" disabled={isLoading}>
            {isLoading ? "Mencari..." : `Cari (${data.method})`}
          </Button>
        </CardContent>
      </Card>

      <div className="flex flex-wrap items-center gap-2 text-sm text-muted-foreground">
        <span>Hasil mock untuk &ldquo;{data.query}&rdquo;:</span>
        <Badge variant="outline">Steps: {data.steps}</Badge>
        <Badge variant="outline">Time: {data.time_ns} ns</Badge>
      </div>

      <div className="grid gap-3 md:grid-cols-2">
        {data.results.map((item) => (
          <Card key={`${item.date}-${item.title}`}>
            <CardHeader>
              <div className="flex items-center justify-between gap-2">
                <Badge variant="secondary">{item.category}</Badge>
                <span className="text-xs text-muted-foreground">{item.date}</span>
              </div>
              <CardTitle className="text-base">{item.title}</CardTitle>
            </CardHeader>
            <CardContent>
              <a
                href={item.url}
                target="_blank"
                rel="noreferrer"
                className="text-xs text-primary underline underline-offset-4"
              >
                {item.url}
              </a>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
