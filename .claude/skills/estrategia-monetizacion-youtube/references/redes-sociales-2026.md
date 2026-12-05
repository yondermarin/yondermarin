# Otras redes para los mismos videos (verificado el 5 de diciembre de 2026)

Las reglas de estas plataformas cambian seguido y muchas cifras vienen de guías de terceros.
Lo marcado "(confirmar en la app)" hay que revisarlo en el panel de cada red antes de planear con eso.

## Resumen
| Red | Programa de pago | Requisitos | Duración que paga | Nota clave |
|---|---|---|---|---|
| YouTube largo | YPP anuncios | 1,000 subs + 8,000 h (desde feb 2027) | ≥ 8 min para mid-rolls | La fuente principal de anuncios |
| YouTube Shorts | Reparto de Shorts | 10 M vistas/90 días (desde feb 2027) | hasta 3 min | Descubrimiento; paga muy poco |
| TikTok | Creator Rewards | 18+, 10,000 seguidores reales, 100,000 vistas en 30 días, país elegible (EE. UU. sí) (confirmar en la app) | **≥ 1 minuto**, original | ~$0.40–1.00 por 1,000 vistas calificadas (estimado de terceros) |
| Facebook | Monetización de contenido | Por invitación; Meta no publica requisitos | Reels, historias, fotos, texto | Pagan por rendimiento |
| Facebook | Creator Fast Track (mar 2026) | Vivir en EE. UU., Canadá, RU o Australia, 18+, Reels públicos subidos en 10 días distintos al mes; Meta decide quién entra | Reels | Pago garantizado 3 meses (hasta ~$3,000/mes según prensa); pensado para creadores que ya tienen audiencia en TikTok/YouTube (confirmar) |
| Instagram | Regalos / Suscripciones / Bonos | Regalos ~500+ seguidores; Suscripciones 10,000+; bonos solo por invitación (confirmar en el Panel profesional) | Reels | El dinero real suele venir de marcas y afiliados |

## Originalidad: la regla que decide si repostear funciona
- **Instagram (abril 2026):** premia lo original; ~75 % de las recomendaciones en EE. UU. son de
  publicaciones originales. Repostear con solo un borde, marca de agua, subtítulos o crédito **no**
  cuenta como original. Las cuentas que publican sobre todo contenido ajeno pueden perder las
  recomendaciones a no seguidores. Un video con marca de agua de TikTok se muestra menos.
  Revisar "Estado de la cuenta" en la app para ver limitaciones.
- **TikTok:** Creator Rewards exige contenido original; no cuentan videos con marcas de agua,
  dúos/stitch, modo foto ni contenido pagado.
- **YouTube:** contenido no auténtico (ver reglas-youtube-2027.md).
- Regla práctica: el mismo video **propio** sí se puede subir a varias redes, siempre como archivo
  limpio (exportado sin marca de agua de otra app), con texto y portada adaptados a cada red.

## Etiquetas de IA
- **YouTube:** "Uso de IA" al subir, obligatorio si es realista.
- **TikTok:** activar la opción de contenido generado por IA cuando muestra personas o escenas
  realistas creadas o editadas con IA; TikTok la pone sola si detecta la marca oculta de herramientas de IA.
- **Meta (Facebook/Instagram):** "Información de IA" en la configuración avanzada de la publicación;
  Meta la aplica sola si detecta datos de origen de IA. Según una fuente, desde mayo 2026 Instagram
  ofrece una etiqueta opcional de "creador con IA" para todo el perfil (sin confirmar).
- Ninguna plataforma dice que baje el alcance por llevar la etiqueta. No declararlo sí trae sanciones.

## Herramientas para pasar de largo a corto
- **YouTube Studio:** en un video propio, "Remix → Editar como Short" (elige un tramo; agrega texto
  y filtros). Bien para uno o dos clips; el Short queda enlazado al video largo.
- **Editores con IA que buscan los mejores momentos** (OpusClip, CapCut, Descript, Pictory, vidIQ
  `vidiq_generate_clips`): reencuadran a vertical y ponen subtítulos. Revisar que la exportación del
  plan gratuito no deje marca de agua.
- **Claude Code** (videos de animación por código): pedir la versión vertical 9:16 del mismo proyecto
  en lugar de recortar el horizontal.

## Programar publicaciones en varias redes
- **Metricool** (Yon ya lo tiene conectado a Claude): programa en YouTube, TikTok, Instagram y
  Facebook desde un solo lugar; soporta Shorts. Plan gratis con límite de publicaciones al mes;
  según su propia guía YouTube puede ser solo en Premium (confirmar en su página de precios).
  Herramientas del conector: `createScheduledPost`, `getBestTimeToPostByNetwork`,
  `getScheduledPosts`, `getAnalyticsDataByMetrics`.
- **vidIQ** (si tiene créditos): `vidiq_social_post_draft_create` / `vidiq_social_post_publish`,
  `vidiq_instagram_publish_reel`.
- **Higgsfield:** `tiktok_prepare_publish` para TikTok.
- Siempre: revisar el borrador antes de publicar; publicar es una acción externa que Yon debe aprobar.
