#!/usr/bin/env python3
"""Regenera la sección de estado del README según la fecha de hoy (hora de Chile).

Las fechas vienen del calendario oficial de la cohorte 2026-3
(Estudiantes Calendarios MCDI 2026-3 elearning_ 26 octubre.xlsx).
Si la universidad cambia una fecha, edítala en CALENDARIO y vuelve a ejecutar:

    python3 scripts/actualizar_estado.py
"""
from __future__ import annotations

import datetime as dt
import os
import re
import sys
from zoneinfo import ZoneInfo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(RAIZ, "README.md")
INICIO, FIN = "<!-- ESTADO:INICIO -->", "<!-- ESTADO:FIN -->"

D = dt.date
# (código, nombre, semanas, inicio, término, nota)
CALENDARIO = [
    ("UNI", "Actividades unitarias (semana de inducción)", 1, D(2026, 10, 26), D(2026, 11, 1), ""),
    ("MCDI500", "Programación para la Ciencia de Datos", 3, D(2026, 11, 2), D(2026, 11, 22), ""),
    ("MCDI501", "Estadística Computacional para la Toma de Decisiones", 3, D(2026, 11, 23), D(2026, 12, 13), ""),
    ("MCDI502", "Gestión de Datos y Tecnologías Big Data", 3, D(2026, 12, 14), D(2027, 1, 17), "Incluye receso Navidad/Año Nuevo (2 semanas)"),
    ("MCDI503", "Exploración Inteligente de Datos", 3, D(2027, 3, 15), D(2027, 4, 11), "Después del receso de febrero; incluye receso Semana Santa"),
    ("MCDI504", "Machine Learning I", 4, D(2027, 4, 12), D(2027, 5, 9), ""),
    ("MCDI505", "Análisis de Series de Tiempo", 4, D(2027, 5, 10), D(2027, 6, 6), ""),
    ("MCDI506", "Evaluación de Arquitecturas", 2, D(2027, 6, 7), D(2027, 6, 20), ""),
    ("MCDI507", "Storytelling con Datos", 2, D(2027, 6, 21), D(2027, 7, 4), ""),
    ("MCDI508", "Machine Learning II", 4, D(2027, 7, 5), D(2027, 8, 1), ""),
    ("MCDI517", "Certificación: **Diplomado en Ciencia de Datos**", 2, D(2027, 7, 19), D(2027, 8, 1), "En paralelo a MCDI508"),
    ("MCDI509", "Deep Learning", 3, D(2027, 8, 2), D(2027, 8, 22), ""),
    ("MCDI510", "Natural Language Processing & Text Mining", 3, D(2027, 8, 23), D(2027, 9, 12), ""),
    ("MCDI511", "Ética y Gobernanza en Inteligencia Artificial", 2, D(2027, 9, 20), D(2027, 10, 3), "Después del receso de Fiestas Patrias"),
    ("MCDI512", "Visión Artificial", 3, D(2027, 10, 4), D(2027, 10, 24), ""),
    ("MCDI513", "Generative AI", 3, D(2027, 10, 25), D(2027, 11, 14), ""),
    ("MCDI514", "Sistemas Multiagente y Toma de Decisiones Distribuida", 3, D(2027, 11, 15), D(2027, 12, 5), ""),
    ("MCDI515", "Inteligencia Artificial Explicativa (XAI)", 3, D(2027, 12, 6), D(2028, 1, 9), "Incluye receso Navidad/Año Nuevo (2 semanas)"),
    ("MCDI516", "**Capstone Project (AFG)**", 12, D(2028, 1, 10), D(2028, 5, 28), "Incluye recesos de febrero y Semana Santa"),
    ("MCDI518", "Certificación: **Diplomado en Inteligencia Artificial**", 2, D(2028, 3, 20), D(2028, 4, 2), "En paralelo al Capstone"),
]

MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()


def f(d: dt.date) -> str:
    return f"{d.day} {MESES[d.month - 1]} {d.year}"


def carpeta(codigo: str) -> str:
    return f"[`{codigo}/`]({codigo}/)" if os.path.isdir(os.path.join(RAIZ, codigo)) else "—"


def generar(hoy: dt.date) -> str:
    cal = sorted(CALENDARIO, key=lambda c: (c[3], c[0]))
    hechas = [c for c in cal if c[4] < hoy]
    curso = [c for c in cal if c[3] <= hoy <= c[4]]
    prox = [c for c in cal if c[3] > hoy]
    total = len(cal)
    pct = round(100 * len(hechas) / total)
    barra = "█" * (pct // 5) + "░" * (20 - pct // 5)

    o = [
        "## Estado del programa",
        "",
        f"_Actualizado automáticamente el {f(hoy)}. Fechas: calendario oficial de la cohorte 2026-3, que puede cambiar._",
        "",
        f"`{barra}` **{len(hechas)} de {total}** actividades terminadas ({pct} %)",
        "",
        "| ✅ Terminadas | 🟡 En curso | ⏳ Pendientes | Fin del programa |",
        "|:-:|:-:|:-:|:-:|",
        f"| {len(hechas)} | {len(curso)} | {len(prox)} | {f(max(c[4] for c in cal))} |",
        "",
        "### 🟡 En curso",
        "",
    ]
    if curso:
        o += ["| Código | Asignatura | Inicio | Término | Días restantes | Carpeta |", "|---|---|---|---|:-:|---|"]
        o += [f"| {c[0]} | {c[1]} | {f(c[3])} | {f(c[4])} | {(c[4] - hoy).days} | {carpeta(c[0])} |" for c in curso]
    else:
        sig = prox[0] if prox else None
        o.append(f"Ninguna (receso). Próxima: **{sig[0]} · {sig[1]}** desde el {f(sig[3])}." if sig else "Programa terminado 🎓")
    o += ["", "### ✅ Terminadas", ""]
    if hechas:
        o += ["| Código | Asignatura | Semanas | Inicio | Término | Carpeta |", "|---|---|:-:|---|---|---|"]
        o += [f"| {c[0]} | {c[1]} | {c[2]} | {f(c[3])} | {f(c[4])} | {carpeta(c[0])} |" for c in hechas]
    else:
        o.append("Ninguna todavía.")
    o += ["", "### ⏳ Próximas", ""]
    if prox:
        o += ["| Código | Asignatura | Semanas | Inicio | Término | Nota |", "|---|---|:-:|---|---|---|"]
        o += [f"| {c[0]} | {c[1]} | {c[2]} | {f(c[3])} | {f(c[4])} | {c[5]} |" for c in prox]
    else:
        o.append("Ninguna.")
    return "\n".join(o)


def main() -> int:
    hoy = dt.datetime.now(ZoneInfo("America/Santiago")).date()
    if len(sys.argv) > 1:  # para probar: scripts/actualizar_estado.py 2027-05-01
        hoy = dt.date.fromisoformat(sys.argv[1])
    texto = open(README, encoding="utf-8").read()
    patron = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN), re.S)
    if not patron.search(texto):
        sys.exit(f"No encontré los marcadores {INICIO} / {FIN} en README.md")
    nuevo = patron.sub(lambda _: f"{INICIO}\n{generar(hoy)}\n{FIN}", texto)
    if nuevo != texto:
        open(README, "w", encoding="utf-8").write(nuevo)
        print("README actualizado")
    else:
        print("Sin cambios")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
