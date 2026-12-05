---
name: empaque-video-youtube
description: >-
  Convierte una idea en un video que la gente quiera abrir y terminar en YouTube: encuentra ideas que ya rindieron por encima de lo normal (outliers), escribe 10 títulos y elige el mejor, diseña 3 conceptos de miniatura con prompt para generarla, y arma la estructura del guion con gancho corto y varias "misiones" (problema → recompensa) a lo largo del video. Úsala cuando Yon pida "ideas de videos", "título para este video", "miniatura", "gancho", "estructura del guion", "por qué este video no tuvo vistas", "CTR bajo", "la gente se va al principio", o antes de producir cualquier video del canal de monetización, aunque no diga "empaque". No aplicar a tatuajes, YonderInk ni a Reels de Instagram.
---

# Empaque del video: idea, título, miniatura y gancho

## Por qué
YouTube prueba cada video con un grupo pequeño y lo agranda solo si hacen clic y se quedan
(Danny Why). Para casi todos los creadores analizados el título y la miniatura pesan más que la
producción, y Duodedos dice que ahí está ~80 % del crecimiento. Pero un clic que no se cumple hunde
el video: el empaque tiene que prometer algo que el video sí entrega.

## Entradas
- Nicho y público (quién es la persona que ve).
- Tema propuesto o "dame ideas".
- Opcional: video ya publicado con sus números (CTR, % visto) para diagnosticar.

## Paso 1: idea con evidencia
Una buena idea ya demostró que interesa. Busca 3–5 videos del tema que rindieron muy por encima
del tamaño de su canal en los últimos 6–12 meses:
- Con vidIQ con créditos: `vidiq_outliers`, `vidiq_youtube_video_idea`, `vidiq_trending_videos`,
  `vidiq_keyword_research`.
- Sin vidIQ: `WebSearch` + búsqueda en YouTube (o pide a Yon capturas).

Para cada idea anota: video de referencia, vistas vs. suscriptores del canal, antigüedad, y
**el ángulo propio** (qué agrega Yon: dato nuevo, prueba real, mejor explicación, otra perspectiva,
versión en español que no existe). Sin ángulo propio, la idea es copia, y la copia es lo que
YouTube rechaza como contenido no auténtico.

Prefiere temas que se sigan buscando dentro de un año: las horas se cuentan en 12 meses.

## Paso 2: títulos
Escribe 10 títulos y elige 1 principal y 1 alternativo. Reglas:
- 40–60 caracteres; lo importante en las primeras 5 palabras (en móvil se corta).
- Una sola promesa clara: resultado, curiosidad, contraste o número.
- Español natural, sin mayúsculas en todo, sin clickbait que el video no cumpla.
- Distinto al título de referencia: inspírate en la estructura, no copies.
Patrones que funcionan: "Cómo [resultado] sin [obstáculo]", "Por qué [creencia común] es falsa",
"[Número] [cosas] que [consecuencia]", "La verdad sobre [tema]", "[Persona/empresa] y [giro inesperado]".
Si hay vidIQ, puntúa con `vidiq_score_title`.

## Paso 3: miniatura (3 conceptos)
Por cada concepto: idea en una frase, elemento principal, máximo 3–4 palabras de texto que no
repitan el título, colores con contraste, y un prompt listo para generarla (ChatGPT/imagen,
`vidiq_generate_thumbnail` o Higgsfield si están disponibles). Debe entenderse en tamaño pequeño
de teléfono. Si se usa una miniatura de referencia, pide "inspírate, no copies" y cambia
composición y texto.

## Paso 4: estructura del guion ("videojuego", Danny Why)
1. **Gancho (0–30 s):** confirma lo que prometió el título y di por qué quedarse hasta el final.
   Sin presentaciones largas ni "hola, bienvenidos".
2. **Misiones:** divide el video en 3–5 bloques; cada uno abre un problema o pregunta y lo
   resuelve con una recompensa concreta (dato, revelación, paso). No guardar la única recompensa
   para el final.
3. **Bucles abiertos:** al cerrar una misión, adelanta la siguiente ("y lo que viene cambia todo").
4. **Cierre:** recompensa final + invitación al video siguiente más relacionado (pantalla final).
   Pide suscripción solo a quien llegó al final.

Si el video lo produce `pipeline-video-youtube`, entrégale este empaque como entrada.

## Diagnóstico de un video que no funcionó
| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Pocas impresiones | Tema sin demanda o canal aún sin clasificar | Cambiar a idea con evidencia; más videos del mismo tema |
| CTR < 3 % | Título o miniatura | Probar título y miniatura nuevos (prueba A/B de YouTube si está disponible) |
| Buen CTR, se van en 30 s | Gancho no cumple la promesa | Reescribir inicio en próximos videos |
| Caída a mitad | Falta de misiones / relleno | Recortar y meter bloques con recompensa |
| Buen % visto, pocas vistas | Empaque poco atractivo | Re-empacar el mismo video |

## Entregable
```
## Idea
(tema + referencia con números + ángulo propio)
## Títulos (10) → elegido y alternativo
## Miniaturas (3 conceptos con prompt)
## Estructura del guion (gancho + misiones + cierre, con tiempos aproximados)
```
