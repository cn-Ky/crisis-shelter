"""content/guides.json + şablon -> tek dosyalık, internetsiz çalışan standalone/index.html"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root/"content"/"guides.json").read_text(encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = (root/"scripts"/"standalone_template.html").read_text(encoding="utf-8").replace("__DATA__", blob)
out = root/"standalone"/"index.html"
out.write_text(html, encoding="utf-8")
print(out, len(html)//1024, "KB")
