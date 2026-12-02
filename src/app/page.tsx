"use client";
import Link from "next/link";
import { useMemo, useState } from "react";
import { guides, checked } from "@/lib/guides";

const norm = (s: string) => s.toLocaleLowerCase("tr").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ı/g, "i");

export default function Home() {
  const [q, setQ] = useState("");
  const index = useMemo(() => guides.map((g) => ({
    g, t: norm([g.title, g.summary, g.category, ...g.sections.flatMap((s) => [s.heading, ...s.steps])].join(" ")),
  })), []);
  const words = norm(q.trim()).split(/\s+/).filter(Boolean);
  const hits = index.filter((x) => words.every((w) => x.t.includes(w)));
  return (
    <>
      <input type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Ara: kanama, su, deprem…"
        aria-label="Ara" style={{ width: "100%", padding: 10, font: "inherit", marginBottom: 12 }} />
      <div className="grid">
        {hits.map(({ g }) => (
          <Link key={g.id} className="card" href={`/guide/${g.id}/`}>
            <b>{g.title}</b><small>{g.category}{g.level === "genel" ? " · genel bilgi" : ""}</small>
          </Link>
        ))}
      </div>
      <p className="src">Bilgilendirme amaçlıdır; eğitimin ve sağlık çalışanının yerini tutmaz. İçerik {checked} tarihinde kaynaklarla karşılaştırıldı.</p>
    </>
  );
}
