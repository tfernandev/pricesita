# -*- coding: utf-8 -*-
from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path

import fitz

BASE = Path(__file__).resolve().parent.parent
PORTFOLIO = BASE / "portfolio"
ASSETS = PORTFOLIO / "_assets"
CATALOG_JSON = PORTFOLIO / "catalog.json"
CATALOG_CSV = PORTFOLIO / "catalog.csv"

PROJECTS = [
    {
        "slug": "parcial-domiciliario-visceral",
        "pdf_glob": "Parcial Domiciliario*.pdf",
        "seccion_carpeta": "colecciones",
        "seccion_sitio": "Colecciones",
        "titulo": "Parcial domiciliario \u2014 Exposici\u00f3n visceral",
        "categoria": "Colecci\u00f3n conceptual / Alta costura",
        "tags": ["avant-garde", "anatom\u00eda", "prototipo", "morfolog\u00eda", "escultura textil"],
        "anio": 2026,
        "curso": "Dise\u00f1o de Indumentaria I",
        "priscila_rol": "Autora principal",
        "autoria": "Garc\u00eda Priscila Sabrina",
        "integrantes": ["Garc\u00eda Priscila Sabrina"],
        "destacado": True,
        "orden_sitio": 1,
        "paginas_clave_manual": [1, 2, 3, 4, 5, 6, 7, 8],
        "keywords_clave": ["prototipo", "im\u00e1genes", "detalles", "sistema operativo", "morphol\u00f3gico", "visceral"],
        "resumen": "Sistema morfol\u00f3gico visceral: prenda escult\u00f3rica que expone capas y referencias anat\u00f3micas.",
    },
    {
        "slug": "ypf-ficcion",
        "pdf_glob": "ypf*.pdf",
        "seccion_carpeta": "colecciones",
        "seccion_sitio": "Colecciones",
        "titulo": "YPF \u2014 Ficci\u00f3n",
        "categoria": "Colecci\u00f3n conceptual / Narrativa",
        "tags": ["conceptual", "no-lugares", "estaci\u00f3n de servicio", "personaje", "ficci\u00f3n"],
        "anio": 2026,
        "curso": "Dise\u00f1o de Indumentaria I",
        "priscila_rol": "Co-autora",
        "autoria": "Gonz\u00e1lez Pache, Bottarelli, Garc\u00eda, Novo",
        "integrantes": ["Abril Gonz\u00e1lez Pache", "Luc\u00eda Bottarelli", "Priscila Garc\u00eda", "Martina Novo"],
        "destacado": True,
        "orden_sitio": 2,
        "paginas_clave_manual": [1, 4, 5, 6, 7, 8, 9, 10],
        "keywords_clave": ["personaje", "player", "boceto", "mood", "prenda", "colecci\u00f3n", "ficci\u00f3n"],
        "resumen": "Proyecto ficticio inspirado en estaciones YPF: lugares an\u00f3nimos, personaje y desarrollo de prenda.",
    },
    {
        "slug": "carnicero-car-ni-cero",
        "pdf_glob": "Copia de Car*.pdf",
        "seccion_carpeta": "proceso",
        "seccion_sitio": "Proceso",
        "titulo": "Car ni cero \u2014 Carnicero",
        "categoria": "Investigaci\u00f3n de oficio / Uniforme",
        "tags": ["carnicero", "uniforme", "higiene", "accesorios", "historia"],
        "anio": 2026,
        "curso": "Dise\u00f1o de Indumentaria I",
        "priscila_rol": "Co-autora",
        "autoria": "Gonz\u00e1lez Pache, Iba\u00f1ez, Garc\u00eda, Twaites",
        "integrantes": ["Abril Gonz\u00e1lez Pache", "Iba\u00f1ez", "Garc\u00eda Priscila", "Twaites"],
        "destacado": False,
        "orden_sitio": 10,
        "paginas_clave_manual": [1, 3, 5, 6, 7],
        "keywords_clave": ["esteriotipo", "pantal\u00f3n", "delantal", "accesorios", "cuchillo"],
        "resumen": "Investigaci\u00f3n y dise\u00f1o de indumentaria para carnicer\u00eda: tipolog\u00edas, materiales y accesorios.",
    },
    {
        "slug": "lila-jang-cruce-codigos",
        "pdf_glob": "Lila Jang*.pdf",
        "seccion_carpeta": "proceso",
        "seccion_sitio": "Proceso",
        "titulo": "Lila Jang \u2014 Cruce de c\u00f3digos",
        "categoria": "Referente art\u00edstico \u2192 Prenda",
        "tags": ["Lila Jang", "mobiliario", "deconstrucci\u00f3n", "TP4", "cruce de c\u00f3digos"],
        "anio": 2026,
        "curso": "Introducci\u00f3n al dise\u00f1o de indumentaria",
        "priscila_rol": "Co-autora",
        "autoria": "R\u00edos, Ram\u00edrez, Perini, Garc\u00eda",
        "integrantes": ["R\u00edos", "Ram\u00edrez", "Perini", "Garc\u00eda Priscila"],
        "destacado": False,
        "orden_sitio": 11,
        "paginas_clave_manual": [1, 2, 4, 6, 7, 8],
        "keywords_clave": ["Lathe", "patina", "bordado", "inspiraci\u00f3n"],
        "resumen": "Cruce entre escultura surrealista de Lila Jang y pieza de indumentaria.",
    },
    {
        "slug": "palacio-barolo",
        "pdf_glob": "Palacio Barolo*.pdf",
        "seccion_carpeta": "proceso",
        "seccion_sitio": "Proceso",
        "titulo": "Palacio Barolo",
        "categoria": "Investigaci\u00f3n arquitect\u00f3nica / Inspiraci\u00f3n",
        "tags": ["arquitectura", "Dante", "Buenos Aires", "Divina Comedia"],
        "anio": 2026,
        "curso": "Dise\u00f1o de Indumentaria I",
        "priscila_rol": "Co-autora",
        "autoria": "Gonz\u00e1lez Pache, Botarelli, Garc\u00eda, Novo",
        "integrantes": ["Abril Gonz\u00e1lez Pache", "Luc\u00eda Botarelli", "Priscila Garc\u00eda", "Martina Novo"],
        "destacado": False,
        "orden_sitio": 12,
        "paginas_clave_manual": [1, 4, 5, 6, 7, 8],
        "keywords_clave": ["inspiraci\u00f3n", "arquitectura", "Dante", "Divina Comedia"],
        "resumen": "Estudio del Palacio Barolo como fuente estructural y simb\u00f3lica para colecci\u00f3n.",
    },
    {
        "slug": "cascara-de-naranja",
        "pdf_glob": "Cascara de Naranja*.pdf",
        "seccion_carpeta": "investigacion",
        "seccion_sitio": "Proceso",
        "titulo": "C\u00e1scara de naranja \u2014 Orange Fiber",
        "categoria": "Investigaci\u00f3n textil / Sustentabilidad",
        "tags": ["sustentabilidad", "orange fiber", "celulosa", "biodegradable"],
        "anio": 2026,
        "curso": "Investigaci\u00f3n de materiales",
        "priscila_rol": "Autora principal",
        "autoria": "Garc\u00eda Priscila",
        "integrantes": ["Garc\u00eda Priscila"],
        "destacado": False,
        "orden_sitio": 20,
        "paginas_clave_manual": [1, 2, 3, 5, 6],
        "keywords_clave": ["fibra", "celulosa", "propiedades", "beneficios"],
        "resumen": "Investigaci\u00f3n sobre fibra de c\u00e1scara de naranja (Orange Fiber).",
    },
    {
        "slug": "rei-kawakubo",
        "pdf_glob": "Rei Kawakubo*.pdf",
        "seccion_carpeta": "investigacion",
        "seccion_sitio": "Proceso",
        "titulo": "Rei Kawakubo \u2014 Se anda diciendo II",
        "categoria": "Estudio de dise\u00f1ador referente",
        "tags": ["Rei Kawakubo", "Comme des Gar\u00e7ons", "deconstrucci\u00f3n", "volumen"],
        "anio": 2026,
        "curso": "Introducci\u00f3n al dise\u00f1o de indumentaria",
        "priscila_rol": "Co-autora",
        "autoria": "R\u00edos, Garc\u00eda, Ram\u00edrez, Perini, Soliverez",
        "integrantes": ["R\u00edos", "Garc\u00eda Priscila", "Ram\u00edrez", "Perini", "Soliverez"],
        "destacado": False,
        "orden_sitio": 21,
        "paginas_clave_manual": [1, 2, 4, 5, 6],
        "keywords_clave": ["deformaci\u00f3n", "voluminoso", "deconstrucci\u00f3n", "androgino"],
        "resumen": "An\u00e1lisis de c\u00f3digos formales en Rei Kawakubo y Comme des Gar\u00e7ons.",
    },
    {
        "slug": "ficha-producto-apal",
        "pdf_glob": "FICHA*.pdf",
        "seccion_carpeta": "tecnico",
        "seccion_sitio": "T\u00e9cnico",
        "titulo": "Ficha de producto APAL \u2014 Delantal de cocina",
        "categoria": "Producci\u00f3n industrial / Ficha t\u00e9cnica",
        "tags": ["ficha t\u00e9cnica", "APAL", "molder\u00eda", "confecci\u00f3n", "calidad", "modelista"],
        "anio": 2026,
        "curso": "T\u00e9cnicas de producci\u00f3n para la industria de la confecci\u00f3n",
        "priscila_rol": "Co-autora",
        "autoria": "Garc\u00eda, Gonz\u00e1lez Pache, Bottarelli, Mur\u00faa",
        "integrantes": ["Garc\u00eda Priscila", "Gonz\u00e1lez Pache Abril", "Bottarelli Luc\u00eda", "Mur\u00faa Agustina"],
        "destacado": True,
        "orden_sitio": 3,
        "paginas_clave_manual": [2, 3, 4, 5, 6, 7, 8, 9, 10],
        "keywords_clave": ["ficha", "medidas", "calidad", "detalles", "molder\u00eda", "consumo"],
        "resumen": "Fichas de producto APAL: presentaci\u00f3n, detalles, medidas y calidad del delantal.",
    },
]

RENDER_MATRIX = fitz.Matrix(1.25, 1.25)


def find_pdf(pattern: str) -> Path:
    matches = sorted(BASE.glob(pattern))
    if not matches:
        matches = sorted(PORTFOLIO.rglob(pattern))
    if not matches:
        raise FileNotFoundError(f"No PDF: {pattern}")
    return matches[0]


def detect_key_pages(doc: fitz.Document, keywords: list[str], manual: list[int]) -> list[int]:
    found: set[int] = set(manual)
    kw_lower = [k.lower() for k in keywords]
    for i in range(doc.page_count):
        text = doc[i].get_text("text").lower()
        if any(k in text for k in kw_lower):
            found.add(i + 1)
    return sorted(found)


def extract_pages(doc: fitz.Document, out_dir: Path) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: list[str] = []
    for i in range(doc.page_count):
        pix = doc[i].get_pixmap(matrix=RENDER_MATRIX, alpha=False)
        name = f"page-{i + 1:02d}.png"
        dest = out_dir / name
        pix.save(str(dest))
        paths.append(str(dest.relative_to(BASE)).replace("\\", "/"))
    return paths


def main() -> None:
    catalog: list[dict] = []

    for proj in PROJECTS:
        pdf_src = find_pdf(proj["pdf_glob"])
        folder = PORTFOLIO / proj["seccion_carpeta"] / proj["slug"]
        folder.mkdir(parents=True, exist_ok=True)

        pdf_dest = folder / f"{proj['slug']}.pdf"
        if pdf_src.resolve() != pdf_dest.resolve():
            if pdf_dest.exists():
                pdf_dest.unlink()
            shutil.move(str(pdf_src), str(pdf_dest))

        doc = fitz.open(pdf_dest)
        asset_dir = ASSETS / proj["slug"]
        if asset_dir.exists():
            shutil.rmtree(asset_dir)
        images = extract_pages(doc, asset_dir)
        key_pages = detect_key_pages(doc, proj["keywords_clave"], proj["paginas_clave_manual"])

        entry = {
            "id": proj["slug"],
            "titulo": proj["titulo"],
            "categoria": proj["categoria"],
            "tags": proj["tags"],
            "anio": proj["anio"],
            "curso": proj["curso"],
            "seccion_sitio": proj["seccion_sitio"],
            "seccion_carpeta": proj["seccion_carpeta"],
            "orden_sitio": proj["orden_sitio"],
            "destacado": proj["destacado"],
            "priscila_rol": proj["priscila_rol"],
            "autoria": proj["autoria"],
            "integrantes": proj["integrantes"],
            "resumen": proj["resumen"],
            "total_paginas": doc.page_count,
            "paginas_clave": key_pages,
            "pdf": str(pdf_dest.relative_to(BASE)).replace("\\", "/"),
            "carpeta": str(folder.relative_to(BASE)).replace("\\", "/"),
            "assets_dir": str(asset_dir.relative_to(BASE)).replace("\\", "/"),
            "imagenes": images,
        }
        if proj.get("nota_priscila"):
            entry["nota_priscila"] = proj["nota_priscila"]
        catalog.append(entry)
        doc.close()
        print(f"OK {proj['slug']}: {entry['total_paginas']} paginas")

    catalog.sort(key=lambda x: x["orden_sitio"])

    meta = {
        "clienta": "Priscila Garc\u00eda",
        "profesion": "Modelista / Dise\u00f1adora de indumentaria de alta costura",
        "generado": "2026-05-20",
        "total_proyectos": len(catalog),
        "total_imagenes": sum(p["total_paginas"] for p in catalog),
    }

    payload = {"meta": meta, "proyectos": catalog}
    CATALOG_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    fieldnames = [
        "id", "titulo", "categoria", "tags", "anio", "curso", "seccion_sitio",
        "priscila_rol", "autoria", "integrantes", "total_paginas", "paginas_clave",
        "destacado", "orden_sitio", "pdf", "assets_dir", "resumen",
    ]
    with CATALOG_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        for p in catalog:
            row = {**p}
            row["tags"] = "; ".join(p["tags"])
            row["integrantes"] = "; ".join(p["integrantes"])
            row["paginas_clave"] = ", ".join(str(x) for x in p["paginas_clave"])
            w.writerow(row)

    print(f"Catalogo: {CATALOG_JSON}")
    print(f"Imagenes: {meta['total_imagenes']}")


if __name__ == "__main__":
    main()
