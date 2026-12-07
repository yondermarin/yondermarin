---
name: estrategia-monetizacion-youtube
description: >-
  Centro de mando para la meta de Yon de ganar dinero haciendo videos en YouTube (fuera de tatuajes). Diagnostica en qué etapa está el canal (sin nicho, sin lanzar, creciendo, por solicitar monetización, monetizado), calcula cuánto falta para los requisitos de 2027 y dice qué hacer esta semana, enviando a la skill correcta (nicho, lanzamiento, empaque, ingresos, producción, cuentas, multiplataforma). Guarda el conocimiento de 14 videos analizados y la investigación verificada de YouTube, TikTok, Instagram y Facebook. Úsala siempre que Yon hable de monetizar, del Programa de Socios, de "cuánto me falta", "qué hago ahora con el canal", "plan del canal", "análisis final de los videos", horas de reproducción, 8,000 horas, o de ganar dinero con videos, aunque no diga "estrategia". No aplicar a YonderInk ni a tatuajes.
---

# Estrategia de monetización de YouTube (centro de mando)

## Para qué existe
Yon quiere ganar dinero haciendo videos. Esta skill es el mapa: sabe en qué punto está el canal,
qué reglas pone YouTube y qué palanca mover ahora. No produce videos ella misma: decide y
reparte el trabajo a las skills especializadas.

Lo que sabemos sale de 14 videos analizados completos y de investigación verificada en fuentes
oficiales (5 dic 2026). Referencias:
- `references/conocimiento-videos.md`: qué dijo cada creador, qué es venta, coincidencias.
- `references/reglas-youtube-2027.md`: niveles del YPP, cambio de Shorts 2027, reparto 55/45,
  horas que no cuentan, contenido no auténtico, etiqueta de IA, revisión, pagos e impuestos (W-9).
- `references/redes-sociales-2026.md`: TikTok, Instagram, Facebook (programas de pago, originalidad,
  etiquetas de IA) y herramientas para recortar y programar.
Léelos cuando la pregunta toque esos temas; no inventes cifras que no estén ahí o en una fuente actual.

## Principios (por qué funcionan)
1. **El nicho decide casi todo.** Un buen nicho con público adulto paga más por cada vista y llega
   antes a las horas. Equivocarse de nicho con 8,000 horas cuesta el doble que antes.
2. **Las horas salen de videos largos que la gente termina,** no de publicar más. Los Shorts traen
   suscriptores pero no suman horas. Y desde el 1 feb 2027 los Shorts solo pagan anuncios si el canal
   tiene 10 M de vistas de Shorts en 90 días (también los ya monetizados): el largo (8+ min, 55 % para
   el creador, mid-rolls) es el producto; los cortos son anzuelo y se reparten en todas las redes.
3. **Un video que funciona puede dar todas las horas.** El crecimiento no es parejo: buscar ideas
   que ya rindieron por encima de lo normal (outliers) y cuidar título y miniatura.
4. **Auténtico, aunque se use IA.** Desde julio de 2025 YouTube rechaza el "contenido no auténtico"
   (hecho en masa, con plantilla, repetitivo). La IA acelera; la perspectiva propia protege el canal.
5. **La publicidad es el piso, no el techo.** En español paga ~$2–3.5 por 1,000 vistas en temas
   generales. Marcas, afiliados, productos y servicios suelen pagar más y no esperan a la monetización.

## Paso 1: diagnosticar la etapa
Pregunta solo lo que no sepas (revisa antes la memoria y la conversación):
- ¿Ya hay nicho elegido? ¿Con o sin rostro? ¿Idioma?
- ¿El canal existe? Suscriptores, horas públicas en los últimos 12 meses, duración media de vista,
  videos publicados, si alguno es Short.
- ¿Cuánto tiempo a la semana puede dedicar Yon?

Si hay acceso a vidIQ o YouTube Studio conectado y con créditos, saca los números de ahí en vez de
preguntar. Si no, pide a Yon una captura o los números de la pestaña Ingresos de YouTube Studio.

| Etapa | Señal | Siguiente skill |
|---|---|---|
| 0. Sin nicho | No hay tema decidido | `nicho-rentable-youtube` |
| 1. Sin lanzar | Nicho sí, 0 videos | `lanzamiento-canal-youtube` |
| 2. Creciendo | Videos publicados, < requisitos | `empaque-video-youtube` + `pipeline-video-youtube` |
| 3. Por solicitar | Cumple números | `lanzamiento-canal-youtube` (revisión previa a solicitar) |
| 4. Monetizado | En el Programa de Socios | `ingresos-creador-youtube` |

En cualquier etapa:
- Nicho elegido (7 dic 2026): **economía de EE. UU. para hispanos**, Yon a cámara. Todo lo del día a día
  del canal (tema de la semana, investigación, guion, gráficas, miniaturas, grabación) → `canal-economia-hispanos`.
- "¿Cuánto voy a ganar?" o "¿cómo gano antes de monetizar?" → `ingresos-creador-youtube`.
- Crear, conectar o asegurar cuentas, AdSense, W-9 → `organizacion-cuentas-creador`.
- Pasar un video largo a Shorts/Reels/TikTok y programarlo en todas las redes → `multiplataforma-videos`.

## Paso 2: hacer la cuenta
Usa la calculadora para que los números no se adivinen:

```bash
python3 scripts/calculadora_monetizacion.py \
  --horas-actuales 120 --subs-actuales 85 \
  --minutos-media 6 --vistas-por-video 400 --videos-semana 2 \
  --rpm 2.5
```

Te da: requisito vigente (4,000 antes del 1 feb 2027, 8,000 desde entonces), horas y vistas que
faltan, cuántos videos al ritmo actual, si llega a tiempo antes del cambio y lo que pagaría la
publicidad. Explica el resultado en palabras simples, no pegues la salida cruda.

Regla práctica que sale de los videos: si faltan menos de ~500 horas y la fecha del cambio está
cerca, vale empujar (más videos del tema que mejor funciona, pantallas finales, listas). Si falta
casi todo, no correr contra una fecha: planear para 8,000 y cuidar calidad.

## Paso 3: responder con un plan corto
Formato:

```
## Dónde estás
(etapa + 2-3 números clave)

## Lo que falta
(horas, suscriptores, vistas necesarias, en una tabla si ayuda)

## Esta semana
1. ... (máximo 3 acciones concretas)

## Siguiente skill
(cuál y por qué)
```

## Análisis final de los videos
Si Yon pide "el análisis final", lee `references/conocimiento-videos.md` completo y entrega:
coincidencias entre creadores (con cuántos lo dicen), hechos confirmados por YouTube, lo que es
promesa de venta, y una recomendación concreta para su caso. Si Yon mandó videos nuevos que no
están en ese archivo, analízalos primero (transcripción completa, no solo el título) y agrégalos.

## Errores que evitar
- No borrar ni ocultar videos viejos: pierden sus horas.
- No pagar anuncios para llegar a las horas: no cuentan.
- No pedir a familia y amigos que vean: ven poco y le enseñan a YouTube que el video no gusta.
- No copiar el video de otro canal con IA: es lo que la revisión rechaza.
- No prometer cifras: cumplir requisitos no garantiza aceptación ni ingresos.
