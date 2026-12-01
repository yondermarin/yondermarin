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
        y salida_base_stencil.png (solo las líneas de separación de cada tono)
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
    p.add_argument("--tipo", choices=["auto", "color", "linea"], default="auto",
                   help="linea = diseño de solo líneas negras; auto lo detecta")
    p.add_argument("--asignar", choices=["auto", "luz", "rango"],
                   default="auto",
                   help="luz = por brillo; rango = reparte los colores en "
                        "todos los grises; auto = luz y si sobra un gris, rango")
    p.add_argument("--grosor-stencil", type=int, default=4,
                   help="grosor de línea del stencil (px a tamaño final)")
    p.add_argument("--trabajo", type=int, default=1400,
                   help="lado largo para analizar (más = más detalle)")
    a = p.parse_args()
    grises = [int(g) for g in a.grises.split(",")]
    nt = len(grises)

    img = cargar(a.entrada)
    # ¿diseño de solo línea (negro sobre blanco, casi sin grises)?
    g0 = np.asarray(img.convert("L"))
    hsv = np.asarray(img.convert("HSV"))
    medios = ((g0 > 50) & (g0 < 205)).mean()
    linea = a.tipo == "linea" or (a.tipo == "auto" and medios < 0.06
                                  and (hsv[..., 1] > 60).mean() < 0.03)
    if linea:
        a.colores = 2
        a.trabajo = max(a.trabajo, 2400)
        print("Tipo: diseño de línea (2 tonos: negro y blanco)")
    k = a.trabajo / max(img.size)
    w = img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)
    # quitar textura y grano sin perder bordes (suave en diseños de línea)
    if linea:
        w = w.filter(ImageFilter.MedianFilter(3))
    else:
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
    if linea:
        tono = np.where(norm < 0.5, 0, nt - 1)
    area = np.bincount(lab.ravel(), minlength=len(centros)) / lab.size
    medios = [i for i in np.argsort(lum) if 0 < tono[i] < nt - 1]
    area_medios = area[medios].sum() if medios else 0
    area_tono = [area[tono == t].sum() for t in range(1, nt - 1)]
    if medios and (a.asignar == "rango" or (
            a.asignar == "auto" and len(medios) >= 2
            and min(area_tono) < 0.15 * area_medios)):
        # repartir los colores intermedios (de oscuro a claro) para que
        # cada gris se lleve un área parecida
        acum = 0.0
        for i in medios:
            centro_ = (acum + area[i] / 2) / area_medios
            tono[i] = 1 + min(nt - 3, int(centro_ * (nt - 2)))
            acum += area[i]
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

    def fronteras(fm, solo_grises):
        b = np.zeros(fm.shape, bool)
        h_ = fm[:, 1:] != fm[:, :-1]
        v_ = fm[1:, :] != fm[:-1, :]
        if solo_grises:
            h_ &= (fm[:, 1:] > 0) & (fm[:, :-1] > 0)
            v_ &= (fm[1:, :] > 0) & (fm[:-1, :] > 0)
        b[:, 1:] |= h_
        b[1:, :] |= v_
        return b

    def engrosar(b, grosor):
        r = max(1, grosor // 2)
        yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
        b = ndimage.binary_dilation(b, structure=xx * xx + yy * yy <= r * r)
        lin = Image.fromarray((b * 255).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(1))
        return np.asarray(lin) > 127

    # STENCIL: solo las líneas de separación entre cada tono (incluye el
    # contorno de las zonas negras), sin rellenos
    st = np.full(final.shape, 255, np.uint8)
    st[engrosar(fronteras(final, False), a.grosor_stencil)] = 0
    # partes negras finas (líneas del dibujo) quedan como una sola línea,
    # las masas negras grandes quedan solo con su contorno
    negro = final == 0
    r = max(2, int(a.grosor_stencil * 1.5))
    yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
    grueso = ndimage.binary_opening(negro, structure=xx * xx + yy * yy <= r * r)
    st[negro & ~grueso] = 0
    if linea:
        st = np.where(negro, 0, 255).astype(np.uint8)
    Image.fromarray(st).save(f"{a.salida}_stencil.png", dpi=(300, 300))

    if a.separacion > 0:
        # línea negra entre dos tonos que no son negro (el negro ya separa)
        borde = engrosar(fronteras(final, True), a.separacion)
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
