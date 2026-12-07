#!/usr/bin/env python3
"""Gráfica de línea o barras con la marca del canal de economía (16:9 o 9:16).

Uso:
  python3 grafica.py --csv datos.csv --titulo "La inflación bajó" \
     --fuente "BLS vía FRED, oct 2026" --unidad "%" --formato 16:9 --salida g.png
  python3 grafica.py --barras "Renta:1450,Comida:620,Gasolina:180" --titulo "Tu mes" \
     --fuente "Ejemplo" --unidad "$" --salida g.png
Opciones: --yoy convierte un índice en cambio % de 12 meses (para IPC/CPI);
          --resaltar-ultimo marca el último valor.
Requiere matplotlib (pip install matplotlib).
"""
import argparse
import csv
from datetime import date

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AZUL, VERDE, ROJO, AMARILLO, BLANCO, GRIS = "#0B2545", "#2BB673", "#E63946", "#FFC300", "#FFFFFF", "#8DA9C4"


def leer_csv(ruta):
    fechas, valores = [], []
    with open(ruta) as f:
        for fila in csv.DictReader(f):
            try:
                fechas.append(date.fromisoformat(fila["fecha"]))
                valores.append(float(fila["valor"]))
            except (ValueError, KeyError):
                continue
    return fechas, valores


def a_yoy(fechas, valores):
    idx = {(d.year, d.month): v for d, v in zip(fechas, valores)}
    f2, v2 = [], []
    for d, v in zip(fechas, valores):
        previo = idx.get((d.year - 1, d.month))
        if previo:
            f2.append(d)
            v2.append((v / previo - 1) * 100)
    return f2, v2


def fmt(v, unidad):
    if unidad == "$":
        return f"${v:,.0f}" if abs(v) >= 100 else f"${v:,.2f}"
    if unidad == "%":
        return f"{v:.1f} %"
    return f"{v:,.1f}{(' ' + unidad) if unidad else ''}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--csv")
    p.add_argument("--barras", help='"Etiqueta:valor,Etiqueta:valor"')
    p.add_argument("--titulo", required=True)
    p.add_argument("--fuente", required=True)
    p.add_argument("--unidad", default="")
    p.add_argument("--formato", choices=["16:9", "9:16"], default="16:9")
    p.add_argument("--yoy", action="store_true")
    p.add_argument("--resaltar-ultimo", action="store_true")
    p.add_argument("--salida", required=True)
    a = p.parse_args()

    vertical = a.formato == "9:16"
    fig = plt.figure(figsize=(10.8, 19.2) if vertical else (19.2, 10.8), dpi=100)
    fig.patch.set_facecolor(AZUL)
    ax = fig.add_axes([0.1, 0.25, 0.82, 0.5] if vertical else [0.07, 0.14, 0.88, 0.66])
    ax.set_facecolor(AZUL)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color(GRIS)
    ax.tick_params(colors=BLANCO, labelsize=26 if vertical else 22)
    ax.grid(axis="y", color=GRIS, alpha=0.25)

    if a.barras:
        pares = [x.split(":") for x in a.barras.split(",")]
        etiquetas = [e.strip() for e, _ in pares]
        valores = [float(v) for _, v in pares]
        colores = [AMARILLO if a.resaltar_ultimo and i == len(valores) - 1 else VERDE for i in range(len(valores))]
        barras = ax.bar(etiquetas, valores, color=colores)
        for b, v in zip(barras, valores):
            ax.text(b.get_x() + b.get_width() / 2, b.get_height(), fmt(v, a.unidad), ha="center",
                    va="bottom", color=BLANCO, fontsize=30 if vertical else 28, fontweight="bold")
    else:
        fechas, valores = leer_csv(a.csv)
        if a.yoy:
            fechas, valores = a_yoy(fechas, valores)
        if not valores:
            raise SystemExit("No hay datos para graficar.")
        ax.plot(fechas, valores, color=VERDE, linewidth=6)
        if a.unidad == "%" and min(valores) < 0 < max(valores):
            ax.axhline(0, color=GRIS, linewidth=2)
        if a.resaltar_ultimo:
            ax.scatter([fechas[-1]], [valores[-1]], color=AMARILLO, s=400, zorder=5)
            meses = "ene feb mar abr may jun jul ago sep oct nov dic".split()
            etiqueta = f"{fmt(valores[-1], a.unidad)} ({meses[fechas[-1].month-1]} {fechas[-1].year})"
            ax.annotate(etiqueta, (fechas[-1], valores[-1]), xytext=(-30, 60),
                        textcoords="offset points", ha="right", color=AMARILLO,
                        fontsize=44 if vertical else 40, fontweight="bold")

    fig.text(0.07 if not vertical else 0.08, 0.9 if not vertical else 0.85, a.titulo, color=BLANCO,
             fontsize=58 if vertical else 56, fontweight="bold", wrap=True, va="top")
    fig.text(0.07 if not vertical else 0.08, 0.04 if not vertical else 0.18, f"Fuente: {a.fuente}",
             color=GRIS, fontsize=26 if vertical else 22)
    fig.savefig(a.salida, facecolor=AZUL)
    print(f"Gráfica guardada: {a.salida}")


if __name__ == "__main__":
    main()
