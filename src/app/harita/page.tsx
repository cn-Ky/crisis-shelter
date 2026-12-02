"use client";
import dynamic from "next/dynamic";
const MapView = dynamic(() => import("@/components/MapView"), { ssr: false });
export default function Page() {
  return (<><h2>İnternetsiz harita</h2><MapView /></>);
}
