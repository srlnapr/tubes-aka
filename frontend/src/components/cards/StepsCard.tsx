// Owner: Anggota 3 (Frontend)
// Kartu Perbandingan: jumlah langkah aktual dari backend dan deret titik satu baris.

import type { Method } from "@/types";
import { computeMaxSteps, formatInt } from "@/lib/format";

export interface StepsCardProps {
  steps: number | null;
  n: number;
  method: Method;
}

export function StepsCard({ steps, n, method }: StepsCardProps) {
  const maxSteps = computeMaxSteps(Math.max(1, n));
  const filledCount = steps === null ? 0 : Math.max(0, Math.min(steps, maxSteps));
  const dotColor = method === "recursive" ? "var(--rec)" : "var(--iter)";
  const compactDots = maxSteps > 12;

  return (
    <section className="flex h-full flex-col justify-between rounded-[24px] bg-[var(--card)] p-[22px] text-left">
      <h2 className="text-[14px] font-bold text-[var(--muted)]">
        Perbandingan
      </h2>

      <div className="my-2 flex items-baseline gap-2 tabular-nums">
        <span className="text-[38px] leading-none font-extrabold tracking-[-0.02em] text-[var(--ink)]">
          {steps === null ? "-" : formatInt(steps)}
        </span>
        <span className="text-[15px] font-bold text-[var(--muted)]">
          dari maks {formatInt(maxSteps)}
        </span>
      </div>

      <div
        className={`flex flex-nowrap items-center pt-1 ${compactDots ? "gap-1" : "gap-1.5"}`}
        role="img"
        aria-label={
          steps === null
            ? `Maksimal ${maxSteps} langkah perbandingan`
            : `${steps} dari maksimal ${maxSteps} langkah perbandingan`
        }
      >
        {Array.from({ length: maxSteps }).map((_, idx) => (
          <span
            key={idx}
            className={`inline-block shrink-0 rounded-full ${compactDots ? "size-2" : "size-3"}`}
            style={{
              backgroundColor: idx < filledCount ? dotColor : "var(--line)",
            }}
          />
        ))}
      </div>
    </section>
  );
}
