---
name: grabacion-edicion-economia
description: >-
  Guía a Yon para grabarse a cámara con el celular y editar los videos del canal de economía: equipo barato, luz, sonido, teleprompter, cómo grabar por bloques, edición en CapCut (cortes, gráficas, titulares, subtítulos, música), exportación, y la subida a YouTube con título, descripción con fuentes y aviso legal, capítulos, etiqueta de IA, doblaje automático al inglés y pantalla final. Úsala cuando Yon diga "cómo grabo", "voy a grabar", "edita el video", "CapCut", "subtítulos", "descripción del video", "capítulos", "súbelo", "doblaje al inglés", "se escucha mal", o tenga el guion listo de un video de economía, aunque no diga "grabar". No aplicar a tatuajes ni YonderInk.
---

# Grabar, editar y subir (canal de economía)

## Equipo mínimo (lo que ya tienes + poco gasto)
| Qué | Opción barata | Por qué |
|---|---|---|
| Cámara | Tu celular, cámara trasera, 1080p o 4K a 30 fps | Mejor calidad que la frontal |
| Sonido | Micrófono de solapa inalámbrico (~$20–40) | La gente perdona imagen regular, no sonido malo |
| Luz | Frente a una ventana de día, o un aro/panel LED detrás del celular | Cara bien iluminada = confianza |
| Soporte | Trípode con soporte de celular | Imagen estable |
| Teleprompter | App de teleprompter en otro teléfono/tablet junto al lente, o la misma app con cámara | Leer sin mirar a un lado |
| Fondo | Ordenado, algo personal (planta, librero), luz cálida atrás | Se ve cercano, no estudio frío |

## Grabar
1. Pega `teleprompter.txt` (de `guion-economia-camara`) en la app; velocidad cómoda, letra grande.
2. Encuadre: de pecho hacia arriba, ojos en el tercio superior, lente a la altura de los ojos.
3. Graba **por bloques** (gancho, cada misión, cierre). Si te equivocas, pausa 2 segundos y repite
   la frase completa: así se corta fácil.
4. Graba el gancho 2–3 veces con energía distinta y elige el mejor.
5. Al final graba 10 segundos en silencio (sirve para limpiar ruido) y 3 frases sueltas para cortos.
6. Pasa los archivos a la carpeta "03 Proyectos de video" con el nombre `AAAA-MM-DD_tema`.

## Editar en CapCut (escritorio o celular)
1. Quita silencios y errores (CapCut: "Eliminar pausas" / "Quitar silencios").
2. Corte o zoom suave cada 5–10 s para mantener ritmo.
3. Inserta las gráficas de `graficas-economia` donde el guion dice `>> GRÁFICA`.
4. Titulares y fuentes donde dice `>> PANTALLA` (texto blanco o amarillo sobre azul #0B2545).
5. Subtítulos automáticos en español, revisa nombres y cifras.
6. Música suave sin derechos (biblioteca de audio de YouTube o la de CapCut con licencia comercial),
   volumen bajo debajo de la voz.
7. Exporta 1080p o 4K, 30 fps, sin marca de agua.
8. Si se tiene la versión vertical, exporta también los cortos que marque `multiplataforma-videos`.

## Subir a YouTube (Studio)
- **Título** (de `empaque-video-youtube`) y miniatura (de `miniaturas-economia`).
- **Descripción**:
```
[2 líneas que repitan la promesa con las palabras que la gente busca]

En este video:
00:00 [Gancho]
00:40 [Bloque 1]
...
[Aviso fijo de "no es asesoría" de identidad-canal.md]

Fuentes:
- [cada fuente de investigacion.md con link]
```
- Capítulos (los tiempos de arriba, el primero en 00:00).
- Lista de reproducción del tema; "No es para niños"; idioma del video: español.
- **Uso de IA**: marcar solo si hay escenas realistas hechas con IA (las gráficas y la voz real de
  Yon no lo necesitan).
- **Doblaje automático**: en Studio → Idiomas, revisa el doblaje al inglés antes de publicarlo
  (opción de revisar antes de publicar). Si la traducción de un término económico sale mal, desactiva
  ese idioma o corrige subtítulos.
- Pantalla final con 1 video recomendado + suscribirse; tarjeta al video relacionado.
- Subir como **oculto**, revisar todo, y publicar solo con el "sí" de Yon (o programar).

## Checklist antes de publicar
- [ ] Cifras del video = cifras de `investigacion.md`
- [ ] Fuentes en pantalla y en la descripción
- [ ] Aviso legal
- [ ] Sonido claro en celular con audífonos
- [ ] Miniatura y título cumplen lo que el video da
- [ ] Capítulos y pantalla final
Siguiente paso: `multiplataforma-videos` para los cortos.
