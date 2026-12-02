import { notFound } from "next/navigation";
import { guides, sources } from "@/lib/guides";

export function generateStaticParams() {
  return guides.map((g) => ({ id: g.id }));
}

export default async function GuidePage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const g = guides.find((x) => x.id === id);
  if (!g) notFound();
  return (
    <article>
      <h2>{g.title}</h2>
      {g.summary && <p>{g.summary}</p>}
      {g.level === "genel" && <p className="warn">Genel bilgi: tek bir resmî kaynağa dayanmıyor.</p>}
      {g.warnings.map((w) => <p key={w} className="warn">Not: {w}</p>)}
      {g.sections.map((s) => (
        <section key={s.heading}><h3>{s.heading}</h3><ol>{s.steps.map((t) => <li key={t}>{t}</li>)}</ol></section>
      ))}
      {g.sources.length > 0 && (
        <p className="src">Kaynaklar: {g.sources.filter((k) => sources[k]).map((k) => `${sources[k][0]} (${sources[k][1]})`).join(" · ")}</p>
      )}
    </article>
  );
}
