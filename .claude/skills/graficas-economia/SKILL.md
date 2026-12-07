---
name: graficas-economia
description: >-
  Crea las gráficas y titulares en pantalla de los videos del canal de economía de Yon con la marca del canal (azul oscuro, verde, rojo, amarillo), en 16:9 para el video largo y 9:16 para los cortos, a partir de datos reales de FRED u otra fuente, siempre con la fuente escrita en la imagen. Úsala cuando Yon o el guion pidan "haz la gráfica", "pon el dato en pantalla", "gráfica de inflación/desempleo/tasas/gasolina", "comparación de gastos", "visual para el video", o al terminar el guion de un video de economía, aunque no diga "gráfica". No aplicar a tatuajes ni YonderInk.
---

# Gráficas del canal de economía

## Por qué
Ver el número con su fuente da credibilidad y retiene: la gente entiende más rápido una línea que
sube que tres frases. Mismos colores y letra en todas las gráficas = el canal se reconoce.

## Herramienta
`scripts/grafica.py` (necesita `pip install matplotlib`). Dos tipos:
- **Línea en el tiempo** desde un CSV `fecha,valor` (el que sale de
  `../investigacion-economia-eeuu/scripts/datos_fred.py --csv`).
  - `--yoy` convierte un índice (ej. CPIAUCSL) en "inflación anual %".
  - `--resaltar-ultimo` pone el último dato en amarillo grande.
- **Barras** para comparar (gastos del mes, antes vs ahora): `--barras "Renta:1450,Comida:620"`.

Ejemplo completo (inflación en 16:9 y 9:16):
```bash
python3 ../investigacion-economia-eeuu/scripts/datos_fred.py CPIAUCSL --desde 2019-01-01 --csv cpi.csv
python3 scripts/grafica.py --csv cpi.csv --yoy --resaltar-ultimo --unidad % \
  --titulo "Inflación anual en EE. UU." --fuente "BLS vía FRED" --formato 16:9 --salida grafica_01.png
python3 scripts/grafica.py --csv cpi.csv --yoy --resaltar-ultimo --unidad % \
  --titulo "Inflación anual" --fuente "BLS vía FRED" --formato 9:16 --salida grafica_01_vertical.png
```

## Reglas
- Si a la fuente le falta un mes (pasó con oct 2025 por el cierre del gobierno), `--yoy` salta ese mes
  y el punto amarillo dice el último mes que sí se pudo calcular. Compara siempre con el % oficial.
- Título = la conclusión en pocas palabras ("La renta subió 4 %"), no el nombre técnico de la serie.
- Fuente siempre, con mes y año del dato.
- Eje Y desde cero en barras. En líneas se puede acercar, pero sin exagerar un cambio pequeño
  (no hacer que 0.2 % parezca una catástrofe).
- Ejemplos inventados (presupuesto de una familia) llevan "Ejemplo" en la fuente.
- Revisa cada PNG (ábrelo con Read) antes de entregar: texto que no se corte, número legible en celular.

## Titulares en pantalla (sin gráfica)
Para un solo dato grande usa `--barras "Dato:valor"` o pide a `miniaturas-economia` un titular simple.
Formato de nombre: `grafica_NN_tema.png` y `grafica_NN_tema_vertical.png` en la carpeta del video.

## Entregable
Lista de PNG creados (16:9 y 9:16) con el momento del guion donde va cada uno.
