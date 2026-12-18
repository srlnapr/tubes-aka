// Owner: Anggota 3 (Frontend)
// Kotak input utama berbentuk kalimat sesuai FRONTEND.md bagian 5.1.

import type { FormEvent } from "react";
import type { Method, Scenario, SearchBy } from "@/types";

export interface QuerySentenceProps {
  /** Batas maksimal N (jumlah data asli). */
  nMax: number;
  by: SearchBy;
  query: string;
  date: string;
  nText: string;
  kText: string;
  method: Method;
  scenario: Scenario;
  loading: boolean;
  measuringAll: boolean;
  measureProgress?: { current: number; total: number } | null;
  error: string;
  onByChange: (next: SearchBy) => void;
  onQueryChange: (next: string) => void;
  onDateChange: (next: string) => void;
  onNChange: (next: string) => void;
  onKChange: (next: string) => void;
  onMethodChange: (next: Method) => void;
  onScenarioChange: (next: Scenario) => void;
  onRun: () => void;
  onMeasureAll: () => void;
  onClear: () => void;
}

const SCENARIO_OPTIONS: Array<{ value: Scenario; label: string }> = [
  { value: "best", label: "Terbaik" },
  { value: "average", label: "Rata-rata" },
  { value: "worst", label: "Terburuk" },
];

export function QuerySentence({
  by,
  query,
  date,
  nText,
  nMax,
  kText,
  method,
  scenario,
  loading,
  measuringAll,
  measureProgress,
  error,
  onByChange,
  onQueryChange,
  onDateChange,
  onNChange,
  onKChange,
  onMethodChange,
  onScenarioChange,
  onRun,
  onMeasureAll,
  onClear,
}: QuerySentenceProps) {
  const busy = loading || measuringAll;

  function handleSubmit(e: FormEvent) {
    e.preventDefault();
    onRun();
  }

  return (
    <section
      aria-label="Pengaturan pencarian dan benchmark"
      className="rounded-[28px] bg-[var(--card)] p-5 md:p-6"
    >
      <form onSubmit={handleSubmit}>
        {/* Baris 1: Kalimat input utama */}
        <div className="flex flex-wrap items-center gap-x-3 gap-y-3 text-left text-[24px] leading-[1.3] font-extrabold tracking-[-0.02em] text-[var(--ink)] sm:text-[28px]">
          <span>Cari</span>

          {by === "title" ? (
            <input
              type="text"
              value={query}
              onChange={(e) => onQueryChange(e.target.value)}
              placeholder="kata kunci"
              aria-label="Kata kunci berita"
              className="min-h-[48px] w-[250px] max-w-full rounded-t-[10px] rounded-b-[4px] border-0 border-b-[3px] border-[var(--iter)] bg-[var(--iter-soft)] px-3.5 py-1.5 text-[24px] font-extrabold tracking-[-0.02em] text-[var(--iter)] placeholder:text-[var(--iter)]/55 sm:text-[28px]"
            />
          ) : (
            <input
              type="date"
              min="2020-01-01"
              max="2020-06-13"
              value={date}
              onChange={(e) => onDateChange(e.target.value)}
              aria-label="Tanggal publikasi berita"
              className="min-h-[48px] w-[250px] max-w-full rounded-t-[10px] rounded-b-[4px] border-0 border-b-[3px] border-[var(--iter)] bg-[var(--iter-soft)] px-3.5 py-1.5 text-[22px] font-extrabold tracking-[-0.02em] text-[var(--iter)] tabular-nums sm:text-[25px]"
            />
          )}

          <span>di</span>

          <input
            type="number"
            min={1}
            max={nMax}
            value={nText}
            onChange={(e) => onNChange(e.target.value)}
            aria-label="Input size N"
            className="min-h-[48px] w-[120px] rounded-t-[10px] rounded-b-[4px] border-0 border-b-[3px] border-[var(--n-line)] bg-[var(--n-soft)] px-3 py-1.5 text-[24px] font-extrabold tracking-[-0.02em] text-[var(--ink)] tabular-nums sm:text-[28px]"
          />

          <span>artikel dengan</span>

          {/* Segmented toggle Iteratif | Rekursif */}
          <div
            role="radiogroup"
            aria-label="Metode pencarian"
            className="inline-flex items-center gap-1 rounded-[16px] bg-[var(--bg)] p-1.5"
          >
            <button
              type="button"
              role="radio"
              aria-checked={method === "iterative"}
              onClick={() => onMethodChange("iterative")}
              className={`h-[44px] cursor-pointer rounded-[12px] px-4 text-[15px] font-bold tracking-normal transition-colors ${
                method === "iterative"
                  ? "bg-[var(--iter)] text-white"
                  : "bg-transparent text-[var(--muted)] hover:text-[var(--ink)]"
              }`}
            >
              Iteratif
            </button>
            <button
              type="button"
              role="radio"
              aria-checked={method === "recursive"}
              onClick={() => onMethodChange("recursive")}
              className={`h-[44px] cursor-pointer rounded-[12px] px-4 text-[15px] font-bold tracking-normal transition-colors ${
                method === "recursive"
                  ? "bg-[var(--rec)] text-[var(--rec-on)]"
                  : "bg-transparent text-[var(--muted)] hover:text-[var(--ink)]"
              }`}
            >
              Rekursif
            </button>
          </div>

          <button
            type="submit"
            disabled={busy}
            className="inline-flex h-[56px] cursor-pointer items-center justify-center rounded-[16px] bg-[var(--ink)] px-7 text-[17px] font-extrabold tracking-normal text-white transition-opacity disabled:cursor-not-allowed disabled:opacity-55"
          >
            {loading ? "Menjalankan…" : "Jalankan"}
          </button>
        </div>

        {/* Pemisah putus-putus */}
        <hr className="my-5 border-0 border-t border-dashed border-[var(--line)]" />

        {/* Baris 2: Pengaturan tambahan */}
        <div className="flex flex-wrap items-center justify-between gap-4 text-left">
          <div className="flex flex-wrap items-center gap-x-5 gap-y-3">
            {/* Cari berdasarkan */}
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="text-[14px] font-bold text-[var(--muted)]">
                Cari berdasarkan
              </span>
              <div
                role="radiogroup"
                aria-label="Cari berdasarkan"
                className="inline-flex items-center rounded-full bg-[var(--bg)] p-1"
              >
                <button
                  type="button"
                  role="radio"
                  aria-checked={by === "title"}
                  onClick={() => onByChange("title")}
                  className={`min-h-[40px] cursor-pointer rounded-full px-4 text-[14px] font-bold transition-colors ${
                    by === "title"
                      ? "bg-[var(--ink)] text-white"
                      : "bg-transparent text-[var(--muted)] hover:text-[var(--ink)]"
                  }`}
                >
                  Kata kunci
                </button>
                <button
                  type="button"
                  role="radio"
                  aria-checked={by === "date"}
                  onClick={() => onByChange("date")}
                  className={`min-h-[40px] cursor-pointer rounded-full px-4 text-[14px] font-bold transition-colors ${
                    by === "date"
                      ? "bg-[var(--ink)] text-white"
                      : "bg-transparent text-[var(--muted)] hover:text-[var(--ink)]"
                  }`}
                >
                  Tanggal
                </button>
              </div>
            </div>

            {/* Skenario */}
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="text-[14px] font-bold text-[var(--muted)]">
                Skenario
              </span>
              <div
                role="radiogroup"
                aria-label="Skenario pengukuran"
                className="inline-flex items-center rounded-full bg-[var(--bg)] p-1"
              >
                {SCENARIO_OPTIONS.map((opt) => {
                  const active = scenario === opt.value;
                  return (
                    <button
                      key={opt.value}
                      type="button"
                      role="radio"
                      aria-checked={active}
                      onClick={() => onScenarioChange(opt.value)}
                      className={`min-h-[40px] cursor-pointer rounded-full px-4 text-[14px] font-bold transition-colors ${
                        active
                          ? "bg-[var(--ink)] text-white"
                          : "bg-transparent text-[var(--muted)] hover:text-[var(--ink)]"
                      }`}
                    >
                      {opt.label}
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Diulang K x 1.000 */}
            <div className="flex items-center gap-2.5">
              <label
                htmlFor="repeat-k-input"
                className="text-[14px] font-bold text-[var(--muted)]"
              >
                Diulang K × 1.000
              </label>
              <input
                id="repeat-k-input"
                type="number"
                min={1}
                max={1000}
                value={kText}
                onChange={(e) => onKChange(e.target.value)}
                className="h-[40px] w-[64px] rounded-[12px] border border-[var(--line)] bg-[var(--card)] px-2 text-center text-[14px] font-bold text-[var(--ink)] tabular-nums"
              />
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-4">
            <button
              type="button"
              disabled={busy}
              onClick={onMeasureAll}
              className="inline-flex min-h-[42px] cursor-pointer items-center justify-center rounded-[14px] border-[1.5px] border-[var(--ink)] bg-[var(--card)] px-4 text-[14px] font-bold text-[var(--ink)] transition-colors hover:bg-[var(--bg)] disabled:cursor-not-allowed disabled:opacity-55"
            >
              {measuringAll
                ? measureProgress
                  ? `Mengukur ${measureProgress.current} dari ${measureProgress.total}…`
                  : "Mengukur…"
                : "Ukur keduanya di semua N"}
            </button>

            <button
              type="button"
              disabled={busy}
              onClick={onClear}
              className="min-h-[40px] cursor-pointer px-1 text-[14px] font-semibold text-[var(--muted)] underline underline-offset-4 hover:text-[var(--ink)] disabled:cursor-not-allowed disabled:opacity-55"
            >
              Hapus
            </button>
          </div>
        </div>

        {/* Pesan error */}
        {error && (
          <p
            role="alert"
            className="mt-4 text-left text-[14px] font-semibold text-[var(--error)]"
          >
            {error}
          </p>
        )}
      </form>
    </section>
  );
}
