// Owner: Anggota 3 (Frontend)
// Header tunggal aplikasi Binary Search Lab sesuai FRONTEND.md bagian 4.

import { Plus } from "lucide-react";
import { DatasetBadge } from "@/components/layout/DatasetBadge";
import { useDatasetTotal } from "@/lib/datasetInfo";
import { formatInt } from "@/lib/format";

export function TopBar() {
  const totalNews = useDatasetTotal();
  return (
    <header className="w-full pt-5 pb-4">
      <div className="mx-auto flex max-w-[1240px] flex-wrap items-center justify-between gap-3 px-4 md:px-6">
        <div className="flex items-center gap-3 text-left">
          <div
            className="flex size-10 shrink-0 items-center justify-center rounded-[12px] bg-[var(--ink)] text-white"
            aria-hidden="true"
          >
            <Plus className="size-5 stroke-[2.25]" />
          </div>
          <div>
            <p className="text-[18px] leading-tight font-extrabold tracking-[-0.01em] text-[var(--ink)]">
              Binary Search Lab
            </p>
            <p className="mt-0.5 text-[13px] font-medium text-[var(--muted)]">
              Tugas besar AKA 2026/2027, Jojo, Faiq, Serlin
            </p>
          </div>
        </div>

        <DatasetBadge label={`${formatInt(totalNews)} judul berita`} />
      </div>
    </header>
  );
}
