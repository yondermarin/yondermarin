---
name: lanzamiento-canal-youtube
description: >-
  Prepara, lanza y lleva a la monetización un canal de YouTube nuevo: configuración (verificación, país, AdSense, palabras clave, "Acerca de"), plan de lanzamiento con varios videos el día 1, calendario de los primeros 30 días, cómo atraer los primeros espectadores correctos, y una revisión del canal como la haría el revisor de YouTube antes de pedir la monetización. Úsala cuando Yon diga "lanza el canal", "configura el canal", "plan de 30 días", "calendario de publicación", "ya cumplo los requisitos", "voy a solicitar la monetización", "me rechazaron la monetización", o cuando un nicho ya esté elegido y falte arrancar. No aplicar a tatuajes ni a YonderInk.
---

# Lanzamiento y camino a la monetización

## Por qué este orden
Los primeros espectadores le enseñan a YouTube a quién recomendar el canal (Trey, Danny Why).
Si el canal arranca con un solo video, YouTube tiene poco que probar; si arranca con varios del
mismo tema, quien termina uno ve otro y el canal se clasifica más rápido (Duodedos lanzó 6, Trey 2).
Y al final una persona revisa el canal completo: conviene construirlo desde el día 1 como si ese
revisor ya lo estuviera mirando.

## Entradas
- Nicho y formato (si no hay, usa `nicho-rentable-youtube` primero).
- Ideas de video ya validadas (si no hay, usa `empaque-video-youtube` para sacarlas).
- Horas por semana de Yon y si produce con IA (`pipeline-video-youtube`) o a mano.

## Fase A: configuración (día 0, una sola vez)
Checklist para Yon, en orden:
1. Canal nuevo dedicado al nicho. No reutilizar un canal con suscriptores de otro tema: YouTube
   prueba cada video primero con ellos y si no les interesa, lo hunde.
2. Verificación en dos pasos en la cuenta de Google.
3. Verificar teléfono (funciones intermedias).
4. Configuración → Canal → país de residencia real.
5. Nombre, foto y banner que digan el tema en 1 segundo.
6. "Acerca de": qué encuentra el espectador, cada cuánto se publica, qué lo hace distinto
   (2–4 frases). Es uno de los 6 puntos que mira el revisor.
7. Palabras clave del canal (~10) en Configuración → Canal. Pesan poco, pero ayudan a ubicar un canal nuevo.
8. Pestaña Ingresos → activar "notificarme cuando sea elegible".
9. Público: "No, no es contenido para niños" (si es verdad). Contenido para niños paga mucho menos.

## Fase B: lanzamiento (días 1–21)
Escoge el ritmo según las horas de Yon y dilo claro:

| Ritmo | Día 1 | Días 2–21 | Para quién |
|---|---|---|---|
| Intenso (Duodedos) | 6 videos | 1 diario | Producción con IA y edición rápida |
| Medio | 4 videos | 3 por semana | Recomendado si Yon trabaja en otra cosa |
| Ligero (Trey) | 2 videos | 2 por semana | Videos más elaborados |

Reglas que se repiten en los videos:
- Videos largos, idealmente 10–25 min, que se puedan terminar. Nada de relleno: retención manda.
- Shorts: no suman horas y desde feb 2027 solo pagan con 10 M vistas/90 días. Trey y Duodedos
  prefieren no mezclarlos al lanzar; si se usan, que sean recortes del mismo tema enlazados al video
  largo (ver `multiplataforma-videos`), nunca un tema distinto.
- Todos los videos del lanzamiento del mismo tema, para que el canal se entienda.
- Descripción fiel al contenido, ~5 hashtags relevantes, sin links a otras redes al principio.
- Cada video cierra con pantalla final hacia el video más relacionado y vive en una lista.
- Calidad sobre cantidad: si los videos no reciben clics o la gente se va pronto, publicar más
  repite el error. Revisa CTR y retención cada semana (abajo).

### Primeros espectadores
Lo que sirve: comunidades del tema (grupos, foros, Reddit, Discord) donde el video aporte de verdad,
redes propias de Yon solo si su audiencia ahí es del mismo tema, colaboraciones con canales chicos
del nicho. Lo que no sirve: pedir a familia y amigos (ven poco y confunden al algoritmo), anuncios
pagados para sumar horas (no cuentan), intercambios de "sub por sub".

### Revisión semanal (15 min)
Con YouTube Studio o vidIQ (`vidiq_channel_analytics`, `vidiq_channel_performance_trends`):
| Video | Impresiones | CTR | Vistas | Duración media | % visto | Suscriptores |

- CTR < 3 %: el problema es título/miniatura → `empaque-video-youtube`.
- Buen CTR pero % visto bajo (< 30 %): el problema es el gancho o el guion.
- Un video destaca: hacer 2–3 más de ese mismo tema esa semana.

Calcula el avance con
`python3 ../estrategia-monetizacion-youtube/scripts/calculadora_monetizacion.py` si esa skill está
instalada; si no, horas que faltan ÷ (minutos de media ÷ 60) = vistas que faltan.

## Fase C: entregable de plan de 30 días
```
## Configuración (checklist)
## Lanzamiento: día 1
| # | Título | Duración | Idea de miniatura | Por qué este tema (evidencia) |
## Calendario días 2–30
| Fecha | Video | Estado |
## Cómo conseguimos los primeros espectadores
## Qué medimos cada semana y qué hacemos con el resultado
```
Pon fechas reales a partir de hoy.

## Nivel de fans (antes de los anuncios)
Con 500 suscriptores, 3 videos públicos en 90 días y 3,000 h (o 3 M vistas de Shorts en 90 días)
se puede entrar al nivel de fans del YPP: membresías, Super Thanks y YouTube Shopping (afiliados), sin
anuncios. Cifras de terceros; confirmar en la pestaña Ingresos. Avisa a Yon cuando el canal se acerque.

## Fase D: antes de solicitar la monetización
Cuando el canal cumpla los números, no pidas de inmediato. Revisa el canal como el revisor
(sistemas y personas miran todo el canal). Abre el canal en incógnito y responde:
1. ¿Se entiende de qué va el canal en 10 segundos?
2. Videos más vistos: ¿son lo mejor y cumplen las normas?
3. Videos más nuevos: ¿mantienen la calidad?
4. Videos con más horas: ¿original, con aporte propio?
5. Títulos, miniaturas y descripciones: ¿prometen lo que el video entrega? ¿Sin engaño?
6. "Acerca de": ¿completo?
7. ¿Algún video parece hecho con plantilla, intercambiable con otro, o rehecho de un video ajeno?
   Eso cae en "contenido no auténtico". Mejóralo agregando aporte propio; no lo borres
   (borrar quita horas) salvo que viole normas.
8. Verificación en 2 pasos, cero advertencias, AdSense listo con datos fiscales (W-9 si vive en EE. UU.).
9. Videos hechos con IA realista marcados en "Uso de IA". Ningún avatar de IA tratando temas sensibles
   (salud, finanzas personales, noticias, política): desde julio 2026 eso no se monetiza.

Entrega una tabla con ✅/⚠️ por punto y qué corregir. Recuerda: un rechazo obliga a esperar 30 días
(o apelar en 21), y un segundo rechazo 90 días. Cerca del 1 de febrero de 2027, un rechazo puede
empujar el canal al requisito de 8,000 horas.

## Si ya lo rechazaron
Pide el motivo que dio YouTube. Si es "contenido reutilizado/no auténtico", el plan es agregar
narración propia, análisis, investigación original y variedad de formato en los videos más vistos
y en los nuevos, y seguir publicando 30 días antes de volver a pedir. Apelar solo si Yon puede
explicar con claridad qué aporta cada video.
