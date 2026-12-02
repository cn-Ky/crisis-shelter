"use client";
import dynamic from "next/dynamic";
import { useState } from "react";
const MapView = dynamic(() => import("@/components/MapView"), { ssr: false });

type Fix = { lat: number; lon: number; altitude_m: number | null; satellites: number | null; hdop: number | null };
const inTauri = () => typeof window !== "undefined" && "__TAURI_INTERNALS__" in window;

export default function Page() {
  const [ports, setPorts] = useState<string[]>([]);
  const [port, setPort] = useState("");
  const [fix, setFix] = useState<Fix | null>(null);
  const [msg, setMsg] = useState("");

  async function scan() {
    if (!inTauri()) { setMsg("USB GPS yalnızca masaüstü uygulamasında çalışır. Tarayıcıda konum tarayıcı iznine bağlıdır."); return; }
    const { invoke } = await import("@tauri-apps/api/core");
    try { const p = await invoke<string[]>("list_ports"); setPorts(p); setPort(p[0] ?? ""); setMsg(p.length ? "" : "Seri port bulunamadı."); }
    catch (e) { setMsg(String(e)); }
  }
  async function read() {
    const { invoke } = await import("@tauri-apps/api/core");
    setMsg("Uydu aranıyor (açık gökyüzü ve birkaç dakika gerekebilir)…");
    try { setFix(await invoke<Fix>("read_fix", { port, baud: 9600, timeoutSecs: 90 })); setMsg(""); }
    catch (e) { setMsg(String(e)); }
  }
  function browserLocation() {
    navigator.geolocation.getCurrentPosition(
      (p) => setFix({ lat: p.coords.latitude, lon: p.coords.longitude, altitude_m: p.coords.altitude, satellites: null, hdop: null }),
      (e) => setMsg(e.message), { enableHighAccuracy: true, timeout: 60000 });
  }
  return (
    <>
      <h2>GPS / konum</h2>
      <p className="warn">Uydu konumu internet istemez ama alıcı ve açık gökyüzü ister. Çoğu bilgisayarda GNSS alıcısı yoktur: USB GNSS alıcısı (NMEA, seri port) takabilir veya telefonun konumunu kullanabilirsin.</p>
      <button onClick={scan}>USB alıcıyı tara</button>{" "}
      <button onClick={browserLocation}>Cihaz konumunu kullan</button>
      {ports.length > 0 && (<p><select value={port} onChange={(e) => setPort(e.target.value)}>{ports.map((p) => <option key={p}>{p}</option>)}</select> <button onClick={read}>Konumu oku</button></p>)}
      {msg && <p role="status">{msg}</p>}
      {fix && <p><b>{fix.lat.toFixed(5)}, {fix.lon.toFixed(5)}</b>{fix.altitude_m != null && ` · ${fix.altitude_m} m`}{fix.satellites != null && ` · ${fix.satellites} uydu`}</p>}
      <MapView position={fix ? { lat: fix.lat, lon: fix.lon } : undefined} />
    </>
  );
}
