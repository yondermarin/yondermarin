#!/usr/bin/env python3
"""Descarga una serie pública de FRED (sin clave) y resume el último dato y el cambio en 12 meses.

Uso:
  python3 datos_fred.py CPIAUCSL --desde 2020-01-01 --csv salida.csv
"""
import argparse
import csv
import io
import sys
import urllib.request
from datetime import date

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={id}"


def bajar(serie):
    with urllib.request.urlopen(URL.format(id=serie), timeout=30) as r:
        texto = r.read().decode("utf-8")
    filas = []
    for fila in csv.reader(io.StringIO(texto)):
        if len(fila) < 2 or fila[0].lower() in ("date", "observation_date"):
            continue
        try:
            filas.append((date.fromisoformat(fila[0]), float(fila[1])))
        except ValueError:
            continue  # valores vacíos o "."
    if not filas:
        sys.exit(f"No hay datos para {serie}. Revisa el ID en fred.stlouisfed.org")
    return filas


def valor_hace_un_año(filas, fecha):
    objetivo = date(fecha.year - 1, fecha.month, min(fecha.day, 28))
    candidatos = [f for f in filas if f[0] <= objetivo]
    return candidatos[-1] if candidatos else None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("serie")
    p.add_argument("--desde", help="AAAA-MM-DD")
    p.add_argument("--csv", help="guardar los datos filtrados")
    a = p.parse_args()

    filas = bajar(a.serie)
    ultimo = filas[-1]
    print(f"Serie: {a.serie}  (fuente: FRED, St. Louis Fed)")
    print(f"Último dato: {ultimo[1]:,.3f} ({ultimo[0].isoformat()})")
    previo = valor_hace_un_año(filas, ultimo[0])
    if previo:
        cambio = (ultimo[1] / previo[1] - 1) * 100 if previo[1] else float("nan")
        print(f"Hace un año: {previo[1]:,.3f} ({previo[0].isoformat()})")
        print(f"Cambio en 12 meses: {cambio:+.2f} %  (diferencia: {ultimo[1]-previo[1]:+,.3f})")
        if (previo[0].year, previo[0].month) != (ultimo[0].year - 1, ultimo[0].month):
            print("AVISO: no hay dato del mismo mes del año pasado (falta en la fuente); la comparación "
                  f"es contra {previo[0].isoformat()}. No digas 'en 12 meses' en el video: usa el "
                  "porcentaje oficial que publica la fuente (BLS, BEA…).")
    print(f"Link: https://fred.stlouisfed.org/series/{a.serie}")

    if a.csv:
        desde = date.fromisoformat(a.desde) if a.desde else date.min
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["fecha", "valor"])
            for d, v in filas:
                if d >= desde:
                    w.writerow([d.isoformat(), v])
        print(f"CSV guardado: {a.csv}")


if __name__ == "__main__":
    main()
