#!/usr/bin/env python3
"""Yonderink - Zonas sólidas: cada zona del diseño = UN solo tono plano.

A diferencia de mapa_degradado.py (que corta píxel por píxel y deja manchas
cuando el original tiene textura), aquí primero se separa el diseño en zonas
de color, se limpian las manchitas y cada zona completa se rellena con un
único tono: negro, 3 grises (oscuro -> claro) y blanco.

Uso:
  python3 zonas_solidas.py diseno.png salida_base
        [--colores 10] [--min-zona 0.0004] [--grises 0,46,97,142,255]
        [--forzar 3:1,5:4] [--lado 3000] [--separacion 7] [--suave 1.2]

--colores   cuántos colores distintos buscar en el original (zonas)
--min-zona  zona más pequeña que se conserva (fracción del área total);
            lo más chico se absorbe en la zona vecina
--forzar    cambia el tono de un color detectado: "color:tono" (tono 0=negro
            ... 4=blanco). Los colores detectados se imprimen al correr.
Genera: salida_base_solido.png, salida_base_hoja.png (con círculos de batoque)
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from scipy import ndimage

NOMBRES = ["Negro", "Gris oscuro", "Gris medio", "Gris claro", "Blanco / piel"]


def cargar(ruta):
    im = ImageOps.exif_transpose(Image.open(ruta))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fondo = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(fondo, im)
    return im.convert("RGB")


def kmeans(x, k, it=25, seed=0):
    rng = np.random.default_rng(seed)
    # inicio k-means++ simple
    c = [x[rng.integers(len(x))]]
    for _ in range(1, k):
        d = np.min(((x[:, None, :] - np.array(c)[None]) ** 2).sum(-1), 1)
        c.append(x[rng.choice(len(x), p=d / d.sum())])
    c = np.array(c, dtype=np.float32)
    for _ in range(it):
        lab = np.argmin(((x[:, None, :] - c[None]) ** 2).sum(-1), 1)
        for j in range(k):
            if (lab == j).any():
                c[j] = x[lab == j].mean(0)
    return c


def asignar(img_arr, centros):
    flat = img_arr.reshape(-1, 3).astype(np.float32)
    out = np.empty(len(flat), dtype=np.int32)
    for i in range(0, len(flat), 400000):
        blk = flat[i:i + 400000]
        out[i:i + 400000] = np.argmin(
            ((blk[:, None, :] - centros[None]) ** 2).sum(-1), 1)
    return out.reshape(img_arr.shape[:2])


def limpiar(lab, min_px, proteger=(), min_px_prot=8):
    """Zonas conectadas más pequeñas que min_px toman la etiqueta vecina.
    Las etiquetas en `proteger` (blanco y negro: dientes, ojos, brillos)
    solo se borran si son menores que min_px_prot."""
    for _ in range(3):
        malo = np.zeros(lab.shape, bool)
        for v in np.unique(lab):
            comp, n = ndimage.label(lab == v)
            if n == 0:
                continue
            tam = np.bincount(comp.ravel())
            lim = min_px_prot if v in proteger else min_px
            chicos = np.where(tam < lim)[0]
            chicos = chicos[chicos != 0]
            if len(chicos):
                malo |= np.isin(comp, chicos)
        if not malo.any():
            break
        _, idx = ndimage.distance_transform_edt(malo, return_indices=True)
        lab = lab[idx[0], idx[1]]
    return lab


def main():
    p = argparse.ArgumentParser()
    p.add_argument("entrada")
    p.add_argument("salida")
    p.add_argument("--colores", type=int, default=10)
    p.add_argument("--min-zona", type=float, default=0.0006)
    p.add_argument("--min-detalle", type=float, default=0.00008,
                   help="tamaño mínimo para detalles en blanco o negro "
                        "(dientes, ojos, brillos); fracción del área")
    p.add_argument("--grises", default="0,46,97,142,255")
    p.add_argument("--forzar", default="")
    p.add_argument("--lado", type=int, default=3000)
    p.add_argument("--separacion", type=int, default=7,
                   help="grosor (px a tamaño final) de la línea negra entre "
                        "tonos distintos; 0 = sin línea")
    p.add_argument("--suave", type=float, default=1.2,
                   help="redondeo de las formas (más = formas más simples)")
    p.add_argument("--trabajo", type=int, default=1400,
                   help="lado largo para analizar (más = más detalle)")
    a = p.parse_args()
    grises = [int(g) for g in a.grises.split(",")]
    nt = len(grises)

    img = cargar(a.entrada)
    k = a.trabajo / max(img.size)
    w = img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)
    # quitar textura y grano sin perder bordes
    w = w.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MedianFilter(5))
    arr = np.asarray(w, dtype=np.float32)

    muestra = arr.reshape(-1, 3)[::max(1, arr.shape[0] * arr.shape[1] // 40000)]
    centros = kmeans(muestra, a.colores)
    lab = asignar(arr, centros)
    # tono de cada color según su luz, estirando de la más oscura a la más clara
    lum = centros @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    lo, hi = lum.min(), lum.max()
    norm = (lum - lo) / max(1e-6, hi - lo)
    tono = np.clip(np.round(norm * (nt - 1)), 0, nt - 1).astype(int)
    for par in filter(None, a.forzar.split(",")):
        c, t = (int(v) for v in par.split(":"))
        tono[c] = t
    print("color | RGB detectado | luz | tono")
    for i in np.argsort(lum):
        r, g, b = (int(v) for v in centros[i])
        print(f"{i:>5} | ({r:3},{g:3},{b:3}) | {lum[i]:5.0f} | {tono[i]} {NOMBRES[min(tono[i], 4)] if nt == 5 else ''}")

    prot_px = max(8, int(a.min_detalle * lab.size))
    extremos = [i for i in range(len(tono)) if tono[i] in (0, nt - 1)]
    lab = limpiar(lab, max(8, int(a.min_zona * lab.size)), extremos, prot_px)
    tmap = tono[lab]
    tmap = limpiar(tmap, max(8, int(a.min_zona * tmap.size)), (0, nt - 1), prot_px)

    # escalar a salida con bordes suaves y volver a dejar tonos puros
    K = a.lado / max(tmap.shape)
    gris_lut = np.array(grises, dtype=np.float32)
    capas = []
    size = (round(tmap.shape[1] * K), round(tmap.shape[0] * K))
    for t in range(nt):
        m = Image.fromarray(((tmap == t) * 255).astype(np.uint8))
        m = m.resize(size, Image.BICUBIC).filter(
            ImageFilter.GaussianBlur(K * a.suave))
        capas.append(np.asarray(m, dtype=np.float32))
    final = np.argmax(np.stack(capas), 0)
    salida = gris_lut[final].astype(np.uint8)
    if a.separacion > 0:
        # línea negra en cada frontera entre dos tonos distintos
        borde = np.zeros(final.shape, bool)
        # solo entre dos tonos que no son negro (el negro ya separa)
        h_ = (final[:, 1:] != final[:, :-1]) & (final[:, 1:] > 0) & (final[:, :-1] > 0)
        v_ = (final[1:, :] != final[:-1, :]) & (final[1:, :] > 0) & (final[:-1, :] > 0)
        borde[:, 1:] |= h_
        borde[1:, :] |= v_
        r = max(1, a.separacion // 2)
        yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
        disco = xx * xx + yy * yy <= r * r
        borde = ndimage.binary_dilation(borde, structure=disco)
        lin = Image.fromarray((borde * 255).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(1))
        borde = np.asarray(lin) > 127
        salida[borde] = 0
        final = np.where(borde, 0, final)
    sol = Image.fromarray(salida).convert("RGB")
    sol.save(f"{a.salida}_solido.png", dpi=(300, 300))

    print("Tono | gris | % del diseño")
    for t in range(nt):
        print(f"{t} | {grises[t]} | {100 * (final == t).mean():.1f}%")

    # hoja con círculos de batoque
    W, H = sol.size
    hoja = Image.new("RGB", (W + int(W * 0.28), H), "white")
    hoja.paste(sol, (0, 0))
    d = ImageDraw.Draw(hoja)
    s = int(min(W * 0.14, H / (nt + 1) * 0.7))
    x = W + int(W * 0.07)
    try:
        f = ImageFont.truetype("DejaVuSans.ttf", max(14, int(s * 0.17)))
    except OSError:
        f = ImageFont.load_default()
    nombres = NOMBRES if nt == 5 else [f"Tono {i + 1}" for i in range(nt)]
    for i, t in enumerate(range(nt)):
        y = int(H * 0.04) + i * int(H / nt)
        g = grises[t]
        d.ellipse([x, y, x + s, y + s], fill=(g, g, g), outline="black", width=4)
        d.text((x - 10, y + s + 8), nombres[t], fill="black", font=f)
    hoja.save(f"{a.salida}_hoja.png", dpi=(300, 300))


if __name__ == "__main__":
    main()
