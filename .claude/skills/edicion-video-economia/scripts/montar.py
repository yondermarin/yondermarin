#!/usr/bin/env python3
"""Monta el video final con ffmpeg (gratis): imágenes en pantalla, zooms y subtítulos.

Uso:
  python3 montar.py --video crudo.mp4 --plan plan.json --salida final.mp4 [--vista-previa]

plan.json:
{
  "subtitulos": "subtitulos.ass",                      (opcional)
  "zooms": [ {"inicio": 0.0, "fin": 4.0, "factor": 1.15} ],
  "imagenes": [
    {"inicio": 4.2, "fin": 9.0, "archivo": "grafica_01.png", "modo": "completa"},
    {"inicio": 9.5, "fin": 13.0, "archivo": "titular_cnbc.png", "modo": "esquina"}
  ]
}
modo: completa (tapa la cámara), mitad (lado derecho, Yon visible a la izquierda),
      esquina (arriba a la derecha, pequeña).
--vista-previa renderiza rápido a 540p para revisar antes del render final.
Los tiempos salen de tiempos.md (transcribir.py).
"""
import argparse
import json
import os
import subprocess


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--video", required=True)
    p.add_argument("--plan", required=True)
    p.add_argument("--salida", required=True)
    p.add_argument("--vista-previa", action="store_true")
    a = p.parse_args()

    plan = json.load(open(a.plan))
    base = os.path.dirname(os.path.abspath(a.plan))
    ruta = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    W, H = 1920, 1080

    # Zoom tipo "punch-in" con rampa corta de 0.25 s
    expr = "1"
    for z in plan.get("zooms", []):
        i, f, k = z["inicio"], z["fin"], z.get("factor", 1.15)
        rampa = f"min(1,(t-{i})/0.25)"
        expr += f"+between(t,{i},{f})*({k}-1)*{rampa}"
    filtros = [f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
               f"scale=w='trunc({W}*({expr})/2)*2':h='trunc({H}*({expr})/2)*2':eval=frame,"
               f"crop={W}:{H}:(in_w-{W})/2:(in_h-{H})/2,setsar=1[v0]"]

    entradas = ["-i", a.video]
    ultimo = "v0"
    for n, img in enumerate(plan.get("imagenes", []), 1):
        entradas += ["-loop", "1", "-i", ruta(img["archivo"])]
        modo = img.get("modo", "completa")
        if modo == "completa":
            esc, x, y = f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x0B2545", "0", "0"
        elif modo == "mitad":
            esc, x, y = f"scale={W//2 - 40}:-1", f"{W//2}", "(main_h-overlay_h)/2"
        else:
            esc, x, y = "scale=760:-1", f"{W-760-50}", "50"
        filtros.append(f"[{n}:v]{esc},format=rgba,fade=in:st={img['inicio']}:d=0.2:alpha=1[i{n}]")
        filtros.append(f"[{ultimo}][i{n}]overlay={x}:{y}:enable='between(t,{img['inicio']},{img['fin']})':"
                       f"shortest=1[v{n}]")
        ultimo = f"v{n}"

    if plan.get("subtitulos"):
        sub = ruta(plan["subtitulos"]).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
        filtros.append(f"[{ultimo}]subtitles='{sub}'[vs]")
        ultimo = "vs"
    if a.vista_previa:
        filtros.append(f"[{ultimo}]scale=960:540[vp]")
        ultimo = "vp"

    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + entradas + [
        "-filter_complex", ";".join(filtros), "-map", f"[{ultimo}]", "-map", "0:a?",
        "-c:v", "libx264", "-preset", "veryfast" if a.vista_previa else "medium",
        "-crf", "28" if a.vista_previa else "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", a.salida]
    subprocess.run(cmd, check=True)
    print(f"Video listo: {a.salida}")


if __name__ == "__main__":
    main()
