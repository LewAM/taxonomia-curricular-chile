#!/usr/bin/env python3
"""Extrae, verbatim, todos los Objetivos de Aprendizaje (OA) numerados de las
Bases Curriculares 1° a 6° básico (Mineduc, ed. 2018, Decretos 433 y 439/2012).

Uso: python3 scripts/extract_oas.py ruta/bases.pdf  > fuentes/oas-bases-2012.json
Requiere: pip install pymupdf

Solo toma los OA numerados de la sección "Ejes" de cada grado. Las Habilidades
(a, b, c…) y Actitudes (A, B, C…) son transversales y no se extraen.
"""
import json, re, sys
import pymupdf

SUBJECTS = {  # encabezado en el PDF → (código Mineduc, nombre)
    "Artes Visuales": ("AR", "Artes Visuales"),
    "Ciencias Naturales": ("CN", "Ciencias Naturales"),
    "Educación Física y Salud": ("EF", "Educación Física y Salud"),
    "Historia, Geografía y Ciencias Sociales": ("HI", "Historia, Geografía y Ciencias Sociales"),
    "Tecnología": ("TE", "Tecnología"),
    "Matemática": ("MA", "Matemática"),
    "Idioma Extranjero Inglés": ("IN", "Inglés"),
    "Lenguaje y Comunicación": ("LE", "Lenguaje y Comunicación"),
    "Música": ("MU", "Música"),
    "Orientación": ("OR", "Orientación"),
}
TITLE_ON = re.compile(r"\bEjes\b")
TITLE_OFF = re.compile(r"Habilidades|Actitudes")
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
# Correcciones de maquetación (fracciones apiladas que el texto del PDF desordena),
# verificadas contra la imagen de la página.
FIXES = {
    "MA03.OA.11": [("1 4 , 1 3 , 1 2 , 2 3 , 3 4 :", "1/4, 1/3, 1/2, 2/3, 3/4:")],
    "MA04.OA.08": [("(por ejemplo: 1 , 1 , 1 , 1 , 1 ) con 100 8 5 4 2 material",
                    "(por ejemplo: 1/100, 1/8, 1/5, 1/4, 1/2) con material")],
}
OA_START = re.compile(r"^(\d{1,2})[\t ]+(.*)$")


def lines_of(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"].strip()]
            if not spans:
                continue
            text = ""
            for sp in l["spans"]:
                t = sp["text"]
                if sp["size"] < 8 and "Picto" not in sp["font"] and t.strip():
                    if t.strip().isdigit():           # superíndice: exponente (m², m³) o nota al pie
                        t = t.strip().translate(SUP) if text.rstrip().endswith("m") else ""
                    elif t.strip() == "o":            # ordinal / grado volado
                        t = "º"
                text += t
            text = text.replace("\u00a0", " ").strip()
            out.append({"x": l["bbox"][0], "y": l["bbox"][1], "size": spans[0]["size"],
                        "font": spans[0]["font"], "text": text})
    # misma fila si las líneas están a menos de 3 pt de altura (número y texto del OA)
    out.sort(key=lambda d: d["y"])
    row, y0 = -1, -99
    for d in out:
        if d["y"] - y0 > 3:
            row, y0 = row + 1, d["y"]
        d["row"] = row
    out.sort(key=lambda d: (d["row"], d["x"]))
    return out


def page_context(lines):
    """(subject, grade) si el encabezado de la página los trae; 'stop' si es otra sección."""
    head = " | ".join(l["text"] for l in lines if l["y"] < 45)
    subj = next((s for s in SUBJECTS if s in head), None)
    g = re.search(r"([1-6])º [bB]ásico", head)
    if subj and g:
        return subj, int(g.group(1))
    if subj and re.search(r"Introducci|Organizaci|Glosario|Referencias|Bibliograf", head):
        return "stop"
    return None


def join_text(parts):
    """Une líneas: quita guion de corte de palabra y normaliza viñetas a '; '."""
    s = ""
    for p in parts:
        is_bullet = p.startswith("ú")
        p = re.sub(r"^ú\s*", "", p).strip()
        if not s:
            s = p
        elif is_bullet:
            s = s.rstrip(";, ") + ("; " if not s.rstrip().endswith(":") else " ") + p
        elif s.endswith("-") and p[:1].islower():
            s = s[:-1] + p
        elif s.endswith("-"):
            s = s + p
        else:
            s = s + " " + p
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace(": ;", ":")
    # subtítulo de sub-eje en Ciencias Naturales que queda pegado al final del OA anterior
    s = re.sub(r"\s+Cuerpo humano y salud$", "", s)
    return s


def extract(pdf_path):
    doc = pymupdf.open(pdf_path)
    pages = [lines_of(doc[i]) for i in range(len(doc))]
    # 1) contexto por página: tramos separados por portadas/páginas vacías
    ctxs, run = [None] * len(pages), []
    def flush(run):
        found = None
        for i in run:
            pc = page_context(pages[i])
            if pc == "stop":
                found = "stop"
            elif pc:
                found = pc
            ctxs[i] = found if found != "stop" else None
        first = next((ctxs[i] for i in run if ctxs[i]), None)
        for i in run:                      # páginas antes del primer encabezado del tramo
            if ctxs[i] is None and page_context(pages[i]) is None and first and \
               all(ctxs[j] is None for j in run if j < i):
                ctxs[i] = first
    for i, lines in enumerate(pages):
        body = [l for l in lines if l["y"] >= 45]
        if len("".join(l["text"] for l in body)) < 40:
            flush(run); run = []
        else:
            run.append(i)
    flush(run)

    result, cur, mode, eje, prev_ctx = {}, None, False, None, None
    def close():
        nonlocal cur
        if cur:
            subj, grade, n, e, parts = cur
            result.setdefault((subj, grade), []).append({"n": n, "eje": e, "text": join_text(parts)})
        cur = None

    for i, lines in enumerate(pages):
        ctx = ctxs[i]
        if ctx != prev_ctx:
            close(); mode, eje = False, None
        prev_ctx = ctx
        if not ctx:
            continue
        body = [l for l in lines if l["y"] >= 45]
        # nombres de eje: bloques de líneas de 15–22 pt en la columna izquierda
        labels, blk = [], []
        for l in sorted((l for l in body if 15 <= l["size"] < 25 and l["x"] < 170), key=lambda d: d["y"]):
            if blk and l["y"] - blk[-1]["y"] < 30:
                blk.append(l)
            else:
                if blk: labels.append(blk)
                blk = [l]
        if blk: labels.append(blk)
        labels = [(b[0]["y"], re.sub(r"\s+", " ", " ".join(x["text"] for x in b)).strip()) for b in labels]
        for l in body:
            t = l["text"]
            if l["size"] >= 25:                          # títulos de sección
                if TITLE_OFF.search(t):
                    close(); mode = False
                elif TITLE_ON.search(t) or t.startswith("Objetivos de Aprendizaje"):
                    close(); mode = True
                continue
            if l["size"] >= 14 or not mode or l["x"] < 150 or l["size"] < 3:
                continue
            m = OA_START.match(t) or re.match(r"^(\d{1,2})$()", t)
            if m and l["font"] == "Digna" and 9 < l["size"] < 12:
                close()
                above = [name for y, name in labels if y <= l["y"] + 12]
                if above: eje = above[-1]
                cur = (ctx[0], ctx[1], int(m.group(1)), eje, [m.group(2)] if m.group(2) else [])
            elif cur:
                cur[4].append(t)
    close()
    return result


if __name__ == "__main__":
    res = extract(sys.argv[1])
    out = []
    for (subj, grade), oas in res.items():
        code, name = SUBJECTS[subj]
        for o in oas:
            for old, new in FIXES.get(f"{code}{grade:02d}.OA.{o['n']:02d}", []):
                assert old in o["text"], (code, grade, o["n"], old)
                o["text"] = o["text"].replace(old, new)
            out.append({"key": f"cl-bases-2012:{code}{grade:02d}.OA.{o['n']:02d}",
                        "code": f"{code}{grade:02d} OA {o['n']:02d}", "subject": name,
                        "grade": f"{grade}° básico", "eje": o["eje"], "description": o["text"]})
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
