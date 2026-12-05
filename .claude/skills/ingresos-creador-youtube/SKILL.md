---
name: ingresos-creador-youtube
description: >-
  Calcula y planea cuánto dinero puede dar el canal de videos de Yon y cómo ganarlo desde el principio sin esperar a la monetización de YouTube: estimación de anuncios con RPM, afiliados, patrocinios de marcas (cuánto cobrar y cómo proponerlo), productos digitales y servicios, con una escalera de ingresos por etapa y metas mensuales. Úsala cuando Yon pregunte "cuánto voy a ganar", "cuánto paga YouTube", "RPM", "cómo gano dinero antes de monetizar", "patrocinio", "afiliados", "qué vendo con el canal", "cuántas vistas necesito para ganar X", o quiera un plan de ingresos para su canal. No aplicar a tatuajes ni a YonderInk.
---

# Ingresos del creador

## Por qué
La publicidad en español paga poco: con RPM de $2–3.5, 10,000 vistas al mes son ~$20–35.
Duodedos cobró $600 de una marca por un video de menos de 10,000 vistas que en anuncios dio unos
pocos dólares. Y la monetización se puede perder (Eric perdió un canal de $3–5k/mes). Por eso
el plan de dinero no depende solo de YouTube: cada video también construye una audiencia a la que
se le puede ofrecer algo.

## Entradas
- Nicho y público.
- Números actuales (vistas/mes, suscriptores, horas) o "canal nuevo".
- Meta de ingreso mensual de Yon y plazo.

## Paso 1: lo que daría la publicidad
Usa `python3 scripts/calculadora_monetizacion.py --minutos-media <m> --rpm <rpm>` (más
`--vistas-por-video` y `--videos-semana` si hay datos). RPM por nicho (aproximado, español):
juvenil/gaming $1–2, entretenimiento general $2–3, historia/ciencia/autos $3–5, negocios y
finanzas $5–10. Con vidIQ: `vidiq_earnings_calculate` o `vidiq_video_earnings_estimate`.

Para la meta: vistas por mes necesarias = meta $ ÷ RPM × 1,000. Muéstralo para que Yon vea si
la meta es realista solo con anuncios (casi nunca al principio).

### Shorts y otras redes (no sobreestimar)
- Shorts de YouTube: centavos por 1,000 vistas y, desde feb 2027, solo con 10 M vistas en 90 días.
- TikTok Creator Rewards: 10,000 seguidores + 100,000 vistas en 30 días, videos de 1 min o más;
  ~$0.40–1.00 por 1,000 vistas calificadas (estimado de terceros).
- Facebook: Monetización de contenido por invitación; Creator Fast Track (EE. UU., 18+, Reels en 10
  días distintos al mes) con pago garantizado 3 meses, a discreción de Meta.
- Instagram: regalos (~500 seguidores), suscripciones (10,000), bonos por invitación.
Con el mismo video repartido (ver `multiplataforma-videos`) se suman pequeñas fuentes, pero la base
sigue siendo el video largo de YouTube y lo que se vende a la audiencia.

## Paso 2: escalera de ingresos por etapa
| Etapa | Desde | Fuentes |
|---|---|---|
| 1 | Video 1 | Afiliados de herramientas/productos que el video usa de verdad (Amazon, software). |
| 2 | ~1–5k suscriptores o vistas constantes | Producto digital barato (guía, plantilla, prompts), servicio relacionado con el nicho. |
| 3 | Audiencia de nicho clara (aunque sea chica) | Patrocinios de marcas: 1 mención integrada. |
| 3b | 500 suscriptores + 3,000 h (nivel de fans del YPP) | Membresías, Super Thanks, YouTube Shopping. |
| 4 | Programa de Socios completo | Anuncios en videos largos (y Shorts solo con 10 M vistas/90 días). |
| 5 | Audiencia fiel | Curso, comunidad de pago, consultoría. |

Una marca valora una audiencia que encaje con ella más que una audiencia grande (Duodedos).

## Paso 3: patrocinios
- Precio de referencia: entre $10 y $30 por cada 1,000 vistas promedio por video en nichos de
  negocios/tecnología; menos en entretenimiento. Ajustar con lo que el mercado del nicho pague.
- Kit para marcas (1 página): de qué va el canal, quién lo ve (edad, país, interés), vistas
  promedio de los últimos 10 videos, ejemplos, precio y formato (mención de 60–90 s).
- Mensaje de propuesta: 5 líneas, personalizado a la marca, con por qué su producto encaja con el público.
- Solo marcas que Yon usaría; avisar en el video que es contenido pagado (casilla de YouTube
  "incluye promoción pagada").

## Paso 4: afiliados y productos
- Elegir 3–5 productos o herramientas que salen naturalmente en los videos del nicho.
- Links en la descripción con aviso de afiliado. (Esto choca con el consejo de Trey de no poner
  links al principio: ponlos solo cuando el video realmente recomienda el producto.)
- Primer producto propio: algo que el público pide en comentarios; precio bajo ($5–30).

## Entregable
```
## Hoy
(estimación de anuncios con tus números)
## Meta: $X/mes
(vistas necesarias solo con anuncios vs. con mezcla de fuentes)
## Escalera para tu canal
| Etapa | Fuente concreta | Cuándo | Ingreso esperado |
## Esta semana
1-3 acciones
```
Las cifras son estimados: dilo. No prometas ingresos.
