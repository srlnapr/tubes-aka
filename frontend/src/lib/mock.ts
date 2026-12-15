// Owner: Anggota 3 (Frontend)
// Data contoh minimal ketika VITE_USE_MOCK=true.
// Nilai null dipertahankan (tidak diubah menjadi 0) sesuai FRONTEND.md bagian 6.3.

import type {
  BenchmarkMethod,
  BenchmarkResponse,
  Method,
  Row,
  Scenario,
  SearchResponse,
} from "@/types";
import { computeMaxSteps } from "@/lib/format";

// Cadangan bila GET /api/info belum tersedia: jumlah baris setelah cleaning di app/data/loader.py.
export const TOTAL_NEWS_COUNT = 91009;

const BASE_BENCHMARK_SIZES: number[] = [
  1, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 50000,
];

/** Daftar N untuk "Ukur keduanya di semua N", diakhiri jumlah seluruh data. */
export function buildBenchmarkSizes(total: number): number[] {
  return [...BASE_BENCHMARK_SIZES.filter((n) => n < total), total];
}

export const ALL_BENCHMARK_SIZES: number[] = buildBenchmarkSizes(TOTAL_NEWS_COUNT);

function buildMockRow(
  n: number,
  method: BenchmarkMethod,
  scenario: Scenario,
): Row {
  const logFactor = Math.log2(Math.max(1, n));
  let iterVal = Math.round(70 + logFactor * 36);
  let recVal = Math.round(92 + logFactor * 52);

  if (scenario === "best") {
    iterVal = 58;
    recVal = 74;
  } else if (scenario === "worst") {
    iterVal = Math.round(iterVal * 1.15);
    recVal = Math.round(recVal * 1.18);
  }

  return {
    n,
    iterative_ns: method === "iterative" || method === "both" ? iterVal : null,
    recursive_ns: method === "recursive" || method === "both" ? recVal : null,
  };
}

export function getMockBenchmark(
  sizes: number[],
  method: BenchmarkMethod,
  scenario: Scenario,
  repeat: number,
): BenchmarkResponse {
  const uniqueSorted = Array.from(new Set(sizes)).sort((a, b) => a - b);
  return {
    scenario,
    repeat,
    rows: uniqueSorted.map((n) => buildMockRow(n, method, scenario)),
  };
}

export function getMockSearch(
  query: string,
  method: Method,
  n: number = TOTAL_NEWS_COUNT,
): SearchResponse {
  const trimmed = query.trim();
  const isDate = /^\d{4}-\d{2}-\d{2}$/.test(trimmed);
  const steps = Math.max(1, Math.min(computeMaxSteps(n), Math.ceil(computeMaxSteps(n) * 0.75)));
  const timeNs = method === "iterative" ? 151 : 210;

  if (trimmed.toLowerCase().includes("tidakada")) {
    return {
      query: trimmed,
      method,
      results: [],
      steps: computeMaxSteps(n),
      time_ns: timeNs,
    };
  }

  return {
    query: trimmed,
    method,
    results: [
      {
        title: isDate
          ? `OJK Siapkan Stimulus Ekonomi Antisipasi Dampak Corona (${trimmed})`
          : `Erick Thohir Mau Rombak Pejabat Bank BUMN Lagi?`,
        date: isDate ? trimmed : "2020-02-11",
        url: "https://finance.detik.com/berita-ekonomi-bisnis/d-4916055/erick-thohir-bumn-bukan-badan-usaha-milik-nenek-lu",
        category: "finance",
      },
      {
        title: "Erick Thohir Beberkan Rencana Bisnis 'The New Oil' Telkom",
        date: isDate ? trimmed : "2020-02-26",
        url: "https://finance.detik.com/berita-ekonomi-bisnis/d-4915737/erick-thohir-beberkan-rencana-bisnis-the-new-oil-telkom",
        category: "finance",
      },
    ],
    steps,
    time_ns: timeNs,
  };
}
