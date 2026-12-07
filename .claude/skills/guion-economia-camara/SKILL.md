---
name: guion-economia-camara
description: >-
  Escribe el guion de un video del canal de economía de Yon para leerlo a cámara en español sencillo: gancho de 10 segundos, bloques con "misiones" (pregunta → respuesta con dato y ejemplo de bolsillo), marcas de dónde va cada gráfica o titular, avisos legales, cierre con pregunta, y la versión para teleprompter. Calcula la duración (8–14 min) por número de palabras. Úsala cuando Yon diga "escribe el guion", "texto para grabar", "teleprompter", "qué digo en el video", "hazlo más corto", "suena muy técnico", o después de la investigación de un tema del canal de economía, aunque no diga "guion". No aplicar a tatuajes ni YonderInk.
---

# Guion para leer a cámara (canal de economía)

## Entradas
- La hoja `investigacion.md` del video (de `investigacion-economia-eeuu`). Sin ella, no escribas
  cifras: pide investigar primero.
- Título y miniatura elegidos (el guion cumple lo que promete el título en los primeros 30 s).
- Identidad del canal: `../canal-economia-hispanos/references/identidad-canal.md`.

## Por qué esta estructura
La gente decide en los primeros segundos si se queda, y el video se juzga por cuánto lo terminan.
Por eso: promesa clara al inicio, varias preguntas resueltas en el camino (no todo al final) y algo
que esperar en cada bloque. Yon lee mejor frases cortas, en su forma de hablar.

## Estructura (10–12 min ≈ 1,400–1,700 palabras a ~140 palabras por minuto)
1. **Gancho (0–10 s):** el problema en el bolsillo + la promesa. Ej.: "Si sientes que tu cheque ya
   no alcanza, no es tu imaginación. En este video te enseño cuánto subió de verdad y qué puedes hacer."
2. **Contexto rápido (10–40 s):** qué pasó, en 3 frases, con fecha y fuente. Adelanta lo mejor:
   "y al final te digo el error que más dinero nos cuesta a los latinos".
3. **Bloques (3–5), cada uno = una misión:** pregunta → dato (con fuente en pantalla) → ejemplo de
   bolsillo → qué significa para ti. Cierra cada bloque con un puente a la siguiente pregunta.
4. **Ambos lados (si hay política):** "Los que están a favor dicen… Los que están en contra dicen…".
5. **Qué puedes hacer (práctico):** 3 acciones concretas y legales (sin recomendar productos
   financieros específicos como asesoría).
6. **Cierre (20–30 s):** resumen en una frase, pregunta para comentarios ("¿a ti cuánto te subió la
   renta este año?") y el siguiente video recomendado.
El aviso de "no es asesoría" se dice una vez, corto, cuando el tema toca decisiones de dinero o leyes.

## Reglas de escritura
- Español neutro latino, tuteo, frases de máximo ~15 palabras.
- Un número por frase y siempre redondeado al decirlo ("casi 3 %"); el exacto va en la gráfica.
- Explica cada término la primera vez (Fed, IPC, PIB, tasa de interés).
- Nada de groserías, apodos a políticos ni "te están robando".
- No inventes nada que no esté en la hoja de investigación.

## Formato de entrega
Dos archivos en la carpeta del video:
1. `guion.md` con marcas:
```
[00:00] GANCHO
Texto que dice Yon…
>> PANTALLA: titular "Inflación 3 %" — fuente BLS, oct 2026
>> GRÁFICA: grafica_01_inflacion.png
```
2. `teleprompter.txt`: solo el texto que se lee, en párrafos cortos, sin marcas, letras grandes si
   se pega en una app de teleprompter.
Al final del guion: número de palabras, duración estimada y lista de gráficas pedidas
(para `graficas-economia`).

Siguiente paso: `graficas-economia` y `miniaturas-economia`.
