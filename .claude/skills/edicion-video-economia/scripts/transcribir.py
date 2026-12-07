#!/usr/bin/env python3
"""Transcribe un video con tiempos por palabra (gratis, local, faster-whisper).

Uso:
  python3 transcribir.py video.mp4 --salida carpeta/ [--modelo small] [--palabras-por-linea 4]
Crea en la carpeta:
  transcripcion.json   segmentos y palabras con inicio/fin en segundos
  tiempos.md           lista legible [mm:ss.s] frase, para planear imágenes y zooms
  subtitulos.srt       subtítulos normales (para subir a YouTube)
  subtitulos.ass       subtítulos grandes estilo redes (para quemar en el video)
Requiere: pip install faster-whisper (el modelo se baja una vez, gratis).
"""
import argparse
import json
import os
import subprocess

import numpy as np

from faster_whisper import WhisperModel


def t_srt(s):
    h, r = divmod(s, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int(round((s % 1) * 1000)):03}"


def t_ass(s):
    h, r = divmod(s, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02}:{s:05.2f}"


def t_corto(s):
    m, s = divmod(s, 60)
    return f"{int(m):02}:{s:04.1f}"


ASS_CABECERA = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter,78,&H00FFFFFF,&H0000C3FF,&H00451F0B,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,2,80,80,90,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--salida", default=".")
    p.add_argument("--modelo", default="small", help="tiny/base/small/medium (más grande = más exacto y lento)")
    p.add_argument("--palabras-por-linea", type=int, default=4)
    p.add_argument("--vocabulario", default="", help='palabras del guion que debe reconocer: "Bitcoin, NSA, Coinbase"')
    a = p.parse_args()
    os.makedirs(a.salida, exist_ok=True)

    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    # Audio decodificado con ffmpeg (más compatible que el lector interno)
    crudo = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.video, "-ac", "1", "-ar", "16000",
                            "-f", "f32le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(crudo, dtype=np.float32)
    segmentos, info = modelo.transcribe(audio, language="es", word_timestamps=True, vad_filter=True,
                                        hotwords=a.vocabulario or None,
                                        initial_prompt=a.vocabulario or None)
    datos = []
    for s in segmentos:
        datos.append({
            "inicio": round(s.start, 2), "fin": round(s.end, 2), "texto": s.text.strip(),
            "palabras": [{"p": w.word.strip(), "i": round(w.start, 2), "f": round(w.end, 2)} for w in s.words],
        })

    with open(os.path.join(a.salida, "transcripcion.json"), "w") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    with open(os.path.join(a.salida, "tiempos.md"), "w") as f:
        f.write("# Transcripción con tiempos\n\n")
        for s in datos:
            f.write(f"- [{t_corto(s['inicio'])} → {t_corto(s['fin'])}] {s['texto']}\n")
    with open(os.path.join(a.salida, "subtitulos.srt"), "w") as f:
        for n, s in enumerate(datos, 1):
            f.write(f"{n}\n{t_srt(s['inicio'])} --> {t_srt(s['fin'])}\n{s['texto']}\n\n")
    with open(os.path.join(a.salida, "subtitulos.ass"), "w") as f:
        f.write(ASS_CABECERA)
        for s in datos:
            pal = s["palabras"]
            for k in range(0, len(pal), a.palabras_por_linea):
                grupo = pal[k:k + a.palabras_por_linea]
                if not grupo:
                    continue
                texto = " ".join(w["p"] for w in grupo).upper()
                f.write(f"Dialogue: 0,{t_ass(grupo[0]['i'])},{t_ass(grupo[-1]['f'])},Sub,,0,0,0,,{texto}\n")

    dur = datos[-1]["fin"] if datos else 0
    print(f"Listo: {len(datos)} frases, {t_corto(dur)} de habla. Archivos en {a.salida}")
    print("Revisa nombres propios y cifras en tiempos.md y subtitulos.ass antes de montar.")


if __name__ == "__main__":
    main()
