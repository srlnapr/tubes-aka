// Owner: Anggota 3 (Frontend)
// Helper format angka gaya Indonesia dan perhitungan langkah maksimal Binary Search.

const intFormatter = new Intl.NumberFormat("id-ID", {
  maximumFractionDigits: 0,
});

const decFormatter = new Intl.NumberFormat("id-ID", {
  maximumFractionDigits: 1,
});

export function formatInt(value: number): string {
  return intFormatter.format(Math.round(value));
}

export function formatNsValue(value: number | null): string {
  if (value === null) return "-";
  if (Number.isInteger(value)) return intFormatter.format(value);
  return value >= 100 ? intFormatter.format(Math.round(value)) : decFormatter.format(value);
}

export function computeMaxSteps(n: number): number {
  if (n <= 0) return 0;
  return Math.floor(Math.log2(n)) + 1;
}

export function formatPercentDiff(iterNs: number | null, recNs: number | null): string {
  if (iterNs === null || recNs === null || iterNs <= 0) return "-";
  const pct = Math.round(((recNs - iterNs) / iterNs) * 100);
  return pct >= 0 ? `+${pct}%` : `${pct}%`;
}

const MONTHS_ID = [
  "Jan",
  "Feb",
  "Mar",
  "Apr",
  "Mei",
  "Jun",
  "Jul",
  "Agu",
  "Sep",
  "Okt",
  "Nov",
  "Des",
];

export function formatDateID(isoDate: string): string {
  const parts = isoDate.split("-");
  if (parts.length !== 3) return isoDate;
  const year = parts[0];
  const monthIdx = Number(parts[1]) - 1;
  const day = Number(parts[2]);
  if (Number.isNaN(monthIdx) || Number.isNaN(day) || monthIdx < 0 || monthIdx > 11) {
    return isoDate;
  }
  return `${day} ${MONTHS_ID[monthIdx]} ${year}`;
}
