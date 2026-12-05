// Host-only fix (git-excluded): /chart/page.tsx calls useSearchParams() without a Suspense
// boundary, which fails `next build` (missing-suspense-with-csr-bailout).
import { Suspense } from "react";

export default function ChartLayout({ children }: { children: React.ReactNode }) {
  return <Suspense fallback={null}>{children}</Suspense>;
}
