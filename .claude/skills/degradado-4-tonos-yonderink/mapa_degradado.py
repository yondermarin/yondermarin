#!/usr/bin/env python3
"""Yonderink - Mapa de degradado en 4 tonos (negro, gris oscuro, gris claro, blanco).

Replica el "Mapa de degradado" de Procreate con paradas duras: cada tono de
luz del diseño cae en uno de los 4 batoques (tapas de tinta).

Uso:
  python3 mapa_degradado.py diseno.png salida_base [--tonos 4]
        [--cortes 25,50,75] [--auto] [--suavizado 2] [--limpieza 5]
        [--grises 0,85,170,255] [--lado 0] [--sin-normalizar] [--paleta pareja|llamas]

Genera:
  salida_base_tonos.png      -> diseño en los 4 tonos (negro/gris/gris/blanco)
  salida_base_color.png      -> mismo mapa en colores falsos (para ver zonas)
  salida_base_comparacion.png-> original | tonos | colores + leyenda con %
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

# Colores falsos estilo video (negro/púrpura -> magenta -> naranja -> verde)
FALSOS = {
    2: [(0, 0, 0), (60, 220, 80)],
    3: [(40, 0, 70), (255, 140, 0), (60, 220, 80)],
    4: [(40, 0, 70), (220, 0, 200), (255, 140, 0), (60, 220, 80)],
    5: [(40, 0, 70), (220, 0, 200), (255, 60, 60), (255, 170, 0), (60, 220, 80)],
}
NOMBRES = {
    2: ["Negro sólido", "Blanco / piel"],
    3: ["Negro sólido", "Gris medio", "Blanco / piel"],
    4: ["Negro sólido", "Gris oscuro", "Gris claro", "Blanco / piel"],
    5: ["Negro sólido", "Gris oscuro", "Gris medio", "Gris claro", "Blanco / piel"],
}


def cargar(ruta):
    im = Image.open(ruta)
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fondo = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(fondo, im)
    return im.convert("RGB")


def luminancia(rgb):
    a = np.asarray(rgb, dtype=np.float32)
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("entrada")
    p.add_argument("salida")
    p.add_argument("--tonos", type=int, default=4, choices=[2, 3, 4, 5])
    p.add_argument("--cortes", default=None,
                   help="porcentajes de luz donde cambia el tono, ej 25,50,75")
    p.add_argument("--auto", action="store_true",
                   help="cortes por cuantiles: cada tono ocupa área parecida")
    p.add_argument("--suavizado", type=float, default=2.0,
                   help="desenfoque antes de cortar (quita ruido/textura)")
    p.add_argument("--limpieza", type=int, default=5,
                   help="filtro de mediana después de cortar (impar, 0=nada)")
    p.add_argument("--grises", default=None,
                   help="valores 0-255 de cada tono, ej 0,85,170,255")
    p.add_argument("--sin-normalizar", action="store_true",
                   help="no estirar el contraste antes de cortar")
    p.add_argument("--paleta", choices=["pareja", "llamas"], default="pareja",
                   help="llamas = paleta de referencia de Yon: 4 tintas "
                        "(0,46,97,142) + blanco piel (fuerza 5 tonos)")
    p.add_argument("--lado", type=int, default=0,
                   help="redimensionar lado largo (0 = tamaño original)")
    a = p.parse_args()
    if a.paleta == "llamas":
        a.tonos = 5
        a.grises = a.grises or "0,46,97,142,255"
    n = a.tonos

    img = cargar(a.entrada)
    if a.lado:
        k = a.lado / max(img.size)
        img = img.resize((round(img.width * k), round(img.height * k)),
                         Image.LANCZOS)

    gris = Image.fromarray(np.clip(luminancia(img), 0, 255).astype(np.uint8))
    if not a.sin_normalizar:
        gris = ImageOps.autocontrast(gris, cutoff=1)
    if a.suavizado > 0:
        gris = gris.filter(ImageFilter.GaussianBlur(a.suavizado))
    L = np.asarray(gris, dtype=np.float32)

    if a.cortes:
        cortes = [float(c) * 2.55 for c in a.cortes.split(",")]
    elif a.auto:
        cortes = list(np.percentile(L, [100 * i / n for i in range(1, n)]))
    else:
        cortes = [255 * i / n for i in range(1, n)]
    if len(cortes) != n - 1:
        raise SystemExit(f"--cortes necesita {n - 1} valores para {n} tonos")

    idx = np.digitize(L, sorted(cortes)).astype(np.uint8)  # 0 = más oscuro
    if a.limpieza and a.limpieza > 1:
        k = a.limpieza if a.limpieza % 2 else a.limpieza + 1
        idx = np.asarray(Image.fromarray(idx * 50).filter(
            ImageFilter.MedianFilter(k))) // 50

    if a.grises:
        valores = [int(v) for v in a.grises.split(",")]
    else:
        valores = [round(255 * i / (n - 1)) for i in range(n)]
    lut_g = np.array([[v, v, v] for v in valores], dtype=np.uint8)
    lut_c = np.array(FALSOS[n], dtype=np.uint8)
    tonos = Image.fromarray(lut_g[idx])
    color = Image.fromarray(lut_c[idx])
    tonos.save(f"{a.salida}_tonos.png", dpi=(300, 300))
    color.save(f"{a.salida}_color.png", dpi=(300, 300))

    # Hoja de comparación con leyenda
    w, h = img.size
    esc = min(1.0, 900 / h)
    tw, th = round(w * esc), round(h * esc)
    paneles = [im.resize((tw, th), Image.LANCZOS) for im in (img, tonos, color)]
    alto_ley = 60 + 44 * n
    hoja = Image.new("RGB", (tw * 3 + 40, th + alto_ley), "white")
    for i, pn in enumerate(paneles):
        hoja.paste(pn, (10 + i * (tw + 10), 10))
    d = ImageDraw.Draw(hoja)
    try:
        f = ImageFont.truetype("DejaVuSans.ttf", 22)
    except OSError:
        f = ImageFont.load_default()
    total = idx.size
    y = th + 30
    print("Tono | valor | % del diseño")
    for t in range(n):
        pct = 100 * (idx == t).sum() / total
        g = int(valores[t])
        d.rectangle([20, y, 60, y + 32], fill=(g, g, g), outline="black")
        d.rectangle([70, y, 110, y + 32], fill=tuple(int(c) for c in lut_c[t]),
                    outline="black")
        d.text((125, y + 4), f"Batoque {t + 1}: {NOMBRES[n][t]}  "
               f"(gris {g})  {pct:.1f}%", fill="black", font=f)
        print(f"{t + 1}. {NOMBRES[n][t]} | {g} | {pct:.1f}%")
        y += 44
    hoja.save(f"{a.salida}_comparacion.png")
    print("Cortes (0-255):", ", ".join(f"{c:.0f}" for c in sorted(cortes)))


if __name__ == "__main__":
    main()
