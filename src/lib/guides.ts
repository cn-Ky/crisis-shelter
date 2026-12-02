import data from "../../content/guides.json";

export type Guide = {
  id: string; category: string; title: string; summary: string; level: "kaynakli" | "genel";
  sections: { heading: string; steps: string[] }[]; sources: string[]; warnings: string[];
};
export const checked: string = data.checked;
export const guides = data.guides as unknown as Guide[];
export const sources = data.sources as unknown as Record<string, [string, string]>;
export const kit: string[] = data.kit;
export const categories = Array.from(new Set(guides.map((g) => g.category)));

/** CDC: %5-9 için litre başına 2 damla, %1 için 10 damla; bulanık/soğuk suda iki kat. */
export function bleachDrops(liters: number, strength: "std" | "one", doubled: boolean): number | null {
  if (!Number.isFinite(liters) || liters < 0.25 || liters > 200) return null;
  return Math.ceil(liters * (strength === "one" ? 10 : 2) * (doubled ? 2 : 1));
}
