// Owner: Anggota 3 (Frontend)
// Definisi tipe TypeScript sesuai FRONTEND.md (versi final) dan docs/api-contract.md.

export type Scenario = "best" | "average" | "worst";
export type SearchBy = "title" | "date";
export type Method = "iterative" | "recursive";
export type BenchmarkMethod = Method | "both";

export interface Row {
  n: number;
  iterative_ns: number | null;
  recursive_ns: number | null;
}

export interface BenchmarkResponse {
  scenario: Scenario;
  repeat: number;
  rows: Row[];
}

export interface NewsItem {
  title: string;
  date: string;
  url: string;
  category: string;
}

export interface SearchResponse {
  query: string;
  method: BenchmarkMethod;
  results: NewsItem[];
  steps: number;
  time_ns: number;
  /** Jumlah seluruh berita yang cocok (opsional, dari backend). */
  total?: number;
}
