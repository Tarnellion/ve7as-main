---
title: "Chicken Road: RTP del 98 %, tres versiones y probabilidades"
description: "Chicken Road tiene tablas de RTP del 98 %, 97 % y 92 %. Cómo saber cuál te ha tocado, la probabilidad de cada paso y qué hace el tope de 10.000 $."
slug: chicken-road-review
status: published 2026-12-11 (slot-review-chicken-road, body_es); Spain ad-rules check done, see chicken-road.data.md
checked: 2026-12-11
source: chicken-road.en.md (commit aebd8e7)
---

# Chicken Road: qué cubre de verdad el RTP del 98 %

Chicken Road es un juego de casino de InOut Games lanzado el 4 de abril de 2024: una gallina cruza una carretera carril a carril, cada carril sube el multiplicador y un solo choque termina la ronda sin nada. El proveedor anuncia un retorno al jugador del 98 %. El propio código del juego contiene tres tablas de pagos —98 %, 97 % y 92 %— y es el casino, no el jugador, quien decide cuál funciona. Con una apuesta de 1 $, eso es la diferencia entre perder de media unos 2 $ o unos 8 $ cada cien rondas.

## El juego en una tabla

| | Valor | De dónde sale |
|---|---|---|
| Proveedor | InOut Games | página del juego del proveedor |
| Lanzamiento | 4 de abril de 2024 | página del juego del proveedor |
| RTP anunciado | 98 % | página del juego del proveedor |
| Versiones de RTP en el código | 98 %, 97 %, 92 % | cliente de la demo oficial |
| Niveles de dificultad | Easy (24 carriles), Medium (22), Hard (20), Hardcore (15) | reglas de la demo oficial |
| Primer multiplicador, de Easy a Hardcore (versión del 98 %) | 1,03x, 1,12x, 1,23x, 1,63x | demo oficial |
| Multiplicador máximo, de Easy a Hardcore (versión del 98 %) | 19,44x, 1788,8x, 41.321,43x, 2.542.251,93x | cliente de la demo oficial |
| Apuestas en la demo oficial | de 0,01 $ a 150 $ | reglas de la demo; cada casino fija las suyas |
| Ganancia máxima en la demo oficial | 10.000 $ por ronda | reglas de la demo; cada casino fija la suya |
| Probabilidad de choque | el proveedor no la publica | — |
| Carriles mortales, de Easy a Hardcore | 1, 3, 5 y 10 de 25 | los revela el juego al acabar cada ronda en la demo oficial; comprobación nuestra, 11 de diciembre de 2026 |
| Equidad | provably fair: el resultado lo fijan una semilla del servidor y las de los jugadores antes de que te muevas | ajustes de la demo |

## Tres versiones de RTP y cómo saber cuál estás jugando

La pantalla de reglas de la demo oficial indica los límites de apuesta y la ganancia máxima, pero no el RTP. Los multiplicadores delatan la versión. Compara el primer carril en Hardcore, o el primero y el quinto en Easy:

| Versión | Hardcore, carril 1 | Easy, carril 1 | Easy, carril 5 |
|---|---|---|---|
| 98 % | 1,63x | 1,03x | 1,23x |
| 97 % | 1,61x | 1,03x | 1,22x |
| 92 % | 1,53x | 0,95x | 1,15x |

El juego muestra los multiplicadores con punto decimal (1.63x); aquí usamos coma. En la versión del 92 %, el primer carril de Easy paga 0,95x: dar un paso y cobrar devuelve menos de lo apostado.

## Lo que cuesta una ronda

El retorno al jugador es una media a largo plazo. Si cobras pronto, la casa se queda de media con el 2 % de cada apuesta en la versión del 98 %, el 3 % en la del 97 % y el 8 % en la del 92 %. Las salidas lejanas cuestan más en las versiones del 98 % y del 97 %, como se ve más abajo. Con salidas tempranas y 120 rondas por hora (es nuestra suposición; tu ritmo puede ser otro):

| Apuesta | Versión del 98 %, por hora | Versión del 97 %, por hora | Versión del 92 %, por hora |
|---|---|---|---|
| 0,50 $ | 1,20 $ | 1,80 $ | 4,80 $ |
| 1 $ | 2,40 $ | 3,60 $ | 9,60 $ |
| 5 $ | 12,00 $ | 18,00 $ | 48,00 $ |

Son medias a largo plazo. Una hora concreta puede acabar muy por encima o muy por debajo; eso es lo que cambia el nivel de dificultad.

## La probabilidad de cada carril

InOut Games no publica la probabilidad de choque, pero el juego la deja ver de forma indirecta. Al terminar una ronda, revela dónde estaban los choques. En la demo oficial, que usa la tabla del 98 %, reveló 1 posición en Easy, 3 en Medium, 5 en Hard y 10 en Hardcore, siempre numeradas del 0 al 24: la carretera tiene 25 carriles, y esa cantidad de ellos termina la ronda. El número de carriles que puedes cruzar en cada nivel es exactamente 25 menos esa cantidad, y el mismo modelo reproduce los 81 multiplicadores de la tabla del 92 %. En 40 rondas de Hardcore que jugamos con dinero de demo, 16 terminaron en el primer carril —el 40 % que predice el modelo— y los carriles mortales se repartieron de forma uniforme por la carretera.

| Nivel | Choque en el carril 1 | Unos 2x | Unos 10x | Unos 100x | Último carril |
|---|---|---|---|---|---|
| Easy | 4 % | 2,04x, 1 de cada 2 | — | — | 19,44x, 1 de cada 25 |
| Medium | 12 % | 2,33x, 1 de cada 2 | 11,74x, 1 de cada 14 | 182,51x, 1 de cada 230 | 1788,8x, 1 de cada 2300 |
| Hard | 20 % | 2,56x, 1 de cada 3 | 10,56x, 1 de cada 12 | 172,42x, 1 de cada 211 | 41.321,43x, 1 de cada 53.130 |
| Hardcore | 40 % | 2,8x, 1 de cada 3 | 15,21x, 1 de cada 18 | 140,24x, 1 de cada 168 | 2.542.251,93x, 1 de cada 3.268.760 |

Los multiplicadores son de la versión del 98 %. Llegar al último carril de Hardcore ocurre 1 vez de cada 3.268.760: a 120 rondas por hora sin parar, eso es una vez cada unos tres años de media.

## El tope de 10.000 $ y los multiplicadores grandes

En la demo oficial, una ronda paga como mucho 10.000 $. Por encima de esa cifra, un multiplicador más alto no añade nada:

| Apuesta | Medium | Hard | Hardcore |
|---|---|---|---|
| 0,10 $ | nunca llega al tope | nunca llega al tope | tope desde el carril 14 (233.448,29x) |
| 1 $ | nunca llega al tope | tope en el último carril (41.321,43x) | tope desde el carril 13 (39.301,05x) |
| 10 $ | tope en el último carril (1788,8x) | tope desde el carril 18 (2007,63x) | tope desde el carril 11 (2643,89x) |
| 150 $ | tope desde el carril 19 (92,17x) | tope desde el carril 14 (94,99x) | tope desde el carril 8 (140,24x) |

Easy nunca llega al tope: su pago máximo con la apuesta máxima de 150 $ es de 2916 $. En Hardcore, los 2.542.251,93x del último carril no se pueden pagar completos con ninguna apuesta que admita la demo: incluso la mínima de 0,01 $ daría 25.422,52 $. Cada casino fija sus propios límites y los indica en las reglas del juego. Allí donde se aplica un tope, rebaja el retorno real de cualquier plan que apunte a los carriles lejanos.

## ¿Se mantiene el 98 % en cada cobro?

Con 25 carriles y las probabilidades de arriba, los multiplicadores del 98 % devuelven alrededor del 98 % solo en las salidas tempranas: hasta el carril 21 en Easy, el 11 en Medium, el 6 en Hard y el 4 en Hardcore. A partir de ahí el retorno baja —a cerca del 79 % en Easy y al 86–88 % en los demás niveles— y sigue cayendo hasta el 77,8 % en el último carril de cada nivel:

| Salida | Easy | Medium | Hard | Hardcore |
|---|---|---|---|---|
| Hacia 2x | 97,9 % | 98,2 % | 98,0 % | 98,0 % |
| Hacia 10x | — | 84,2 % | 86,8 % | 86,0 % |
| Último carril | 77,8 % | 77,8 % | 77,8 % | 77,8 % |

Las capturas promocionales del propio proveedor muestran otra tabla del 98 %. En ellas, los dos últimos carriles de Hardcore pagan 291.216,80x y 3.203.384,80x: exactamente el 98 % con probabilidades de 1 entre 297.160 y 1 entre 3.268.760. La demo oficial paga 233.448,29x y 2.542.251,93x en esos mismos carriles, lo que con las mismas probabilidades da el 78,6 % y el 77,8 %. No sabemos cuándo se usó la tabla de las capturas ni si algún casino la sigue usando.

![Captura promocional de Chicken Road de InOut Games: los dos últimos carriles de Hardcore a 291.216,80x y 3.203.384,80x](https://cdn.sanity.io/images/g2lmhk5n/production/8eb37feba9e08b404ddc2b8e0c85a1b063e517fe-1919x1079.png?w=1000&auto=format)

*Captura promocional: InOut Games. Sus multiplicadores no son los que muestra hoy la demo oficial.*

En la versión del 92 %, cada salida devuelve el 92 %. Así que quien apunta a 10x o más sale peor parado con la versión «del 98 %» que con la del 92 %. El 98 % anunciado describe los primeros carriles, no los lejanos con los multiplicadores grandes. La tabla del 97 % sigue el mismo patrón; no encontramos ninguna demo que la use, así que para esa versión es un cálculo nuestro a partir de sus multiplicadores.

## La dificultad cambia las oscilaciones

En las salidas tempranas, el nivel cambia cómo se vive una sesión, no su precio medio por ronda. En Easy la mayoría de las rondas devuelven algo y pocas lo pierden todo; en Hardcore el 40 % de las rondas termina en el primer carril. Salir de Hardcore en el carril 2 (2,8x, al que se llega más o menos 1 vez de cada 3) y salir de Easy en el carril 13 (2,04x, más o menos 1 vez de cada 2) devuelven ambas cerca del 98 %: el mismo precio, distintas oscilaciones. Apuntar más lejos también cambia el precio, por el tope y por el retorno que cae, como se ve arriba.

## Provably fair, predictores y «apps para ganar dinero»

Chicken Road es provably fair: antes de una ronda, el juego muestra un hash de la siguiente semilla del servidor, y el resultado lo fija esa semilla combinada con las de los jugadores. Los carriles de choque existen antes de tu primer paso y puedes comprobar la ronda después en tu historial de apuestas. De ahí salen dos cosas. El momento, las rachas y los «patrones» no mueven los carriles. Y nada fuera del servidor del juego puede ver dónde están antes de que acabe la ronda, así que un «predictor» o unas «señales» que dicen verlos no tienen nada que leer.

Chicken Road es un juego de casino real que el proveedor vende a operadores. No es una «app para ganar dinero»: todas sus versiones devuelven menos de lo que reciben.

## El feed de «Live wins»

La demo oficial muestra un feed con ganancias de otros jugadores en euros y rupias mientras tú juegas con dólares de demo. No podemos saber de dónde salen. Solo muestra ganancias; las pérdidas que las pagan no aparecen.

## Preguntas frecuentes

**¿Cuál es el RTP de Chicken Road?** El 98 % en la versión que anuncia el proveedor. El código del juego también contiene versiones del 97 % y del 92 %, y el casino elige una.

**¿Cómo sé qué versión usa mi casino?** Mira el primer carril de Hardcore: 1,63x es la del 98 %, 1,61x la del 97 % y 1,53x la del 92 %.

**¿Cuál es la ganancia máxima?** En la demo oficial, 10.000 $ por ronda. Cada casino fija su propio límite.

**¿Qué probabilidad hay de llegar al huevo de oro en Hardcore?** 1 entre 3.268.760: los 15 carriles seguros de 25, con 10 mortales.

**¿Hay alguna estrategia que mejore las probabilidades?** No. Los carriles están fijados antes de que te muevas. En las salidas tempranas, el nivel y el punto de salida cambian las oscilaciones, no la parte que se queda la casa; las salidas lejanas pagan menos, por el tope y por el retorno que cae, como se explica arriba.

**¿Chicken Road es real o falso?** Es un juego real de InOut Games, lanzado en abril de 2024. Eso no hace legítimo a cualquier sitio o app que use su nombre.

## Fuentes y método

- InOut Games, página del juego Chicken Road (inout.games/game/chicken-road): fecha de lanzamiento y RTP anunciado. Consultada el 11 de diciembre de 2026.
- Demo oficial abierta desde esa página: reglas, límites de apuesta, ganancia máxima, ajustes provably fair y multiplicadores en pantalla. Consultada el 11 de diciembre de 2026.
- El código público del cliente de la demo: tablas de pagos de las versiones del 98 %, 97 % y 92 %.
- Nuestra comprobación en la demo oficial, 11 de diciembre de 2026: 50 rondas con dinero de demo (1 en Easy, 3 en Medium, 3 en Hard y 43 en Hardcore), anotando las posiciones de choque que revela el juego al terminar cada ronda.
- Nuestros cálculos: coste por hora, umbrales del tope, probabilidades de cada carril y retornos. El modelo de 25 carriles reproduce todos los multiplicadores de la tabla del 92 % y coincide con lo que revela la demo del 98 %; para la tabla del 97 % es un cálculo nuestro.
