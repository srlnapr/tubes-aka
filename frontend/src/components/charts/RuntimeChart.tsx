// Owner: Anggota 3 (Frontend)
// Grafik garis Recharts perbandingan running time Iteratif (navy bulat) vs Rekursif (amber belah ketupat).

import {
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import type { Row } from "@/types";
import {
  computeMaxSteps,
  formatInt,
  formatNsValue,
  formatPercentDiff,
} from "@/lib/format";

export interface RuntimeChartProps {
  rows: Row[];
  isMock: boolean;
  /** N terbesar (jumlah data asli) untuk ujung sumbu X. */
  maxN: number;
}


function CircleDot(props: { cx?: number; cy?: number; value?: number | null }) {
  const { cx, cy, value } = props;
  if (cx == null || cy == null || value == null) return null;
  return (
    <circle
      cx={cx}
      cy={cy}
      r={4.5}
      fill="#1F4E9C"
      stroke="#FFFFFF"
      strokeWidth={1.5}
    />
  );
}

function DiamondDot(props: { cx?: number; cy?: number; value?: number | null }) {
  const { cx, cy, value } = props;
  if (cx == null || cy == null || value == null) return null;
  const r = 5;
  const points = `${cx},${cy - r} ${cx + r},${cy} ${cx},${cy + r} ${cx - r},${cy}`;
  return (
    <polygon
      points={points}
      fill="#E39B17"
      stroke="#FFFFFF"
      strokeWidth={1.5}
    />
  );
}

interface CustomTooltipProps {
  active?: boolean;
  payload?: Array<{ payload: Row }>;
}

function ChartTooltip({ active, payload }: CustomTooltipProps) {
  if (!active || !payload || payload.length === 0) return null;
  const row = payload[0].payload;
  const diff = formatPercentDiff(row.iterative_ns, row.recursive_ns);

  return (
    <div className="rounded-[14px] border border-[var(--line)] bg-[var(--card)] p-3.5 text-left text-[13px] tabular-nums">
      <p className="mb-2 font-extrabold text-[var(--ink)]">
        N = {formatInt(row.n)}
      </p>
      <div className="space-y-1">
        <div className="flex items-center justify-between gap-5">
          <span className="inline-flex items-center gap-1.5 font-semibold text-[var(--iter-text)]">
            <span className="inline-block size-2 rounded-full bg-[var(--iter)]" />
            Iteratif
          </span>
          <span className="font-bold text-[var(--ink)]">
            {row.iterative_ns === null
              ? "-"
              : `${formatNsValue(row.iterative_ns)} ns`}
          </span>
        </div>
        <div className="flex items-center justify-between gap-5">
          <span className="inline-flex items-center gap-1.5 font-semibold text-[var(--rec-text)]">
            <span className="inline-block size-2 rotate-45 bg-[var(--rec)]" />
            Rekursif
          </span>
          <span className="font-bold text-[var(--ink)]">
            {row.recursive_ns === null
              ? "-"
              : `${formatNsValue(row.recursive_ns)} ns`}
          </span>
        </div>
        <div className="mt-1.5 flex items-center justify-between gap-5 border-t border-[var(--line-2)] pt-1.5">
          <span className="font-medium text-[var(--muted)]">Selisih</span>
          <span className="font-bold text-[var(--ink)]">{diff}</span>
        </div>
      </div>
    </div>
  );
}

export function RuntimeChart({ rows, isMock, maxN }: RuntimeChartProps) {
  const logTicks = [1, 10, 100, 1000, 10000].filter((t) => t < maxN).concat(maxN);
  const sortedRows = [...rows].sort((a, b) => a.n - b.n);
  const firstRow = sortedRows[0];
  const lastRow = sortedRows[sortedRows.length - 1];

  const caption =
    sortedRows.length >= 2 && firstRow && lastRow
      ? `Saat N naik dari ${formatInt(firstRow.n)} ke ${formatInt(lastRow.n)}, perbandingan maksimal hanya naik dari ${formatInt(computeMaxSteps(firstRow.n))} ke ${formatInt(computeMaxSteps(lastRow.n))}. Kurva yang landai ini sesuai kelas O(log n) untuk kedua algoritma.`
      : sortedRows.length === 1 && firstRow
        ? `Di N = ${formatInt(firstRow.n)}, perbandingan maksimal hanya ${formatInt(computeMaxSteps(firstRow.n))} langkah. Jalankan beberapa N lain untuk melihat pola kurva O(log n).`
        : "Jalankan beberapa ukuran N agar bentuk kurva O(log n) untuk iteratif dan rekursif terlihat.";

  const ariaLabel =
    sortedRows.length === 0
      ? "Grafik running time masih kosong."
      : `Grafik garis running time Binary Search iteratif dan rekursif dari N sama dengan ${formatInt(firstRow.n)} hingga ${formatInt(lastRow.n)} pada skala logaritmik.`;

  return (
    <section className="flex h-full flex-col justify-between rounded-[24px] bg-[var(--card)] p-[22px] text-left">
      <div className="flex flex-1 flex-col">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2.5">
            <h2 className="text-[20px] font-extrabold tracking-[-0.01em] text-[var(--ink)]">
              Grafik running time
            </h2>
            {isMock && (
              <span className="inline-flex items-center rounded-full border border-[var(--line)] bg-[var(--bg)] px-2.5 py-0.5 text-[12px] font-bold text-[var(--muted)]">
                Data contoh
              </span>
            )}
          </div>

          {/* Legenda kustom */}
          <div className="flex items-center gap-4 text-[13px] font-bold">
            <span className="inline-flex items-center gap-1.5 text-[var(--iter-text)]">
              <span
                className="inline-block size-2.5 rounded-full bg-[var(--iter)]"
                aria-hidden="true"
              />
              Iteratif
            </span>
            <span className="inline-flex items-center gap-1.5 text-[var(--rec-text)]">
              <span
                className="inline-block size-2.5 rotate-45 bg-[var(--rec)]"
                aria-hidden="true"
              />
              Rekursif
            </span>
          </div>
        </div>

        {sortedRows.length === 0 ? (
          <div
            className="flex h-[280px] items-center justify-center rounded-[16px] bg-[var(--bg)] px-6 text-center text-[14px] font-semibold text-[var(--muted)]"
            role="img"
            aria-label={ariaLabel}
          >
            Jalankan beberapa N agar bentuk kurvanya terlihat.
          </div>
        ) : (
          <div
            className="h-[290px] w-full min-[900px]:h-auto min-[900px]:min-h-[290px] min-[900px]:flex-1"
            role="img"
            aria-label={ariaLabel}
          >
            <ResponsiveContainer width="100%" height="100%">
              <LineChart
                data={sortedRows}
                margin={{ top: 12, right: 20, left: 10, bottom: 26 }}
              >
                <CartesianGrid
                  stroke="#E9EDF3"
                  strokeDasharray="0"
                  vertical={false}
                />
                <XAxis
                  dataKey="n"
                  type="number"
                  scale="log"
                  domain={[1, maxN]}
                  ticks={logTicks}
                  tickFormatter={(v: number) => formatInt(v)}
                  tick={{ fill: "#56607A", fontSize: 12, fontWeight: 600 }}
                  axisLine={{ stroke: "#DCE1EB" }}
                  tickLine={false}
                  label={{
                    value: "Input size N, skala log",
                    position: "insideBottom",
                    offset: -16,
                    fill: "#56607A",
                    fontSize: 12,
                    fontWeight: 600,
                  }}
                />
                <YAxis
                  domain={[0, "auto"]}
                  tickFormatter={(v: number) => formatInt(v)}
                  tick={{ fill: "#56607A", fontSize: 12, fontWeight: 600 }}
                  axisLine={false}
                  tickLine={false}
                  width={54}
                  label={{
                    value: "ns per pencarian",
                    angle: -90,
                    position: "insideLeft",
                    offset: 4,
                    style: {
                      textAnchor: "middle",
                      fill: "#56607A",
                      fontSize: 12,
                      fontWeight: 600,
                    },
                  }}
                />
                <Tooltip content={<ChartTooltip />} />
                <Line
                  type="linear"
                  dataKey="iterative_ns"
                  name="Iteratif"
                  stroke="#1F4E9C"
                  strokeWidth={2.5}
                  dot={<CircleDot />}
                  activeDot={{
                    r: 6,
                    fill: "#1F4E9C",
                    stroke: "#FFFFFF",
                    strokeWidth: 2,
                  }}
                  connectNulls
                  isAnimationActive={false}
                />
                <Line
                  type="linear"
                  dataKey="recursive_ns"
                  name="Rekursif"
                  stroke="#E39B17"
                  strokeWidth={2.5}
                  dot={<DiamondDot />}
                  activeDot={{
                    r: 6,
                    fill: "#E39B17",
                    stroke: "#FFFFFF",
                    strokeWidth: 2,
                  }}
                  connectNulls
                  isAnimationActive={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>

      <p className="mt-4 text-[14px] leading-[1.55] text-[var(--body)] tabular-nums">
        {caption}
      </p>
    </section>
  );
}
