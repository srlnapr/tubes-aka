// Owner: Anggota 3 (Frontend)
// Halaman tunggal Binary Search Lab sesuai FRONTEND.md (versi final).

import { useState } from "react";
import { toast } from "sonner";
import { ResultCard } from "@/components/cards/ResultCard";
import { StepsCard } from "@/components/cards/StepsCard";
import { TimeCard } from "@/components/cards/TimeCard";
import { RuntimeChart } from "@/components/charts/RuntimeChart";
import { QuerySentence } from "@/components/controls/QuerySentence";
import { BenchmarkTable } from "@/components/tables/BenchmarkTable";
import { fetchBenchmark, fetchSearch, USE_MOCK } from "@/lib/api";
import { buildBenchmarkSizes } from "@/lib/mock";
import { useDatasetTotal } from "@/lib/datasetInfo";
import { formatInt } from "@/lib/format";
import type { Method, Row, Scenario, SearchBy, SearchResponse } from "@/types";

const EMPTY_ROWS: Record<Scenario, Row[]> = {
  best: [],
  average: [],
  worst: [],
};

/**
 * Gabungkan satu atau lebih baris benchmark baru ke tabel skenario aktif
 * (satu baris per N, urut naik; nilai null tidak menimpa nilai yang sudah ada).
 */
function mergeRows(existing: Row[], incoming: Row[]): Row[] {
  const byN = new Map<number, Row>();
  for (const row of existing) {
    byN.set(row.n, { ...row });
  }
  for (const row of incoming) {
    const prev = byN.get(row.n);
    if (!prev) {
      byN.set(row.n, { ...row });
    } else {
      byN.set(row.n, {
        n: row.n,
        iterative_ns:
          row.iterative_ns !== null ? row.iterative_ns : prev.iterative_ns,
        recursive_ns:
          row.recursive_ns !== null ? row.recursive_ns : prev.recursive_ns,
      });
    }
  }
  return Array.from(byN.values()).sort((a, b) => a.n - b.n);
}

export function Home() {
  const totalNews = useDatasetTotal();
  const [by, setBy] = useState<SearchBy>("title");
  const [query, setQuery] = useState<string>("Erick Thohir");
  const [date, setDate] = useState<string>("2020-02-26");
  const [nText, setNText] = useState<string>("1000");
  const [kText, setKText] = useState<string>("5");
  const [method, setMethod] = useState<Method>("iterative");
  const [scenario, setScenario] = useState<Scenario>("average");
  const [rows, setRows] = useState<Record<Scenario, Row[]>>(EMPTY_ROWS);
  const [lastSearch, setLastSearch] = useState<SearchResponse | null>(null);
  const [lastSearchN, setLastSearchN] = useState<number | null>(null);
  const [lastMeasuredN, setLastMeasuredN] = useState<Record<Scenario, number | null>>({
    best: null,
    average: null,
    worst: null,
  });
  const [loading, setLoading] = useState<boolean>(false);
  const [measuringAll, setMeasuringAll] = useState<boolean>(false);
  const [measureProgress, setMeasureProgress] = useState<{
    current: number;
    total: number;
  } | null>(null);
  const [error, setError] = useState<string>("");

  const activeRows = rows[scenario];
  const activeMeasuredN = lastMeasuredN[scenario];
  const latestRowForTimeCard =
    (activeMeasuredN !== null
      ? activeRows.find((r) => r.n === activeMeasuredN)
      : undefined) ??
    (activeRows.length > 0 ? activeRows[activeRows.length - 1] : null);

  function parseRepeatK(): number | null {
    const parsed = Number(kText.trim());
    if (!kText.trim() || !Number.isInteger(parsed) || parsed < 1 || parsed > 1000) {
      setError("K harus antara 1 dan 1.000.");
      return null;
    }
    return parsed;
  }

  function parseInputN(): number | null {
    const parsed = Number(nText.trim());
    if (
      !nText.trim() ||
      !Number.isInteger(parsed) ||
      parsed < 1 ||
      parsed > totalNews
    ) {
      setError(`N harus antara 1 dan ${formatInt(totalNews)}.`);
      return null;
    }
    return parsed;
  }

  async function handleRun() {
    const target = by === "title" ? query.trim() : date.trim();
    if (!target) {
      setError(
        by === "title" ? "Isi kata kunci dulu." : "Pilih tanggal publikasi dulu.",
      );
      return;
    }

    const n = parseInputN();
    if (n === null) return;

    const k = parseRepeatK();
    if (k === null) return;

    setError("");
    setLoading(true);
    try {
      // Jalankan pencarian terlebih dahulu, baru benchmark secara berurutan
      const searchRes = await fetchSearch(target, method, n);
      setLastSearch(searchRes);
      setLastSearchN(n);

      const benchRes = await fetchBenchmark({
        sizes: [n],
        method,
        scenario,
        repeat: k * 1000,
      });

      if (benchRes.rows.length > 0) {
        setRows((prev) => ({
          ...prev,
          [scenario]: mergeRows(prev[scenario], benchRes.rows),
        }));
        setLastMeasuredN((prev) => ({
          ...prev,
          [scenario]: benchRes.rows[0].n,
        }));
      }
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Terjadi kesalahan saat menjalankan pencarian.",
      );
    } finally {
      setLoading(false);
    }
  }

  async function handleMeasureAll() {
    const k = parseRepeatK();
    if (k === null) return;

    const sizes = buildBenchmarkSizes(totalNews);
    const repeat = k * 1000;
    const failedSizes: number[] = [];

    setError("");
    setMeasuringAll(true);
    setMeasureProgress({ current: 1, total: sizes.length });

    try {
      for (let i = 0; i < sizes.length; i += 1) {
        const size = sizes[i];
        setMeasureProgress({ current: i + 1, total: sizes.length });
        try {
          const benchRes = await fetchBenchmark({
            sizes: [size],
            method: "both",
            scenario,
            repeat,
          });
          if (benchRes.rows.length > 0) {
            setRows((prev) => ({
              ...prev,
              [scenario]: mergeRows(prev[scenario], benchRes.rows),
            }));
            setLastMeasuredN((prev) => ({
              ...prev,
              [scenario]: benchRes.rows[0].n,
            }));
          }
        } catch {
          failedSizes.push(size);
        }
      }

      if (failedSizes.length > 0) {
        setError(
          `Pengukuran gagal untuk N = ${failedSizes.map(formatInt).join(", ")}.`,
        );
      } else {
        toast.success(`Pengukuran selesai, ${sizes.length} ukuran N.`);
      }
    } finally {
      setMeasuringAll(false);
      setMeasureProgress(null);
    }
  }

  function handleClear() {
    setRows((prev) => ({
      ...prev,
      [scenario]: [],
    }));
    setLastMeasuredN((prev) => ({
      ...prev,
      [scenario]: null,
    }));
    setLastSearch(null);
    setLastSearchN(null);
    setError("");
  }

  const parsedNForSteps = Number(nText.trim());
  const effectiveStepsN =
    lastSearchN ??
    (Number.isInteger(parsedNForSteps) &&
    parsedNForSteps >= 1 &&
    parsedNForSteps <= totalNews
      ? parsedNForSteps
      : 1000);

  const stepsMethod: Method =
    lastSearch?.method === "recursive" ? "recursive" : method;

  return (
    <main className="mx-auto max-w-[1240px] space-y-4 px-4 pb-8 md:px-6">
      {/* Kotak input utama berbentuk kalimat */}
      <QuerySentence
        by={by}
        query={query}
        date={date}
        nText={nText}
        nMax={totalNews}
        kText={kText}
        method={method}
        scenario={scenario}
        loading={loading}
        measuringAll={measuringAll}
        measureProgress={measureProgress}
        error={error}
        onByChange={(next) => {
          setBy(next);
          setError("");
        }}
        onQueryChange={(next) => {
          setQuery(next);
          if (error) setError("");
        }}
        onDateChange={(next) => {
          setDate(next);
          if (error) setError("");
        }}
        onNChange={(next) => {
          setNText(next);
          if (error) setError("");
        }}
        onKChange={(next) => {
          setKText(next);
          if (error) setError("");
        }}
        onMethodChange={setMethod}
        onScenarioChange={(next) => {
          setScenario(next);
          setError("");
        }}
        onRun={() => void handleRun()}
        onMeasureAll={() => void handleMeasureAll()}
        onClear={handleClear}
      />

      {/* Tiga kartu ringkasan: Hasil pencarian (2 kolom), Perbandingan (1), Waktu (1) */}
      <div className="grid grid-cols-[repeat(auto-fit,minmax(220px,1fr))] gap-4 min-[900px]:grid-cols-4">
        <div className="min-[900px]:col-span-2">
          <ResultCard lastSearch={lastSearch} measuredN={lastSearchN} />
        </div>
        <div className="min-[900px]:col-span-1">
          <StepsCard
            steps={lastSearch ? lastSearch.steps : null}
            n={effectiveStepsN}
            method={stepsMethod}
          />
        </div>
        <div className="min-[900px]:col-span-1">
          <TimeCard row={latestRowForTimeCard} />
        </div>
      </div>

      {/* Grafik (flex 7) dan Tabel (flex 5) bersebelahan di >= 900px */}
      <div className="grid grid-cols-1 gap-4 min-[900px]:grid-cols-12">
        <div className="min-[900px]:col-span-7">
          <RuntimeChart rows={activeRows} isMock={USE_MOCK} maxN={totalNews} />
        </div>
        <div className="min-[900px]:col-span-5">
          <BenchmarkTable
            rows={activeRows}
            scenario={scenario}
            isMock={USE_MOCK}
          />
        </div>
      </div>

      {/* Catatan kecil sumber data di paling bawah */}
      <footer className="pt-2 text-left text-[13px] font-medium text-[var(--muted)]">
        Sumber data: Indonesian News Title Dataset (Kaggle), {formatInt(totalNews)} judul berita detik.com setelah dibersihkan (1 Jan – 13 Jun 2020).
      </footer>
    </main>
  );
}
