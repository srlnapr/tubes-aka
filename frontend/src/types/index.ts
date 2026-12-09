// Owner: Anggota 3 (Frontend)
// Definisi tipe TypeScript sesuai kontrak pada docs/api-contract.md.

export type SearchMethod = "iterative" | "recursive" | "both";

export type BenchmarkScenario = "best" | "average" | "worst";

export interface NewsItem {
  title: string;
  date: string;
  url: string;
  category: string;
}

export interface SearchResponse {
  query: string;
  method: SearchMethod;
  results: NewsItem[];
  steps: number;
  time_ns: number;
}

export interface BenchmarkRow {
  n: number;
  iterative_ns: number | null;
  recursive_ns: number | null;
}

export interface BenchmarkResponse {
  scenario: BenchmarkScenario;
  repeat: number;
  rows: BenchmarkRow[];
}

export interface BenchmarkParams {
  sizes: number[];
  method: SearchMethod;
  scenario: BenchmarkScenario;
  repeat: number;
}
