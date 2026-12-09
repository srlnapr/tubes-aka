// Owner: Anggota 3 (Frontend)
// Data JSON dummy sesuai docs/api-contract.md untuk pengembangan UI selama API backend belum siap.

import type { BenchmarkResponse, SearchResponse } from "@/types";

export const MOCK_SEARCH_RESPONSE: SearchResponse = {
  query: "ekonomi",
  method: "iterative",
  results: [
    {
      title: "Ekonomi Digital Indonesia Tumbuh Pesat di Kuartal Pertama",
      date: "2023-05-10",
      url: "https://example.com/berita/ekonomi-digital-indonesia",
      category: "ekonomi",
    },
    {
      title: "Ekonomi Kreatif Dorong Ekspor UMKM Nasional",
      date: "2023-05-12",
      url: "https://example.com/berita/ekonomi-kreatif-umkm",
      category: "ekonomi",
    },
    {
      title: "Ekonomi Hijau Jadi Fokus Investasi Infrastruktur 2024",
      date: "2023-05-15",
      url: "https://example.com/berita/ekonomi-hijau-investasi",
      category: "bisnis",
    },
  ],
  steps: 14,
  time_ns: 4200,
};

export const MOCK_BENCHMARK_RESPONSE: BenchmarkResponse = {
  scenario: "average",
  repeat: 1000,
  rows: [
    { n: 10, iterative_ns: 620.5, recursive_ns: 940.2 },
    { n: 100, iterative_ns: 980.0, recursive_ns: 1510.4 },
    { n: 1000, iterative_ns: 1420.8, recursive_ns: 2290.6 },
    { n: 10000, iterative_ns: 1910.3, recursive_ns: 3050.1 },
    { n: 50000, iterative_ns: 2340.7, recursive_ns: 3780.9 },
  ],
};
