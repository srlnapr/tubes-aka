// Owner: Anggota 3 (Frontend)
// Halaman utama dengan layout tab: Pencarian Berita | Benchmark.

import { useState } from "react";
import { BenchmarkTable } from "@/components/BenchmarkTable";
import { ControlPanel } from "@/components/ControlPanel";
import { Header } from "@/components/Header";
import { NewsSearch } from "@/components/NewsSearch";
import { RuntimeChart } from "@/components/RuntimeChart";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { MOCK_BENCHMARK_RESPONSE, MOCK_SEARCH_RESPONSE } from "@/lib/mock";
import type { BenchmarkParams } from "@/types";

/**
 * Halaman utama aplikasi Tubes AKA.
 * Sementara menggunakan data dummy dari `src/lib/mock.ts`.
 *
 * TODO (Anggota 3):
 * - Hubungkan tab "Pencarian Berita" ke `fetchSearchNews` di `src/lib/api.ts`.
 * - Hubungkan tab "Benchmark" ke `fetchBenchmark` di `src/lib/api.ts`.
 * - Kelola state `loading` dan `error` untuk kedua tab.
 */
export function Home() {
  const [benchmarkParams, setBenchmarkParams] = useState<BenchmarkParams>({
    sizes: [10, 100, 1000, 10000, 50000],
    method: "both",
    scenario: "average",
    repeat: 1000,
  });

  return (
    <div className="min-h-screen bg-background text-foreground">
      <Header />

      <main className="mx-auto max-w-5xl px-4 py-6">
        <Tabs defaultValue="search" className="space-y-4">
          <TabsList>
            <TabsTrigger value="search">Pencarian Berita</TabsTrigger>
            <TabsTrigger value="benchmark">Benchmark</TabsTrigger>
          </TabsList>

          <TabsContent value="search">
            <NewsSearch data={MOCK_SEARCH_RESPONSE} />
          </TabsContent>

          <TabsContent value="benchmark" className="space-y-4">
            <ControlPanel
              params={benchmarkParams}
              onChangeParams={setBenchmarkParams}
            />
            <RuntimeChart rows={MOCK_BENCHMARK_RESPONSE.rows} />
            <BenchmarkTable
              rows={MOCK_BENCHMARK_RESPONSE.rows}
              scenario={MOCK_BENCHMARK_RESPONSE.scenario}
              repeat={MOCK_BENCHMARK_RESPONSE.repeat}
            />
          </TabsContent>
        </Tabs>
      </main>
    </div>
  );
}
