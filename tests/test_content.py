import json, pathlib, subprocess, sys
import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/"scripts"))
D = json.loads((ROOT/"content"/"guides.json").read_text(encoding="utf-8"))
G = {g["id"]: g for g in D["guides"]}

def text(g): return " ".join(s for sec in g["sections"] for s in sec["steps"])

def test_structure():
    assert len(G) == len(D["guides"]), "yinelenen id"
    for g in D["guides"]:
        assert g["sections"] and all(sec["steps"] for sec in g["sections"]), g["id"]
        assert g["level"] in ("kaynakli", "genel")
        for k in g["sources"]:
            assert k in D["sources"], (g["id"], k)
        if g["level"] == "kaynakli":
            assert g["sources"], f"{g['id']} kaynaksız ama 'kaynaklı' işaretli"

def test_urls_are_https():
    assert all(u.startswith("https://") for _, u in D["sources"].values())

# Kaynaklarda doğrulanmış kritik sayılar (CDC/EPA, Kızılhaç, AHA, NHS, Rehydration Project).
@pytest.mark.parametrize("gid,needles", [
    ("su-aritma", ["en az 1 dakika", "2 damla", "10 damla", "30 dakika", "0,3 mikron", "1 mikron"]),
    ("sodis", ["6 saat", "2 litre"]),
    ("cpr-yetiskin", ["100-120", "30 basıdan", "2 nefes", "10 saniye"]),
    ("tikanma", ["5 kez sırta", "5 kez karından"]),
    ("yanik", ["20 dakika"]),
    ("gida", ["4 saat", "48 saat"]),
    ("ishal-ors", ["6 SİLME", "YARIM silme"]),
    ("karbonmonoksit", ["6 metre"]),
    ("sicak-carpmasi", ["15 dakika"]),
])
def test_critical_numbers(gid, needles):
    t = text(G[gid])
    for n in needles:
        assert n in t, f"{gid}: '{n}' yok"

def test_dangerous_advice_absent():
    t = " ".join(text(g) for g in D["guides"]).lower()
    for bad in ["ağzına kaşık", "zehri emmek için kes", "yaraya tereyağı sür"]:
        assert bad not in t

def test_generic_guides_are_flagged():
    for gid in ("stok", "enerji", "yon", "hijyen", "iletisim", "yangin-sel"):
        assert G[gid]["level"] == "genel"

def test_standalone_is_fresh_and_self_contained():
    subprocess.check_call([sys.executable, str(ROOT/"scripts"/"build_standalone.py")], stdout=subprocess.DEVNULL)
    html = (ROOT/"standalone"/"index.html").read_text(encoding="utf-8")
    assert "__DATA__" not in html
    for bad in ("http://", "<script src", "<link ", "@import", "fetch("):
        assert bad not in html, bad

def test_prepare_map_helpers():
    import prepare_map as pm, argparse
    assert pm.parse_bbox("25.5,39.5,27.5,40.7") == (25.5, 39.5, 27.5, 40.7)
    for bad in ["1,2,3", "27,39,25,40", "0,0,200,10", "a,b,c,d", "0,10,5,5"]:
        with pytest.raises(argparse.ArgumentTypeError):
            pm.parse_bbox(bad)
    cmd = pm.build_command("src.pmtiles", "out.pmtiles", (1, 2, 3, 4), 12)
    assert cmd == ["pmtiles", "extract", "src.pmtiles", "out.pmtiles", "--bbox=1,2,3,4", "--maxzoom=12"]
    with pytest.raises(ValueError):
        pm.build_command("a", "b", (1, 2, 3, 4), 16)
