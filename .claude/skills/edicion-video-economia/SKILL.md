---
name: edicion-video-economia
description: >-
  Edita los videos del canal de economía de Yon a partir de su grabación a cámara leyendo el guion: transcribe con tiempos exactos por palabra (Whisper, gratis), arma un plan de imágenes por frase (gráficas con datos reales, tarjetas de titulares con medio y fecha, tarjetas de dato y de pregunta abierta, logos e imágenes libres), agrega zooms en los momentos clave y subtítulos grandes, y monta el video con ffmpeg. Usa herramientas gratis primero y nunca gasta créditos de pago (Higgsfield, vidIQ, etc.) sin preguntar. Úsala cuando Yon diga "edita el video", "ya grabé", "transcribe", "ponle imágenes", "zooms", "subtítulos", "monta el video", o suba una grabación del canal de economía, aunque no diga "editar". No aplicar a tatuajes ni YonderInk.
---

# Edición del video de economía

## Por qué así
En un video a cámara la gente se va cuando la imagen no cambia. Poner en pantalla la gráfica, el titular
o el número justo cuando Yon lo dice mantiene la atención y además muestra la fuente (confianza).
Los zooms marcan lo importante y los subtítulos sirven para quien ve sin sonido.

## Regla de dinero
Primero lo gratis: Whisper local, ffmpeg, matplotlib, datos de FRED, imágenes propias y libres.
**Antes de usar algo que gaste créditos o dinero** (Higgsfield, vidIQ, Canva Pro, bancos de imágenes de
pago), dile a Yon qué es, para qué y cuánto cuesta, y espera su "sí".

## Entradas
- La grabación de Yon (archivo de video). Si está en su PC, pedir el archivo o conectar la PC.
- El guion con marcas `>> PANTALLA` y la tabla de verificación (de `guion-economia-verificada`).

## Paso 1: transcribir con tiempos (gratis)
```bash
pip install faster-whisper   # una vez
python3 scripts/transcribir.py grabacion.mp4 --salida carpeta_video/ \
  --vocabulario "Bitcoin, NSA, Coinbase, Standard Chartered"   # nombres del guion
```
Crea `tiempos.md` (frase con inicio y fin), `transcripcion.json` (tiempo de cada palabra),
`subtitulos.srt` (para subir a YouTube) y `subtitulos.ass` (grandes, para quemar en el video).
Compara con el guion y corrige nombres y cifras mal escuchadas en los dos archivos de subtítulos.

## Paso 2: imágenes para cada frase
Para cada `>> PANTALLA` del guion (y cada frase con dato), busca su tiempo en `tiempos.md` y prepara
la imagen. En este orden de preferencia:
1. **Gráficas con datos reales**: `../graficas-economia/scripts/grafica.py` con CSV de FRED.
2. **Tarjetas propias** (sin derechos de terceros) con `scripts/tarjeta.py`:
   - `titular`: medio + fecha + titular entre comillas (cita corta con atribución). Preferir esto a
     capturas de pantalla de la página del medio.
   - `dato`: un número grande con fuente.
   - `pregunta`: para cada PREGUNTA ABIERTA del guion.
   - `--modo esquina` = tarjeta pequeña con fondo transparente para dejar a Yon visible.
3. **Imágenes libres**: Wikimedia Commons (logos e imágenes con licencia libre; revisar la licencia de
   cada archivo y anotar autor), Pexels y Pixabay (gratis para uso comercial). Desde este servidor
   Wikimedia suele bloquear búsquedas; desde la PC de Yon funciona.
   Logos de empresas: solo para identificar de qué empresa se habla (uso informativo), nunca alterados.
4. **Generar con IA** (Higgsfield): solo si nada de lo anterior sirve y con permiso de Yon (gasta créditos).
   Nunca imágenes realistas falsas de personas reales o de eventos.
Guarda todo en la carpeta del video con nombres `img_NN_tema.png` y una lista de licencias/fuentes.

## Paso 3: plan de edición
Crea `plan.json` en la carpeta del video:
```json
{"subtitulos": "subtitulos.ass",
 "zooms": [{"inicio": 0.0, "fin": 4.0, "factor": 1.15}],
 "imagenes": [{"inicio": 4.2, "fin": 9.0, "archivo": "img_01_grafica.png", "modo": "completa"},
              {"inicio": 9.5, "fin": 13.0, "archivo": "img_02_titular.png", "modo": "esquina"}]}
```
- **Zooms (1.10–1.25):** en el gancho, en cada cifra grande, en cada pregunta abierta y en el cierre.
  No más de uno cada 8–10 s; nunca mientras hay una imagen en modo `completa`.
- **Imágenes:** que entren cuando Yon empieza a decir el dato y salgan al terminar la frase
  (usar los tiempos de palabra de `transcripcion.json`). Mínimo 2–3 s en pantalla.
- `completa` para gráficas y preguntas abiertas; `mitad` para datos mientras Yon sigue visible;
  `esquina` para titulares.
- Muestra a Yon el plan en tabla (tiempo | frase | imagen | zoom) antes de renderizar.

## Paso 4: montar (gratis)
```bash
python3 scripts/montar.py --video grabacion.mp4 --plan carpeta_video/plan.json \
  --salida carpeta_video/vista_previa.mp4 --vista-previa     # rápido, 540p
python3 scripts/montar.py --video grabacion.mp4 --plan carpeta_video/plan.json \
  --salida carpeta_video/final.mp4                          # 1080p
```
Revisa la vista previa sacando cuadros con ffmpeg en los momentos del plan (`ffmpeg -ss T -i video
-frames:v 1 cuadro.png`) y míralos antes del render final: texto que no se corte, imágenes en su
momento, subtítulos que no tapen datos.
Los cortes de errores y silencios largos se hacen antes (CapCut gratis, "Eliminar pausas") o pidiendo
a Claude un corte con ffmpeg según los tiempos de la transcripción.

## Paso 5: entregar
- `final.mp4`, `subtitulos.srt` para YouTube, lista de fuentes de imágenes y licencias.
- Para cortos verticales: `multiplataforma-videos` (las tarjetas tienen `--formato 9:16`).
- Subir y publicar solo con aprobación de Yon (`grabacion-edicion-economia` tiene la lista de subida).
