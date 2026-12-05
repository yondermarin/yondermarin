#!/usr/bin/env python3
"""Calculadora de monetización de YouTube (ruta de videos largos).

Calcula cuánto falta para el Programa de Socios, cuántos videos hacen falta al
ritmo actual, si se llega antes del cambio del 1 de febrero de 2027 y cuánto
pagaría la publicidad con un RPM dado.

Ejemplo:
  python3 calculadora_monetizacion.py --horas-actuales 120 --subs-actuales 85 \
      --minutos-media 6 --vistas-por-video 400 --videos-semana 2 --rpm 2.5
"""
import argparse
import math
from datetime import date, timedelta

CAMBIO_2027 = date(2027, 2, 1)
SUBS_REQ = 1000


def horas_requeridas(dia: date) -> int:
    return 4000 if dia < CAMBIO_2027 else 8000


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--horas-actuales", type=float, default=0, help="Horas públicas válidas de los últimos 12 meses")
    p.add_argument("--subs-actuales", type=int, default=0)
    p.add_argument("--minutos-media", type=float, required=True, help="Duración media de vista en minutos")
    p.add_argument("--vistas-por-video", type=float, default=0, help="Vistas típicas por video en sus primeros 12 meses")
    p.add_argument("--videos-semana", type=float, default=0, help="Videos largos que se publican por semana")
    p.add_argument("--subs-por-1000-vistas", type=float, default=5, help="Suscriptores ganados por cada 1,000 vistas (5 por defecto)")
    p.add_argument("--rpm", type=float, default=2.5, help="Dólares por cada 1,000 vistas (2.5 por defecto en español)")
    p.add_argument("--hoy", type=str, default=None, help="Fecha de hoy AAAA-MM-DD (por defecto, hoy)")
    a = p.parse_args()

    hoy = date.fromisoformat(a.hoy) if a.hoy else date.today()
    req_hoy = horas_requeridas(hoy)

    print("=== Requisitos ===")
    print(f"Hoy ({hoy}): {SUBS_REQ:,} suscriptores + {req_hoy:,} horas en 12 meses")
    if hoy < CAMBIO_2027:
        dias = (CAMBIO_2027 - hoy).days
        print(f"Desde {CAMBIO_2027}: {SUBS_REQ:,} suscriptores + 8,000 horas (faltan {dias} días para el cambio)")

    horas_por_vista = a.minutos_media / 60
    print("\n=== Lo que falta ===")
    for req in sorted({req_hoy, 8000}):
        faltan_h = max(0.0, req - a.horas_actuales)
        vistas = math.ceil(faltan_h / horas_por_vista) if horas_por_vista else 0
        print(f"Meta {req:,} h: faltan {faltan_h:,.0f} h = {vistas:,} vistas con {a.minutos_media:g} min de media")
        if a.vistas_por_video:
            print(f"   al ritmo de {a.vistas_por_video:,.0f} vistas por video: {math.ceil(vistas / a.vistas_por_video):,} videos")
    faltan_subs = max(0, SUBS_REQ - a.subs_actuales)
    print(f"Suscriptores: faltan {faltan_subs:,}")

    if a.vistas_por_video and a.videos_semana:
        horas_semana = a.vistas_por_video * a.videos_semana * horas_por_vista
        subs_semana = a.vistas_por_video * a.videos_semana * a.subs_por_1000_vistas / 1000
        print("\n=== Al ritmo actual ===")
        print(f"~{horas_semana:,.0f} h y ~{subs_semana:,.0f} suscriptores por semana")
        # Simulación semana a semana: la meta sube a 8,000 si se cruza la fecha del cambio.
        # Simplificación: no descuenta horas que salen de la ventana de 12 meses.
        h, s, dia = a.horas_actuales, a.subs_actuales, hoy
        for semana in range(0, 521):
            if h >= horas_requeridas(dia) and s >= SUBS_REQ:
                print(f"Llegarías alrededor del {dia} (semana {semana}), con meta de {horas_requeridas(dia):,} h")
                if dia >= CAMBIO_2027 and hoy < CAMBIO_2027:
                    print("   -> No llegas antes del cambio: planea para 8,000 h.")
                break
            h += horas_semana
            s += subs_semana
            dia += timedelta(weeks=1)
        else:
            print("A este ritmo no llegas en 10 años: hay que subir vistas por video o retención, no solo cantidad.")
        for v in (10_000, 100_000):
            print(f"Un solo video de {v:,} vistas daría {v * horas_por_vista:,.0f} h")

    print("\n=== Publicidad (aproximado) ===")
    for vistas_mes in (10_000, 50_000, 100_000, 500_000):
        print(f"{vistas_mes:>9,} vistas/mes x RPM ${a.rpm:g} = ${vistas_mes / 1000 * a.rpm:,.0f}/mes")
    print("\nCumplir requisitos no garantiza aprobación ni ingresos. Cifras aproximadas.")


if __name__ == "__main__":
    main()
