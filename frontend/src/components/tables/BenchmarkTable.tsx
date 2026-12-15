// Owner: Anggota 3 (Frontend)
// Tabel perbandingan running time per N dengan dua bar mini bergaris miring.

import type { Row, Scenario } from "@/types";
import { computeMaxSteps, formatInt, formatNsValue } from "@/lib/format";

export interface BenchmarkTableProps {
  rows: Row[];
  scenario: Scenario;
  isMock: boolean;
}

const SCENARIO_TEXT: Record<Scenario, string> = {
  best: "terbaik",
  average: "rata-rata",
  worst: "terburuk",
};

export function BenchmarkTable({
  rows,
  scenario,
  isMock,
}: BenchmarkTableProps) {
  const sortedRows = [...rows].sort((a, b) => a.n - b.n);

  const maxNs = Math.max(
    1,
    ...sortedRows.flatMap((r) => [r.iterative_ns ?? 0, r.recursive_ns ?? 0]),
  );

  return (
    <section className="flex h-full flex-col rounded-[24px] bg-[var(--card)] p-[22px] text-left">
      <div className="mb-4 flex flex-wrap items-baseline justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2.5">
          <h2 className="text-[20px] font-extrabold tracking-[-0.01em] text-[var(--ink)]">
            Tabel perbandingan
          </h2>
          {isMock && (
            <span className="inline-flex items-center rounded-full border border-[var(--line)] bg-[var(--bg)] px-2.5 py-0.5 text-[12px] font-bold text-[var(--muted)]">
              Data contoh
            </span>
          )}
        </div>
        <p className="text-[13px] font-semibold text-[var(--muted)]">
          Skenario {SCENARIO_TEXT[scenario]}, ns per pencarian
        </p>
      </div>

      {sortedRows.length === 0 ? (
        <div className="flex flex-1 items-center justify-center rounded-[16px] bg-[var(--bg)] p-6 text-center text-[14px] font-semibold text-[var(--muted)]">
          Belum ada data untuk skenario {SCENARIO_TEXT[scenario]}. Jalankan pengukuran di atas.
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full min-w-[420px] border-collapse text-[14px] tabular-nums">
            <thead>
              <tr className="border-b border-[var(--line-2)] text-[13px] font-bold">
                <th className="py-2.5 pr-3 text-left font-bold text-[var(--muted)]">
                  N
                </th>
                <th className="px-3 py-2.5 text-right font-bold text-[var(--iter-text)]">
                  Iteratif
                </th>
                <th className="px-3 py-2.5 text-right font-bold text-[var(--rec-text)]">
                  Rekursif
                </th>
                <th className="px-3 py-2.5 text-left font-bold text-[var(--muted)]">
                  Selisih
                </th>
                <th className="py-2.5 pl-3 text-right font-bold text-[var(--muted)]">
                  Langkah
                </th>
              </tr>
            </thead>
            <tbody>
              {sortedRows.map((row) => {
                const iterWidth =
                  row.iterative_ns === null
                    ? 0
                    : Math.max(6, (row.iterative_ns / maxNs) * 100);
                const recWidth =
                  row.recursive_ns === null
                    ? 0
                    : Math.max(6, (row.recursive_ns / maxNs) * 100);

                return (
                  <tr
                    key={row.n}
                    className="border-b border-[var(--line-2)] last:border-b-0"
                  >
                    <td className="py-3 pr-3 text-left font-extrabold text-[var(--ink)]">
                      {formatInt(row.n)}
                    </td>
                    <td className="px-3 py-3 text-right font-bold text-[var(--iter-text)]">
                      {formatNsValue(row.iterative_ns)}
                    </td>
                    <td className="px-3 py-3 text-right font-bold text-[var(--rec-text)]">
                      {formatNsValue(row.recursive_ns)}
                    </td>
                    <td className="w-[110px] px-3 py-3">
                      <div className="space-y-1">
                        <div className="h-[6px] w-full overflow-hidden rounded-full bg-[var(--bg)]">
                          {row.iterative_ns !== null && (
                            <div
                              className="hatch-iter h-full rounded-full"
                              style={{ width: `${iterWidth}%` }}
                            />
                          )}
                        </div>
                        <div className="h-[6px] w-full overflow-hidden rounded-full bg-[var(--bg)]">
                          {row.recursive_ns !== null && (
                            <div
                              className="hatch-rec h-full rounded-full"
                              style={{ width: `${recWidth}%` }}
                            />
                          )}
                        </div>
                      </div>
                    </td>
                    <td className="py-3 pl-3 text-right font-semibold text-[var(--ink)]">
                      {formatInt(computeMaxSteps(row.n))}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
