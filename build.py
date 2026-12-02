"""Crea te-ayudo.html: un solo archivo con el logo y las librerías de PDF dentro.

Uso: python3 build.py
"""
import base64
from pathlib import Path

R = Path(__file__).resolve().parent
html = (R / "src/app.html").read_text(encoding="utf-8")
logo = "data:image/jpeg;base64," + base64.b64encode((R / "src/logo.jpg").read_bytes()).decode()
jspdf = (R / "vendor/jspdf.umd.min.js").read_text(encoding="utf-8")
autotable = (R / "vendor/jspdf.plugin.autotable.min.js").read_text(encoding="utf-8")

html = html.replace("__LOGO__", logo).replace("__JSPDF__", jspdf).replace("__AUTOTABLE__", autotable)
# Archivo suelto (se abre sin internet) y versión web (index.html, para GitHub Pages)
(R / "te-ayudo.html").write_text(html, encoding="utf-8")
(R / "index.html").write_text(html, encoding="utf-8")
for f in ("manifest.webmanifest", "sw.js", "icon-180.png", "icon-192.png", "icon-512.png"):
    (R / f).write_bytes((R / "src" / f).read_bytes())
print(f"te-ayudo.html e index.html creados ({len(html) // 1024} KB)")
