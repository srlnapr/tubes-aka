// Owner: Anggota 3 (Frontend)
// Client API ke backend FastAPI sesuai docs/api-contract.md dan FRONTEND.md bagian 6.

import type {
  BenchmarkMethod,
  BenchmarkResponse,
  Method,
  Row,
  Scenario,
  SearchResponse,
} from "@/types";
import { getMockBenchmark, getMockSearch } from "@/lib/mock";

export const API_BASE_URL: string =
  import.meta.env.VITE_API_URL !== undefined
    ? import.meta.env.VITE_API_URL
    : import.meta.env.PROD
      ? ""
      : "http://127.0.0.1:8000";

export const USE_MOCK: boolean = import.meta.env.VITE_USE_MOCK === "true";

const COLD_START_RETRY_DELAY_MS = 1500;

function getDisplayOrigin(): string {
  return (
    API_BASE_URL ||
    (typeof window !== "undefined" ? window.location.origin : "server")
  );
}

function serverUnreachableError(): Error {
  return new Error(
    `Server tidak merespons. Pastikan backend berjalan di ${getDisplayOrigin()}.`,
  );
}

async function fetchWithColdStartRetry(url: string): Promise<Response> {
  let res = await fetch(url);
  if (res.status === 503 || res.status === 504) {
    await new Promise((resolve) => setTimeout(resolve, COLD_START_RETRY_DELAY_MS));
    res = await fetch(url);
  }
  return res;
}

async function extractErrorDetail(res: Response): Promise<string | null> {
  try {
    const body = (await res.json()) as { detail?: unknown };
    if (typeof body.detail === "string" && body.detail.trim()) {
      return body.detail.trim();
    }
    if (Array.isArray(body.detail)) {
      const messages = body.detail
        .map((item) =>
          item && typeof item === "object" && "msg" in item && typeof item.msg === "string"
            ? item.msg
            : null,
        )
        .filter((msg): msg is string => msg !== null);
      if (messages.length > 0) {
        return messages.join("; ");
      }
    }
  } catch {
    // Abaikan bila body bukan JSON
  }
  return null;
}

/**
 * Panggil GET /api/search?q={target}&method={iterative|recursive}.
 * - Tidak mengirim parameter di luar kontrak (tanpa by, tanpa page).
 * - Menyimpan `steps` sebagai angka apa adanya dari backend.
 */
export async function fetchSearch(
  query: string,
  method: Method,
  n?: number,
): Promise<SearchResponse> {
  if (USE_MOCK) {
    await new Promise((resolve) => setTimeout(resolve, 150));
    return getMockSearch(query, method, n);
  }

  const qs = new URLSearchParams({
    q: query,
    method,
  });
  // Parameter opsional: backend memakai arsip berukuran n bila didukung.
  if (n !== undefined) qs.set("n", String(n));

  let res: Response;
  try {
    res = await fetchWithColdStartRetry(`${API_BASE_URL}/api/search?${qs.toString()}`);
  } catch {
    throw serverUnreachableError();
  }

  if (!res.ok) {
    const detail = await extractErrorDetail(res);
    if (detail) {
      throw new Error(`Permintaan pencarian gagal: ${detail}`);
    }
    throw new Error(
      `Permintaan pencarian gagal (HTTP ${res.status}). Periksa parameter atau status backend di ${getDisplayOrigin()}.`,
    );
  }

  const raw = (await res.json()) as SearchResponse;
  return {
    query: raw.query,
    method: raw.method,
    results: Array.isArray(raw.results) ? raw.results : [],
    steps: Number(raw.steps),
    time_ns: Number(raw.time_ns),
    total: typeof raw.total === "number" ? raw.total : undefined,
  };
}

/**
 * Panggil GET /api/info untuk jumlah data asli di backend.
 * Mengembalikan null bila endpoint belum tersedia atau server mati.
 */
export async function fetchDatasetTotal(): Promise<number | null> {
  if (USE_MOCK) return null;
  try {
    const res = await fetchWithColdStartRetry(`${API_BASE_URL}/api/info`);
    if (!res.ok) return null;
    const raw = (await res.json()) as { total?: unknown };
    return typeof raw.total === "number" && raw.total > 0 ? raw.total : null;
  } catch {
    return null;
  }
}

/**
 * Panggil GET /api/benchmark?sizes=...&method=...&scenario=...&repeat=...
 * - Nilai null pada iterative_ns atau recursive_ns tetap dipertahankan sebagai null.
 */
export async function fetchBenchmark(params: {
  sizes: number[];
  method: BenchmarkMethod;
  scenario: Scenario;
  repeat: number;
}): Promise<BenchmarkResponse> {
  if (USE_MOCK) {
    await new Promise((resolve) => setTimeout(resolve, 200));
    return getMockBenchmark(
      params.sizes,
      params.method,
      params.scenario,
      params.repeat,
    );
  }

  const qs = new URLSearchParams({
    sizes: params.sizes.join(","),
    method: params.method,
    scenario: params.scenario,
    repeat: String(params.repeat),
  });

  let res: Response;
  try {
    res = await fetchWithColdStartRetry(`${API_BASE_URL}/api/benchmark?${qs.toString()}`);
  } catch {
    throw serverUnreachableError();
  }

  if (!res.ok) {
    const detail = await extractErrorDetail(res);
    if (detail) {
      throw new Error(`Pengukuran benchmark gagal: ${detail}`);
    }
    throw new Error(
      `Pengukuran benchmark gagal (HTTP ${res.status}). Periksa parameter atau status backend di ${getDisplayOrigin()}.`,
    );
  }

  const raw = (await res.json()) as {
    scenario: Scenario;
    repeat: number;
    rows: Array<{
      n: number;
      iterative_ns: number | null;
      recursive_ns: number | null;
    }>;
  };

  const rows: Row[] = Array.isArray(raw.rows)
    ? raw.rows.map((r) => ({
        n: Number(r.n),
        iterative_ns:
          r.iterative_ns === null || r.iterative_ns === undefined
            ? null
            : Number(r.iterative_ns),
        recursive_ns:
          r.recursive_ns === null || r.recursive_ns === undefined
            ? null
            : Number(r.recursive_ns),
      }))
    : [];

  return {
    scenario: raw.scenario,
    repeat: Number(raw.repeat),
    rows,
  };
}
