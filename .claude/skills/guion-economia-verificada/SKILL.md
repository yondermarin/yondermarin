---
name: guion-economia-verificada
description: >-
  Escribe guiones para el canal de YouTube de Yon (a cámara, en español) sobre noticias económicas, bolsa y cripto, donde cada dato viene de noticias reales confirmadas por al menos 2 medios serios (o 1 medio + datos oficiales), con fuente y fecha. Lo que no está verificado se plantea como pregunta abierta al público para que comente. Nunca recomienda comprar ni vender: explica qué pasó, por qué y cómo afecta al bolsillo. Gancho fuerte en 30 segundos, bucles abiertos para retener, marca VERIFICADO / PREGUNTA ABIERTA en cada dato y lista de fuentes al final. Úsala cuando Yon diga "escribe el guion", "guion sobre [noticia]", "video de bitcoin/bolsa/cripto/Fed/inflación", "qué pasó con", "explica la caída de", o pida un video de noticias económicas, aunque no diga "guion" ni "verificado". No aplicar a tatuajes ni YonderInk.
---

# Guion de economía verificado

## Por qué así
El canal vende confianza. En dinero y cripto circulan rumores todos los días; si Yon repite uno, pierde
credibilidad y puede caer en las reglas de desinformación de YouTube. Por eso: solo hechos confirmados
como hechos, y todo lo demás como pregunta para el público. Las preguntas abiertas además generan
comentarios, que ayudan al video.

## Reglas que no se rompen
1. **Dato = 2 fuentes serias**, o 1 medio serio + un dato oficial (FRED, BLS, Fed, SEC, BEA, empresa en
   su comunicado oficial). Cada dato lleva medio, fecha de publicación y link.
2. **Sin opiniones de Yon ni suposiciones como hechos.** Las opiniones de terceros se dicen como suyas
   ("según Standard Chartered…") y solo si están confirmadas por 2 medios.
3. **No verificado → PREGUNTA ABIERTA** al público, diciendo qué se sabe y qué no.
   Ej.: "¿De verdad la IA ya puede romper el cifrado de Bitcoin? Nadie lo ha demostrado todavía."
4. **Nunca recomendar comprar, vender, mantener ni "es buen momento".** Tampoco precios objetivo propios.
   Sí explicar qué pasó, por qué, y cómo afecta al bolsillo (ahorros, deudas, trabajo, precios).
   Pronósticos de bancos: decir que son pronósticos y que fallan a menudo.
5. **Precios con fecha y hora o día de cierre.** En cripto cambian cada minuto: usar cierres diarios de
   una fuente de datos (FRED `CBBTCUSD` = Coinbase) y decir "al cierre del día X".
6. No inventar citas. Una cita textual solo si está en el artículo leído.

## Qué cuenta como fuente seria
- **Sí:** AP, Reuters, Bloomberg, WSJ, FT, NYT, CNBC, Yahoo Finance (artículos de sus reporteros),
  MarketWatch, Barron's, Axios, Fortune; prensa cripto con redacción y correcciones: CoinDesk,
  The Block, Decrypt, Bitcoin Magazine (para cripto, al menos una de las dos fuentes debe ser
  de la lista general o un dato oficial). Datos: FRED, BLS, BEA, Fed, SEC, Tesoro, comunicados oficiales.
- **No:** resúmenes hechos por IA (ej. "Key facts" de TradingView), agregadores, blogs, posts en X,
  YouTube, Telegram, "dicen que", capturas sin link.
- Nota: desde este servidor no se pueden buscar Reuters, AP, WSJ, FT ni NYT (bloquean el buscador). Usa
  los otros, o pide a Yon que abra el link en su navegador si hace falta.

## Paso 1: investigar (antes de escribir una línea)
1. `WebSearch` (modo extended para noticias de la semana) y leer los artículos completos con el agente
   `web-fetch`, pidiendo fecha, autor, cifras exactas y quién dijo qué.
2. Precios y series: `../investigacion-economia-eeuu/scripts/datos_fred.py SERIE --desde AAAA-MM-DD --csv x.csv`
   (`CBBTCUSD` bitcoin, `CBETHUSD` ether, `SP500`, `NASDAQCOM`, `DJIA`, `VIXCLS`, `DGS10` bono 10 años,
   `FEDFUNDS`, `CPIAUCSL`). Revisa los datos raros con Python, no a ojo.
3. Tabla de verificación (se entrega con el guion):
| # | Dato | Fuente 1 (medio, fecha, link) | Fuente 2 | Estado |
Estado: VERIFICADO, o PREGUNTA ABIERTA (solo 1 fuente, fuentes que no coinciden, rumor).
Si las fuentes dan cifras distintas, usa la de datos oficiales o di el rango.

## Paso 2: estructura (10–12 min ≈ 1,400–1,700 palabras)
1. **Gancho (0–30 s):** el hecho más fuerte en números + la pregunta que todos se hacen + promesa de lo
   que el video responde. Abre un bucle: "y al final te explico lo que casi nadie está contando".
2. **Qué pasó (30 s–2 min):** cronología con fechas.
3. **Por qué pasó (bloques):** cada causa = un bloque. Cada bloque termina abriendo el siguiente
   ("pero eso no explica por qué cayó tan rápido…").
4. **Lo que NO sabemos (preguntas abiertas):** las dudas reales, como preguntas al público.
5. **Cómo afecta a tu bolsillo:** a quien tiene, a quien no tiene, al resto de la economía. Sin consejos
   de compra o venta.
6. **Cierre (30 s):** cerrar los bucles abiertos, recordar que no es asesoría, pregunta para comentarios
   y video siguiente.
Bucles abiertos: al menos 3 promesas que se cumplen más adelante. Cada 60–90 s debe haber un dato
nuevo, una pregunta o un cambio de imagen.

## Paso 3: formato del guion
Usa la plantilla de `references/plantilla-guion.md`. Cada frase con dato termina en una marca:
`[V3]` = VERIFICADO, número de la tabla. `[P2]` = PREGUNTA ABIERTA. Indicaciones para la edición
(`>> PANTALLA:`) junto a la frase donde van (las usa `edicion-video-economia`).
Al final: tabla de verificación completa, lista de fuentes con links, conteo de palabras y duración.

## Paso 4: revisión antes de entregar
- [ ] Ninguna frase con número sin marca
- [ ] Ningún "compra", "vende", "invierte", "es momento de", "va a subir/bajar"
- [ ] Opiniones solo atribuidas
- [ ] Gancho dura ≤ 30 s (~70 palabras)
- [ ] Bucles abiertos cerrados al final
- [ ] Aviso de "no es asesoría financiera"
Entrega también `teleprompter.txt` (solo el texto que Yon lee, sin marcas).
