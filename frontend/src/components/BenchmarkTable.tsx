// Owner: Anggota 3 (Frontend)
// Komponen BenchmarkTable: tabel perbandingan ukuran n vs running time iteratif vs rekursif.

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";
import type { BenchmarkRow } from "@/types";

export interface BenchmarkTableProps {
  rows: BenchmarkRow[];
  scenario: string;
  repeat: number;
}

/**
 * Menampilkan tabel perbandingan running time Binary Search Iteratif vs Rekursif.
 *
 * TODO (Anggota 3):
 * - Format angka running time (ns / µs) dan tambahkan kolom selisih atau rasio (recursive / iterative).
 * - Tangani kondisi `rows` kosong dengan pesan empty state.
 * - (Opsional) Tambahkan tombol ekspor tabel ke CSV untuk kebutuhan laporan.
 */
export function BenchmarkTable({ rows, scenario, repeat }: BenchmarkTableProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Tabel Perbandingan Running Time</CardTitle>
        <CardDescription>
          Skenario: {scenario} • Pengulangan: {repeat}x (data dummy dari lib/mock.ts)
        </CardDescription>
      </CardHeader>
      <CardContent>
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Ukuran Data (n)</TableHead>
              <TableHead className="text-right">Iteratif (ns)</TableHead>
              <TableHead className="text-right">Rekursif (ns)</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {rows.map((row) => (
              <TableRow key={row.n}>
                <TableCell className="font-medium">{row.n.toLocaleString("id-ID")}</TableCell>
                <TableCell className="text-right">{row.iterative_ns ?? "-"}</TableCell>
                <TableCell className="text-right">{row.recursive_ns ?? "-"}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </CardContent>
    </Card>
  );
}
