// Owner: Anggota 3 (Frontend)
// Jumlah data asli dari GET /api/info, dengan cadangan TOTAL_NEWS_COUNT.

import { useEffect, useState } from "react";
import { fetchDatasetTotal } from "@/lib/api";
import { TOTAL_NEWS_COUNT } from "@/lib/mock";

let cached: number | null = null;
let pending: Promise<number | null> | null = null;

export function useDatasetTotal(): number {
  const [total, setTotal] = useState<number>(cached ?? TOTAL_NEWS_COUNT);

  useEffect(() => {
    if (cached !== null) return;
    pending ??= fetchDatasetTotal();
    let alive = true;
    void pending.then((value) => {
      if (value !== null) cached = value;
      if (alive && value !== null) setTotal(value);
    });
    return () => {
      alive = false;
    };
  }, []);

  return total;
}
