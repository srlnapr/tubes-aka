// Owner: Anggota 3 (Frontend)
// Client HTTP ke backend FastAPI. Base URL dibaca dari environment variable VITE_API_URL.

import type {
  BenchmarkParams,
  BenchmarkResponse,
  SearchMethod,
  SearchResponse,
} from "@/types";
import { MOCK_BENCHMARK_RESPONSE, MOCK_SEARCH_RESPONSE } from "@/lib/mock";

const API_BASE_URL: string =
  import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

/**
 * Ambil hasil pencarian berita dari endpoint GET /api/search.
 *
 * TODO (Anggota 3):
 * - Ganti return mock di bawah dengan pemanggilan `fetch()` ke:
 *   `${API_BASE_URL}/api/search?q=${encodeURIComponent(query)}&method=${method}`
 * - Tangani status non-2xx dengan pesan error yang jelas untuk ditampilkan di UI.
 */
export async function fetchSearchNews(
  query: string,
  method: SearchMethod = "iterative",
): Promise<SearchResponse> {
  void API_BASE_URL;
  return {
    ...MOCK_SEARCH_RESPONSE,
    query: query || MOCK_SEARCH_RESPONSE.query,
    method,
  };
}

/**
 * Ambil hasil benchmark running time dari endpoint GET /api/benchmark.
 *
 * TODO (Anggota 3):
 * - Ganti return mock di bawah dengan pemanggilan `fetch()` ke:
 *   `${API_BASE_URL}/api/benchmark?sizes=...&method=...&scenario=...&repeat=...`
 * - Tangani error jaringan / timeout dan kembalikan tipe `BenchmarkResponse`.
 */
export async function fetchBenchmark(
  params: BenchmarkParams,
): Promise<BenchmarkResponse> {
  void API_BASE_URL;
  return {
    ...MOCK_BENCHMARK_RESPONSE,
    scenario: params.scenario,
    repeat: params.repeat,
  };
}
