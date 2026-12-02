"use client";
import { useEffect, useRef, useState } from "react";
import maplibregl from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import { Protocol } from "pmtiles";
import { layers, namedFlavor } from "@protomaps/basemaps";

/** public/map/region.pmtiles + fonts/ + sprites/ dosyaları scripts/prepare_map.py ile hazırlanır. */
export default function MapView({ position }: { position?: { lat: number; lon: number } }) {
  const el = useRef<HTMLDivElement>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!el.current) return;
    const protocol = new Protocol();
    maplibregl.addProtocol("pmtiles", protocol.tile);
    const base = `${location.origin}/map`;
    const map = new maplibregl.Map({
      container: el.current,
      center: [27.3, 40.2], zoom: 6,
      style: {
        version: 8,
        glyphs: `${base}/fonts/{fontstack}/{range}.pbf`,
        sprite: `${base}/sprites/v4/light`,
        sources: { protomaps: { type: "vector", url: `pmtiles://${base}/region.pmtiles`, attribution: "© OpenStreetMap, Protomaps" } },
        layers: layers("protomaps", namedFlavor("light"), { lang: "tr" }),
      },
    });
    map.on("error", (e) => setError(String(e.error?.message ?? e.error)));
    map.addControl(new maplibregl.NavigationControl());
    mapRef.current = map;
    return () => { map.remove(); maplibregl.removeProtocol("pmtiles"); };
  }, []);

  useEffect(() => {
    const map = mapRef.current;
    if (!map || !position) return;
    const m = new maplibregl.Marker().setLngLat([position.lon, position.lat]).addTo(map);
    map.easeTo({ center: [position.lon, position.lat], zoom: Math.max(map.getZoom(), 12) });
    return () => { m.remove(); };
  }, [position]);

  return (
    <>
      {error && <p className="warn">Harita yüklenemedi: {error}. public/map/ altına region.pmtiles, fonts ve sprites koyduğundan emin ol (README).</p>}
      <div ref={el} style={{ height: "70vh", borderRadius: 12, border: "1px solid var(--line)" }} />
    </>
  );
}
