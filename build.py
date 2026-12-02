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
(R / "te-ayudo.html").write_text(html, encoding="utf-8")
print(f"te-ayudo.html creado ({len(html) // 1024} KB)")
