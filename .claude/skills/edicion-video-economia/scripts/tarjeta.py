#!/usr/bin/env python3
"""Crea imágenes para poner en pantalla con la marca del canal (sin derechos de terceros).

Tipos:
  titular  — tarjeta de noticia: medio, fecha y titular (cita corta con atribución)
  dato     — un número grande con explicación y fuente
  pregunta — pregunta abierta para el público (para lo NO verificado)

Uso:
  python3 tarjeta.py titular --medio CNBC --fecha "3 dic 2026" --texto "Bitcoin drops 12%..." --salida t1.png
  python3 tarjeta.py dato --numero "-27 %" --texto "Bitcoin del 2 al 5 de diciembre" --fuente "FRED (Coinbase)" --salida d1.png
  python3 tarjeta.py pregunta --texto "¿La IA ya puede romper el cifrado de Bitcoin?" --salida p1.png
Opción --formato 9:16 para cortos; --modo esquina crea una tarjeta pequeña con fondo transparente.
Requiere matplotlib.
"""
import argparse
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

AZUL, VERDE, ROJO, AMARILLO, BLANCO, GRIS = "#0B2545", "#2BB673", "#E63946", "#FFC300", "#FFFFFF", "#8DA9C4"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tipo", choices=["titular", "dato", "pregunta"])
    p.add_argument("--texto", required=True)
    p.add_argument("--medio", default="")
    p.add_argument("--fecha", default="")
    p.add_argument("--numero", default="")
    p.add_argument("--fuente", default="")
    p.add_argument("--color", choices=["rojo", "verde", "amarillo"], default="rojo")
    p.add_argument("--formato", choices=["16:9", "9:16"], default="16:9")
    p.add_argument("--modo", choices=["completa", "esquina"], default="completa")
    p.add_argument("--salida", required=True)
    a = p.parse_args()

    acento = {"rojo": ROJO, "verde": VERDE, "amarillo": AMARILLO}[a.color]
    vertical = a.formato == "9:16"
    esquina = a.modo == "esquina"
    tam = (8, 4.5) if esquina else ((10.8, 19.2) if vertical else (19.2, 10.8))
    fig = plt.figure(figsize=tam, dpi=100 if not esquina else 120)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    transparente = esquina
    if esquina:
        fig.patch.set_alpha(0)
        ax.add_patch(FancyBboxPatch((0.02, 0.04), 0.96, 0.92, boxstyle="round,pad=0.0,rounding_size=0.06",
                                    facecolor=AZUL, edgecolor=acento, linewidth=6))
    else:
        fig.patch.set_facecolor(AZUL)
    escala = 0.55 if esquina else (1.0 if not vertical else 0.95)
    ancho = 24 if esquina else (22 if vertical else 34)

    if a.tipo == "titular":
        ax.add_patch(plt.Rectangle((0.06, 0.78 if not esquina else 0.74), 0.06, 0.012 if not esquina else 0.03,
                                   color=acento))
        ax.text(0.06, 0.86 if not esquina else 0.84, f"{a.medio.upper()}  ·  {a.fecha}", color=acento,
                fontsize=44 * escala, fontweight="bold", va="center")
        ax.text(0.06, 0.68 if not esquina else 0.62, textwrap.fill(f"“{a.texto}”", ancho), color=BLANCO,
                fontsize=64 * escala, fontweight="bold", va="top", linespacing=1.25)
    elif a.tipo == "dato":
        ax.text(0.5, 0.62, a.numero, color=acento, fontsize=200 * escala, fontweight="bold", ha="center", va="center")
        ax.text(0.5, 0.36, textwrap.fill(a.texto, ancho), color=BLANCO, fontsize=56 * escala, ha="center",
                va="center", fontweight="bold")
    else:
        ax.text(0.5, 0.82, "PREGUNTA ABIERTA", color=AMARILLO, fontsize=46 * escala, fontweight="bold", ha="center")
        ax.text(0.5, 0.52, textwrap.fill(a.texto, ancho - 4), color=BLANCO, fontsize=70 * escala,
                fontweight="bold", ha="center", va="center", linespacing=1.25)
        ax.text(0.5, 0.28, "Déjame tu opinión en los comentarios", color=GRIS, fontsize=40 * escala, ha="center")
    if a.fuente:
        ax.text(0.06 if a.tipo == "titular" else 0.5, 0.08, f"Fuente: {a.fuente}", color=GRIS,
                fontsize=32 * escala, ha="left" if a.tipo == "titular" else "center")
    fig.savefig(a.salida, transparent=transparente, facecolor=None if transparente else AZUL)
    print(f"Imagen guardada: {a.salida}")


if __name__ == "__main__":
    main()
