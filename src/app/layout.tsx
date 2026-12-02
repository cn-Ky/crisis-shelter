import "./globals.css";
import Link from "next/link";
import type { ReactNode } from "react";

export const metadata = { title: "Sığınak: İnternetsiz Hayatta Kalma Rehberi" };

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="tr">
      <body>
        <header>
          <Link href="/">Sığınak</Link>
          <Link href="/harita/">Harita</Link>
          <Link href="/gps/">GPS</Link>
          <a className="sos" href="tel:112">Acil: 112</a>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
