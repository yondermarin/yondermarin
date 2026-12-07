---
name: miniaturas-economia
description: >-
  Diseña y genera las miniaturas del canal de economía de Yon con GPT Image (el modelo de imágenes de ChatGPT) a través de Higgsfield, usando la foto real de Yon como referencia, poco texto grande, un dato o emoción clara y la paleta del canal; entrega 3 opciones y revisa que se lean en celular. Si Higgsfield no está disponible, da el prompt listo para pegar en ChatGPT. Úsala cuando Yon diga "haz la miniatura", "thumbnail", "portada del video", "imagen para el video", "otra versión de la miniatura", "la miniatura no llama", o al tener título y guion de un video de economía, aunque no diga "miniatura". No aplicar a tatuajes ni YonderInk.
---

# Miniaturas del canal de economía

## Por qué
Título + miniatura deciden si alguien abre el video (7 de los 14 videos analizados lo dicen). En un
canal con rostro, la cara real de Yon con una emoción clara genera confianza y se reconoce.
Una miniatura nunca promete algo que el video no cumple.

## Entradas
- Título elegido y la idea principal del video (un dato o una pregunta).
- **Foto de Yon**: 2–3 fotos de frente y de lado, buena luz, sin lentes oscuros, varias expresiones
  (sorpresa, preocupación, sonrisa, señalando). Guárdalas en "07 Marca" y súbelas una vez a Higgsfield
  (`media_upload` → `media_confirm`) para reutilizarlas. Pídelas si no existen.

## Paso 1: 3 conceptos
| # | Idea visual | Texto (máx. 3–4 palabras) | Emoción de Yon | Elemento |
Reglas:
- Texto distinto al título (lo complementa, no lo repite). Ej.: título "¿Por qué todo sigue tan caro?",
  miniatura "TU SÚPER +27 %".
- Un solo foco: cara de Yon a un lado (40 % de la imagen), objeto o dato al otro (recibo, carrito,
  billete, flecha roja/verde, casa, gasolinera).
- Paleta del canal: fondo azul oscuro #0B2545 o foto desenfocada, texto blanco o amarillo #FFC300,
  rojo #E63946 para lo que sube o duele, verde #2BB673 para lo que mejora.
- Nada de logos de partidos, caras de políticos editadas ni escenas falsas realistas (noticias
  falsas = riesgo de políticas y de la etiqueta de IA).

## Paso 2: generar con GPT Image (Higgsfield)
1. `balance` para ver créditos y decirle a Yon el costo antes (`estimate_image_cost`).
2. `generate_image` con model `gpt_image_2_6`, aspect_ratio `16:9`, resolution `2k`,
   quality `medium` (o `high` para la final), la foto de Yon en `medias` como `image_references`.
3. Prompt modelo (en inglés funciona mejor; el texto de la imagen en español entre comillas):
```
YouTube thumbnail, 16:9. Left 40%: the man from the reference photo, same face, waist-up,
[expresión: surprised / worried / pointing at the right side], natural studio lighting.
Right side: [objeto: a grocery receipt with prices circled in red / a red arrow going up over a
shopping cart]. Background: dark navy blue (#0B2545) with subtle blur. Big bold text, sans-serif,
white with yellow (#FFC300) highlight: "[TEXTO]". High contrast, clean, no other text, no logos.
```
4. `jobs_wait` y mostrar las 3 opciones a Yon.
Si el texto sale mal escrito, pide una corrección con la imagen como referencia ("fix the text to
read exactly: …") o pon el texto después en CapCut/Canva.

## Si Yon prefiere ChatGPT directo
Entrega el mismo prompt en español para pegar en la app de ChatGPT, junto con la foto de Yon adjunta:
"Crea una miniatura de YouTube 16:9 usando a la persona de la foto adjunta…".

## Paso 3: revisar
- Mírala en pequeño (como en el celular): ¿se lee el texto? ¿se entiende en 1 segundo?
- ¿Cumple el video lo que promete?
- Si la imagen muestra escenas realistas generadas con IA, marcar "Uso de IA" en Studio.
- YouTube permite probar hasta 3 miniaturas (Probar y comparar): sube las 3 si la cuenta lo permite.

## Entregable
3 miniaturas (archivos o links de Higgsfield), la recomendada y por qué, y el prompt usado
(guárdalo en "06 Miniaturas" para repetir el estilo).
