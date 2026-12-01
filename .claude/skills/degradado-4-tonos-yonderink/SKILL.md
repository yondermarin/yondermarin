---
name: degradado-4-tonos-yonderink
description: "Úsala cuando Yon mande un diseño o foto y pida separarlo en tonos para tatuar (black and grey): mapa de degradado en 4 tonos (negro sólido, gris oscuro, gris claro, blanco), un tono por batoque/tapa de tinta, con vista en colores falsos y % de cada tono. También para preguntas sobre el Mapa de degradado de Procreate."
---

# Mapa de degradado en 4 tonos — Yonderink

Origen: reel de Instagram (DgaIOxxsaur, en portugués) donde un tatuador usa **Procreate → Ajustes (varita) → Mapa de degradado** para dividir la luz del diseño en tantas zonas como **batoques** (tapas de tinta) va a usar en la sesión.

## Lo que enseña el video

- El Mapa de degradado reemplaza cada nivel de luz por un color de la barra: **izquierda = sombras/negros, centro = medios tonos, derecha = luces/blancos**.
- Se pone **una parada (punto) por batoque**. Con 4 batoques, 4 paradas; con 3, se quita una y quedan 3.
- Arrastrar cada parada hacia un lado o hacia el otro decide **cuánta superficie** se lleva cada tono.
- Él usa colores llamativos (púrpura → magenta → naranja → verde) solo para **ver las zonas con claridad**; luego cada color se traduce a la tinta real. Se puede poner el color exacto de cada parada.

## Versión Yonderink: 4 tonos black and grey

| Batoque | Tono | Gris (0-255) | Color falso de control |
|---|---|---|---|
| 1 | Negro sólido | 0 | Púrpura oscuro |
| 2 | Gris oscuro (wash fuerte) | 85 | Magenta |
| 3 | Gris claro (wash suave) | 170 | Naranja |
| 4 | Blanco / piel (sin tinta o tinta blanca en brillos) | 255 | Verde |

Las diluciones de cada batoque las decide Yon con su tinta; esto marca **dónde** va cada una, no la receta.

## Modo SÓLIDO (por defecto cuando Yon pide "sólidos") — `zonas_solidas.py`

Yon pidió (01-dic-2026): **negro, 3 grises de oscuro a claro y blanco, cada zona un solo tono sólido, sin manchas**. El corte píxel por píxel (`mapa_degradado.py`) deja manchas cuando el original tiene textura; para sólidos se usa `zonas_solidas.py` (necesita `scipy`: `pip install --break-system-packages scipy`).

1. `python3 zonas_solidas.py diseno.png diseno --colores 10`
   Separa el diseño en zonas de color (k-means), absorbe las manchitas en la zona vecina y rellena cada zona con un único tono de la paleta llamas (0, 46, 97, 142, 255). Salidas: `diseno_solido.png` (3000 px, 300 DPI) y `diseno_hoja.png` (con los círculos de batoque).
2. El script imprime cada color detectado con el tono asignado. **Revisa con Read** y reasigna con `--forzar color:tono` (0 negro, 1 gris oscuro, 2 gris medio, 3 gris claro, 4 blanco) siguiendo las reglas del estilo:
   - Ropa/capucha principal → gris oscuro; contornos y huecos → negro.
   - Cara/piel del personaje → gris medio o claro.
   - Luces y puntos de foco (ojos, dientes, brillos) → blanco.
   - Fondo/humo → gris medio con luces en gris claro o blanco; nunca un fondo grande en gris claro.
3. **Separación entre tonos (Yon la pidió, 01-dic-2026: "tiene que tener separación entre cada tono distinto")**: el script dibuja una línea negra en cada frontera entre dos tonos que no son negro (donde ya hay negro no hace falta). Grosor con `--separacion 7` (px a 3000 px); `0` la quita.
4. **Sin manchas (Yon rechazó la versión con islitas)**: las zonas de gris menores que `--min-zona` (0.0006 por defecto) se absorben en la vecina; los detalles en blanco o negro (dientes, ojos, brillos) se conservan hasta `--min-detalle` (0.00008). Formas más simples → `--suave 2`; si aún quedan islitas → `--min-zona 0.001`; si se pierde un detalle blanco → `--min-detalle 0.00003`. Más o menos zonas → `--colores 8` / `--colores 14`.
5. Ejemplo de referencia (calavera con astas, color plano): `--colores 10 --forzar 9:1,2:1,4:1,8:3,0:2,7:2,3:3,6:4` → negro 26 %, gris oscuro 8 %, gris medio 16 %, gris claro 6 %, blanco 45 %.

## Pasos (modo mapa de valores, para fotos o diseños con degradado)

1. Copia la imagen de Yon a la carpeta de trabajo (nunca edites el original).
2. Ejecuta el script de esta carpeta (necesita solo `numpy` y `pillow`):
   `python3 mapa_degradado.py diseno.png diseno`
   Genera `diseno_tonos.png` (4 grises, 300 DPI), `diseno_color.png` (colores falsos) y `diseno_comparacion.png` (original | tonos | colores + leyenda con el % de cada batoque).
3. **Revisa con Read** la comparación. Comprueba:
   - ¿Algún tono pasa del 60 % o queda por debajo del 3 %? → la imagen es muy oscura/clara: repite con `--auto` (cada tono ocupa área parecida) o mueve los cortes a mano.
   - ¿La cara/zona principal quedó con transiciones legibles (negro → gris oscuro → gris claro → blanco)?
   - ¿Hay manchitas o ruido? → sube `--limpieza 7` o `--suavizado 3`.
   - ¿Se perdieron detalles finos (ojos, letras)? → baja `--suavizado 1 --limpieza 3`.
4. Ajustes (equivalen a mover las paradas en Procreate):
   - Más negro sólido → sube el primer corte: `--cortes 35,55,80`
   - Más blanco/brillos → baja el último: `--cortes 20,45,65`
   - Otros grises de salida → `--grises 0,70,160,255`
   - 3 batoques → `--tonos 3`; 5 → `--tonos 5`
   - Imprimir grande → `--lado 4000`
   - Paleta de Yon (4 tintas + piel, ver abajo) → `--paleta llamas`
5. Envía con SendUserFile la comparación y el archivo `_tonos.png`. Ofrece el `_color.png` si quiere ver zonas al tatuar.

## Hacerlo a mano en Procreate (para explicarle a Yon)

1. Duplica la capa del diseño (deja el original de respaldo).
2. Ajustes (varita) → **Mapa de degradado** → Capa.
3. En la barra deja **4 paradas**: negro a la izquierda, gris oscuro, gris claro, blanco a la derecha. Toca cada punto para elegir el color exacto.
4. Para bordes duros (zonas separadas, no difuminadas) pon dos paradas del mismo color muy juntas a cada lado del cambio.
5. Mueve las paradas hasta que cada zona tenga el tamaño que quiere; para revisar, cambia temporalmente a colores falsos (púrpura, magenta, naranja, verde).

## Cómo responder

Español neutro, directo. Una línea con qué salió y el % de cada batoque, avisa la zona delicada (por ejemplo, cara con poco contraste) y ofrece el ajuste concreto. Recuérdale en una frase que es un mapa de valores de referencia: él decide las diluciones y la transición en piel.

Se combina con `stencil-solo-lineas-yonderink` (las líneas) y `tecnica-lineas-sombras-yonderink` (cómo sombrear cada zona).

## Mejora continua

Cuando Yon apruebe un ajuste distinto al de fábrica (cortes, grises, limpieza), cambia los valores por defecto del script y añade aquí una línea con el diseño, la fecha y el ajuste.

### Lo que Yon ya aprobó
- 01-dic-2026: Yon mandó referencias en grises sólidos (anime, caricatura, personaje con 4 llamas de muestra) y pidió tomar en cuenta solo las de tonos grises. De ahí salen la paleta `llamas` y las reglas de abajo.

## Paleta de referencia de Yon (`--paleta llamas`)

Medida de sus 4 llamas de muestra: **4 tintas + piel**.

| Batoque | Tono | Gris |
|---|---|---|
| 1 | Negro sólido | 0 |
| 2 | Gris oscuro | 46 |
| 3 | Gris medio | 97 |
| 4 | Gris claro | 142 |
| — | Blanco / piel (sin tinta) | 255 |

Los grises de Yon son más oscuros que la escala pareja: su gris más claro (142) está a media escala; lo claro de verdad es la piel.

## Reglas del estilo (de sus referencias en gris)

1. **Sombreado plano tipo cel**: zonas de gris sólido con borde duro; nada de degradado suave dentro de una forma.
2. **Cuerpo en gris medio/oscuro, luces en gris claro con forma recortada** (manchas con puntas, no óvalos difusos), sombra del lado contrario en gris oscuro o negro.
3. **Blanco puro solo para el foco**: dientes, ojos, vientre o pecho, brillos; siempre pegado a negro o gris oscuro.
4. **Contorno negro grueso** alrededor de la silueta; en estilo sticker, un segundo borde de gris oscuro por fuera.
5. **Ropa/masas oscuras en negro** con pliegues en gris oscuro, marco o fondo negro que enmarca la figura cuando se quiere más impacto.
6. Con `--paleta llamas`, revisar que el gris claro (142) no quede como fondo grande: si el diseño necesita fondo, mejor piel o negro.
