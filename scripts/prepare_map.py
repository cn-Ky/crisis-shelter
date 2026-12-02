#!/usr/bin/env python3
"""Bölge haritasını internetsiz kullanım için hazırlar (internet olan bir makinede çalıştır).

Önkoşul: Protomaps `pmtiles` CLI (https://docs.protomaps.com/pmtiles/cli).
Örnek (Çanakkale çevresi):
  python3 scripts/prepare_map.py --source <günlük-build-pmtiles-URL> --bbox 25.5,39.5,27.5,40.7 --maxzoom 14
Günlük build adresleri: https://maps.protomaps.com/builds
Yazı tipleri ve sprite'lar için basemaps-assets deposunu indirip public/map/fonts ve public/map/sprites altına aç.
"""
import argparse, pathlib, shutil, subprocess, sys

def parse_bbox(text: str):
    try:
        w, s, e, n = (float(x) for x in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError("bbox: min_boylam,min_enlem,max_boylam,max_enlem")
    if not (-180 <= w < e <= 180 and -90 <= s < n <= 90):
        raise argparse.ArgumentTypeError("bbox aralık dışı veya ters (w<e ve s<n olmalı)")
    return w, s, e, n

def build_command(source: str, out: str, bbox, maxzoom: int, exe: str = "pmtiles"):
    if not 0 <= maxzoom <= 15:
        raise ValueError("maxzoom 0-15 olmalı")
    w, s, e, n = bbox
    return [exe, "extract", source, out, f"--bbox={w},{s},{e},{n}", f"--maxzoom={maxzoom}"]

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, help="Kaynak .pmtiles (yerel dosya veya URL)")
    ap.add_argument("--bbox", required=True, type=parse_bbox)
    ap.add_argument("--maxzoom", type=int, default=14)
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parent.parent/"public"/"map"/"region.pmtiles"))
    a = ap.parse_args(argv)
    exe = shutil.which("pmtiles")
    if not exe:
        sys.exit("pmtiles CLI bulunamadı. Kurulum: https://docs.protomaps.com/pmtiles/cli")
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    cmd = build_command(a.source, a.out, a.bbox, a.maxzoom, exe)
    print(" ".join(cmd))
    sys.exit(subprocess.call(cmd))

if __name__ == "__main__":
    main()
