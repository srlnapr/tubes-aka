// Owner: Anggota 3 (Frontend)
// Komponen RuntimeChart: grafik line chart Recharts untuk membandingkan iteratif, rekursif, dan kurva teoretis log2(n).

import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import type { BenchmarkRow } from "@/types";

export interface RuntimeChartProps {
  rows: BenchmarkRow[];
}

/**
 * Menampilkan grafik perbandingan running time terhadap ukuran input n.
 *
 * TODO (Anggota 3):
 * - Hitung kurva referensi teoretis `c * Math.log2(row.n)` yang diskalakan terhadap data aktual
 *   lalu tambahkan `<Line dataKey="theoretical_log_n" strokeDasharray="5 5" ... />`.
 * - Pertimbangkan opsi skala sumbu X (linear vs logaritmik) agar pola O(log n) terlihat jelas.
 * - Kustomisasi Tooltip, label sumbu (n vs waktu dalam ns), dan warna garis untuk laporan.
 */
export function RuntimeChart({ rows }: RuntimeChartProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Grafik Running Time (Recharts)</CardTitle>
        <CardDescription>
          TODO: Tambahkan garis referensi teoretis O(log n) dan kustomisasi axis/tooltip.
        </CardDescription>
      </CardHeader>
      <CardContent>
        <div className="h-72 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={rows}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="n" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line
                type="monotone"
                dataKey="iterative_ns"
                name="Iteratif (ns)"
                stroke="#2563eb"
                strokeWidth={2}
              />
              <Line
                type="monotone"
                dataKey="recursive_ns"
                name="Rekursif (ns)"
                stroke="#dc2626"
                strokeWidth={2}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </CardContent>
    </Card>
  );
}
