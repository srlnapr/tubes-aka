// Owner: Anggota 3 (Frontend)
// Chip penanda jumlah dataset di sisi kanan header.

export interface DatasetBadgeProps {
  label?: string;
}

export function DatasetBadge({ label = "90.891 judul berita" }: DatasetBadgeProps) {
  return (
    <div className="inline-flex min-h-[40px] items-center rounded-full border border-[var(--line)] bg-[var(--card)] px-4 text-[14px] font-bold text-[var(--ink)] tabular-nums">
      <span className="whitespace-nowrap">{label}</span>
    </div>
  );
}
