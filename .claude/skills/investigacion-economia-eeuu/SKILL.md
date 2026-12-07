---
name: investigacion-economia-eeuu
description: >-
  Investiga un tema de economía o política económica de EE. UU. para un video del canal de Yon: busca datos oficiales (BLS, Fed, FRED, BEA, Census, IRS, SSA, CBO), baja series de datos reales con un script, verifica cada cifra con dos fuentes, separa hechos de opiniones, junta los argumentos de ambos lados cuando hay política, y entrega una hoja de datos con fuentes lista para el guion y las gráficas. Úsala cuando Yon diga "investiga el tema", "busca los datos de", "cuánto subió", "qué dice la Fed", "verifica este dato", "es verdad que", o antes de escribir cualquier guion del canal de economía, aunque no diga "investigar". No aplicar a tatuajes ni YonderInk.
---

# Investigación de economía de EE. UU.

## Por qué así
El canal vive de la confianza: un dato mal dado en un tema de dinero o política trae comentarios de
"mentira", quejas y, en temas cívicos, problemas con las reglas de desinformación de YouTube.
Además, mostrar la fuente en pantalla es lo que diferencia a Yon de los canales que solo opinan.

## Paso 1: definir la pregunta del bolsillo
Escribe en una línea: "¿Qué cambia para un latino en EE. UU. con [tema]?". Lista 4–6 preguntas
concretas que el video debe responder (ej. "¿cuánto más pago en el súper?", "¿cuándo empieza?").

## Paso 2: buscar datos oficiales
- Series de datos (inflación, empleo, tasas, salarios, vivienda, gasolina): usa el script
  `scripts/datos_fred.py` (FRED es público, no necesita clave):
  ```bash
  python3 scripts/datos_fred.py CPIAUCSL --desde 2020-01-01 --csv /ruta/salida.csv
  ```
  Te da el último valor, el cambio en 12 meses y guarda el CSV para `graficas-economia`.
  Series útiles: `CPIAUCSL` (inflación general), `CPILFESL` (sin comida ni energía),
  `CUSR0000SAF11` (comida en casa), `UNRATE` (desempleo), `PAYEMS` (empleos), `FEDFUNDS` (tasa Fed),
  `MORTGAGE30US` (hipoteca 30 años), `GASREGW` (gasolina), `CES0500000003` (salario por hora),
  `CSUSHPINSA` (precio de casas), `TERMCBCCALLNS` (interés tarjetas), `LNU04000009` (desempleo hispano),
  `DSPIC96` (ingreso disponible real). Si una serie no existe, busca el ID en fred.stlouisfed.org.
- Reglas y montos (impuestos, Seguro Social, límites): página oficial (IRS, SSA) con `WebSearch`
  limitado a esos dominios.
- Noticias y decisiones políticas: AP, Reuters y la fuente original (texto de la ley, comunicado
  oficial, CBO para costos).

## Paso 3: verificar
- Cada cifra que irá al video: 2 fuentes, o 1 oficial. Si no cuadran, anota por qué (fechas, ajuste
  estacional, nominal vs real).
- Fecha de cada dato. Lo que vaya a quedar viejo pronto, márcalo para decirlo con fecha
  ("en octubre de 2026…").
- Proyecciones y promesas de políticos: se dicen como "según X", nunca como hecho.

## Paso 4: si hay política, ambos lados
| Postura | Quién la defiende | Argumento principal | Dato que usa |
Mínimo una fila de cada lado. Si un lado no tiene datos serios, dilo con calma, sin burla.

## Paso 5: traducir al bolsillo
Para cada dato principal, un ejemplo concreto: "si gastas $600 al mes en el súper, 3 % son $18 más".
Usa cifras redondas y aclara que es un ejemplo.

## Entregable: hoja de datos
Guárdala como `investigacion.md` en la carpeta del video (ej. `videos/AAAA-MM-DD_tema/`):
```
# [Tema] — investigado el [fecha]
## Pregunta del bolsillo
## Datos clave (tabla: dato | valor | fecha | fuente con link | verificado sí/no)
## Ejemplos de bolsillo
## Ambos lados (si aplica)
## Lo que NO sabemos todavía
## Gráficas sugeridas (serie, rango de fechas, qué resaltar)
## Fuentes (lista para la descripción del video)
```
Siguiente paso: `guion-economia-camara`.
