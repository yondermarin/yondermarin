---
name: multiplataforma-videos
description: >-
  Convierte cada video largo de YouTube de Yon en Shorts, Reels de Instagram, videos de TikTok y Reels de Facebook, y los programa en todas las redes desde un solo lugar (Metricool, vidIQ o Higgsfield), respetando las reglas de originalidad, duración mínima para cobrar y etiquetas de IA de cada red. Úsala cuando Yon diga "pásalo a Shorts", "sácale clips", "súbelo a TikTok/Instagram/Facebook también", "programa los videos", "calendario de publicaciones", "reutiliza este video", "cross-post", o quiera ganar en varias redes con el mismo trabajo, aunque no nombre las redes. No aplicar a YonderInk ni tatuajes (para Reels de YonderInk hay otras skills).
---

# Un video, todas las redes

## Por qué así
- El dinero de anuncios en YouTube sale de los videos largos (55 % para el creador, mid-rolls desde
  8 min). Desde feb 2027 los Shorts solo pagan si el canal tiene 10 M de vistas de Shorts en 90 días.
  Entonces: **el video largo es el producto; los cortos son anzuelos** que traen suscriptores y
  espectadores al largo, y de paso pueden cobrar en otras redes.
- Cada red premia lo original. Subir **tu propio** video a varias redes está bien; subir un archivo con
  marca de agua de otra app, o el video de otro con un borde, no.
- TikTok solo paga videos de **1 minuto o más**; un corte de 30 s sirve para crecer, no para cobrar ahí.

Detalle y fuentes: `../estrategia-monetizacion-youtube/references/redes-sociales-2026.md` si está
instalada esa skill.

## Entradas
- El video largo (archivo, link de YouTube o proyecto de Claude Code) o su guion.
- Redes donde Yon tiene cuenta (pregunta si no se sabe; ver `organizacion-cuentas-creador`).
- Si hay que programar: herramienta disponible (Metricool conectado, vidIQ con créditos, Higgsfield).

## Paso 1: elegir los momentos (3 a 5 por video largo)
Busca tramos que se entiendan solos, sin contexto previo:
- Una pregunta o problema fuerte en los primeros 2 segundos.
- Una recompensa clara (dato, giro, resultado) antes de terminar.
- Para TikTok con pago: un tramo de 60–90 s que sostenga la atención.
Herramientas: transcripción con tiempos (si el video es propio y está en YouTube, `vidiq_video_transcript`;
si es un proyecto de Claude Code, el guion con tiempos), o `vidiq_generate_clips` / editor con IA.
Entrega una tabla: | # | Inicio–fin | Gancho (primera frase) | Por qué funciona solo | Duración |

## Paso 2: adaptar, no solo recortar
Para cada clip:
- Formato 9:16, sujeto centrado, subtítulos grandes (el 80 % se ve sin sonido).
- Primer segundo con movimiento o texto que plantee la pregunta.
- Si el video se hizo con código (Claude Code), pide renderizar la versión vertical del mismo proyecto
  en vez de recortar el horizontal: queda nítido.
- Cierre que mande al video largo: en YouTube, vincular el Short al video relacionado (Studio permite
  "video relacionado"); en otras redes, una línea "el video completo está en YouTube" sin pegar links
  externos en exceso.
- Exportar **sin marca de agua** (revisar el plan gratis de la herramienta).

## Paso 3: texto por red
| Red | Título/texto | Hashtags | Portada |
|---|---|---|---|
| YouTube Shorts | Título corto con la promesa | 1–3 | Primer cuadro claro |
| TikTok | Primera línea = gancho | 3–5 del nicho | Elegir cuadro con texto |
| Instagram Reels | Texto que invite a guardar/compartir | 3–5 | Portada limpia, sin texto cortado |
| Facebook Reels | Igual que Instagram, tono más amplio | 1–3 | Igual |

Marca de IA: si el clip muestra personas, lugares o hechos realistas hechos con IA, activa la etiqueta
en cada red (YouTube "Uso de IA", TikTok "contenido generado por IA", Meta "Información de IA").
Animación claramente caricaturesca no lo exige en YouTube, pero declararlo no baja el alcance.

## Paso 4: calendario
Ritmo base sugerido por cada video largo semanal:
- Día 0: video largo en YouTube.
- Días 1–4: un corto diario, rotando el orden de redes. Separar unas horas entre redes no es necesario,
  pero no publiques el mismo clip dos veces en la misma red.
- Usa `getBestTimeToPostByNetwork` de Metricool (si está conectado) para elegir horas.

## Paso 5: programar
Con Metricool conectado:
1. `getBrandSettings` para ver qué redes tiene conectadas la marca.
2. `getBestTimeToPostByNetwork` por red.
3. Prepara cada publicación (texto, red, hora, archivo) y **muéstrale a Yon la lista completa antes**.
4. Solo con su "sí": `createScheduledPost` (o `createScheduledPostForReview` para dejarla pendiente
   de aprobación).
5. `getScheduledPosts` para confirmar.
Si no hay herramienta de programación, entrega la tabla del calendario lista para copiar.
Publicar es una acción hacia afuera: nunca programes sin aprobación explícita.

## Paso 6: medir y decidir (semanal)
| Clip | Red | Vistas | % visto | Seguidores ganados | Clics al largo |
Los clips que más traen gente indican qué tema hacer en el próximo video largo.
Con Metricool: `getAnalyticsDataByMetrics`. Con vidIQ: analíticas de cada red.

## Entregable
```
## Clips elegidos (tabla del paso 1)
## Texto por red (tabla)
## Calendario (fechas y horas reales)
## Pendiente de aprobación de Yon
```
