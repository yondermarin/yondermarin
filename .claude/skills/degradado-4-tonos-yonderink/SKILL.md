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

## Modo SÓLIDO + STENCIL (por defecto, para cualquier diseño) — `zonas_solidas.py`

Lo que Yon pidió (01-dic-2026), en orden:
- **Negro, 3 grises de oscuro a claro y blanco**; cada zona **un solo tono sólido**, sin manchas ni islitas.
- **Separación entre cada tono distinto** (línea negra entre zonas).
- **Que sirva para cualquier diseño.**
- **Stencil = solo las líneas de separación de cada tono** (sin rellenos).

Necesita `numpy`, `pillow`, `scipy` (`pip install --break-system-packages scipy`).

1. `python3 zonas_solidas.py diseno.png diseno`
   Salidas:
   - `diseno_solido.png`: tonos sólidos (paleta 0, 46, 97, 142, 255) con línea de separación, 3000 px, 300 DPI.
   - `diseno_hoja.png`: lo mismo con los círculos de batoque al lado.
   - `diseno_stencil.png`: **solo líneas**: una línea en cada frontera entre tonos distintos (incluye el contorno de las masas negras; las líneas finas del dibujo quedan como una sola línea).
2. Detecta solo el tipo de diseño (`--tipo auto`):
   - **Color / grises** (personajes, flash, mascotas): separa zonas de color, asigna tonos por brillo y, si un gris queda casi sin usar, reparte los colores intermedios para que los 3 grises tengan área parecida.
   - **Solo línea** (barroco, filigrana, lettering): 2 tonos; el sólido es el dibujo limpio y el stencil es la línea tal cual.
3. **Revisa con Read** la hoja y el stencil. El script imprime cada color detectado y su tono; reasigna con `--forzar color:tono` (0 negro … 4 blanco) siguiendo las reglas del estilo:
   - Ropa/capucha principal → gris oscuro o negro; contornos y huecos → negro.
   - Cara/piel del personaje → gris medio o claro (o blanco si es el foco).
   - Ojos, dientes, brillos → blanco.
   - Fondo/humo → gris medio con luces en gris claro o blanco; nunca un fondo grande en gris claro.
4. Ajustes:
   - Línea de separación del sólido → `--separacion 7` (0 = sin línea). Línea del stencil → `--grosor-stencil 4`.
   - Quedan islitas → `--min-zona 0.001`; formas más simples → `--suave 2`.
   - Se pierde un detalle blanco/negro (dientes, ojos) → `--min-detalle 0.00003`.
   - Más o menos zonas → `--colores 8` / `--colores 14`. Forzar tipo → `--tipo color` / `--tipo linea`.
5. Envía con SendUserFile la hoja, el sólido y el stencil.
6. Ejemplo de referencia (calavera con astas, color plano), asignación que mejor quedó: `--colores 10 --forzar 9:1,2:1,4:1,8:3,0:2,7:2,3:3,6:4`.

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
