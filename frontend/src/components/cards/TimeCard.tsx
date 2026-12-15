// Owner: Anggota 3 (Frontend)
// Kartu Waktu di N = ... menampilkan iteratif (bulat navy) dan rekursif (belah ketupat amber).

import type { Row } from "@/types";
import { formatInt, formatNsValue } from "@/lib/format";

export interface TimeCardProps {
  row: Row | null;
}

export function TimeCard({ row }: TimeCardProps) {
  return (
    <section className="flex h-full flex-col justify-between rounded-[24px] bg-[var(--card)] p-[22px] text-left">
      <h2 className="text-[14px] font-bold text-[var(--muted)] tabular-nums">
        {row ? `Waktu di N = ${formatInt(row.n)}` : "Waktu di N = -"}
      </h2>

      <div className="mt-2 space-y-2 tabular-nums">
        <div className="flex items-baseline gap-2.5">
          <span
            className="mb-1 inline-block size-2.5 shrink-0 rounded-full bg-[var(--iter)]"
            aria-hidden="true"
          />
          <span className="text-[32px] leading-none font-extrabold tracking-[-0.02em] text-[var(--ink)]">
            {formatNsValue(row?.iterative_ns ?? null)}
          </span>
          <span className="text-[14px] font-semibold text-[var(--muted)]">
            ns iteratif
          </span>
        </div>

        <div className="flex items-baseline gap-2.5">
          <span
            className="mb-1 inline-block size-2.5 shrink-0 rotate-45 bg-[var(--rec)]"
            aria-hidden="true"
          />
          <span className="text-[32px] leading-none font-extrabold tracking-[-0.02em] text-[var(--ink)]">
            {formatNsValue(row?.recursive_ns ?? null)}
          </span>
          <span className="text-[14px] font-semibold text-[var(--muted)]">
            ns rekursif
          </span>
        </div>
      </div>
    </section>
  );
}
