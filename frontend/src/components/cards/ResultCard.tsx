// Owner: Anggota 3 (Frontend)
// Kartu Hasil pencarian (lebar 2 kolom pada desktop) sesuai FRONTEND.md bagian 5.2.

import type { SearchResponse } from "@/types";
import { formatDateID, formatInt, formatNsValue } from "@/lib/format";

export interface ResultCardProps {
  lastSearch: SearchResponse | null;
  measuredN: number | null;
}

export function ResultCard({ lastSearch, measuredN }: ResultCardProps) {
  const firstItem = lastSearch?.results[0];
  const extraCount = lastSearch
    ? Math.max(0, (lastSearch.total ?? lastSearch.results.length) - 1)
    : 0;
  const methodLabel =
    lastSearch?.method === "recursive"
      ? "binary search rekursif"
      : "binary search iteratif";

  return (
    <section className="flex h-full flex-col justify-between rounded-[24px] bg-[var(--card)] p-[22px] text-left">
      <div>
        <h2 className="text-[14px] font-bold text-[var(--muted)]">
          Hasil pencarian
        </h2>

        {!lastSearch ? (
          <div className="mt-2 space-y-1">
            <p className="text-[20px] leading-snug font-extrabold text-[var(--ink)]">
              Belum ada pencarian
            </p>
            <p className="text-[14px] text-[var(--body)]">
              Isi kalimat di atas lalu tekan Jalankan.
            </p>
          </div>
        ) : !firstItem ? (
          <div className="mt-2 space-y-1.5">
            <p className="text-[20px] leading-snug font-extrabold text-[var(--error)]">
              Tidak ditemukan
            </p>
            <p className="text-[14px] leading-[1.55] text-[var(--body)] tabular-nums">
              {formatInt(lastSearch.steps)} perbandingan dengan {methodLabel},{" "}
              {formatNsValue(lastSearch.time_ns)} ns per pencarian
              {measuredN ? ` pada N = ${formatInt(measuredN)}` : ""}.
            </p>
          </div>
        ) : (
          <div className="mt-2 space-y-1.5">
            <p className="text-[20px] leading-snug font-extrabold text-[var(--ink)]">
              {firstItem.url ? (
                <a
                  href={firstItem.url}
                  target="_blank"
                  rel="noreferrer"
                  className="hover:text-[var(--iter-text)] hover:underline"
                >
                  {firstItem.title}
                </a>
              ) : (
                firstItem.title
              )}
            </p>

            <p className="text-[14px] leading-[1.55] text-[var(--body)] tabular-nums">
              Terbit {formatDateID(firstItem.date)}
              {measuredN ? ` dari ${formatInt(measuredN)} artikel` : ""}.{" "}
              {formatInt(lastSearch.steps)} perbandingan dengan {methodLabel},{" "}
              {formatNsValue(lastSearch.time_ns)} ns per pencarian.
              {extraCount > 0
                ? ` Ada ${formatInt(extraCount)} berita lain yang cocok.`
                : ""}
            </p>
          </div>
        )}
      </div>
    </section>
  );
}
