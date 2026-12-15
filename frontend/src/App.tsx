// Owner: Anggota 3 (Frontend)
// Root aplikasi: merender header dan satu halaman tunggal tanpa tab.

import { TopBar } from "@/components/layout/TopBar";
import { Toaster } from "@/components/ui/sonner";
import { Home } from "@/pages/Home";

export function App() {
  return (
    <div className="min-h-screen bg-[var(--bg)] text-[var(--ink)]">
      <TopBar />
      <Home />
      <Toaster position="bottom-right" />
    </div>
  );
}

export default App;
