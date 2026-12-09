// Owner: Anggota 3 (Frontend)
// Komponen ControlPanel: pilihan metode, input ukuran n, skenario uji, dan tombol jalankan.

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import type { BenchmarkParams, BenchmarkScenario, SearchMethod } from "@/types";

export interface ControlPanelProps {
  params: BenchmarkParams;
  isLoading?: boolean;
  onChangeParams?: (next: BenchmarkParams) => void;
  onRunBenchmark?: () => void;
}

/**
 * Panel konfigurasi parameter benchmark (metode, ukuran n, skenario, repeat).
 *
 * TODO (Anggota 3):
 * - Lengkapi kontrol interaktif untuk memilih `method` (iterative | recursive | both).
 * - Tambahkan parsing & validasi input daftar ukuran `n` (mis. "10,100,1000,10000,50000").
 * - Tambahkan dropdown/radio untuk `scenario` (best | average | worst) dan input `repeat`.
 * - Hubungkan tombol "Jalankan Benchmark" ke `onRunBenchmark` dan tampilkan state loading.
 */
export function ControlPanel({
  params,
  isLoading = false,
  onChangeParams,
  onRunBenchmark,
}: ControlPanelProps) {
  void onChangeParams;

  const methods: SearchMethod[] = ["iterative", "recursive", "both"];
  const scenarios: BenchmarkScenario[] = ["best", "average", "worst"];

  return (
    <Card>
      <CardHeader>
        <CardTitle>Panel Kontrol Benchmark</CardTitle>
        <CardDescription>
          TODO: Lengkapi kontrol metode, input ukuran n, skenario, dan repeat.
        </CardDescription>
      </CardHeader>
      <CardContent className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className="space-y-1">
          <label className="text-xs font-medium text-muted-foreground">Metode</label>
          <Input readOnly value={params.method} aria-label="Metode pencarian" />
          <p className="text-xs text-muted-foreground">Opsi: {methods.join(" / ")}</p>
        </div>

        <div className="space-y-1">
          <label className="text-xs font-medium text-muted-foreground">Ukuran n (dipisah koma)</label>
          <Input readOnly value={params.sizes.join(", ")} aria-label="Daftar ukuran n" />
        </div>

        <div className="space-y-1">
          <label className="text-xs font-medium text-muted-foreground">Skenario</label>
          <Input readOnly value={`${params.scenario} (${params.repeat}x)`} aria-label="Skenario uji" />
          <p className="text-xs text-muted-foreground">Opsi: {scenarios.join(" / ")}</p>
        </div>

        <div className="flex items-end">
          <Button
            type="button"
            className="w-full"
            disabled={isLoading}
            onClick={onRunBenchmark}
          >
            {isLoading ? "Menjalankan..." : "Jalankan Benchmark"}
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}
