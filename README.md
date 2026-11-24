# Instruccions per a usar el repositori

## Paquets necessaris

Per a usar els codis és necessari tenir instal·lats `numpy` i `matplotlib` (`matplotlib.pyplot`). Si es vol executar el codi que fa l'animació, també es fan servir `matplotlib.cm` i `matplotlib.animation`, que ja venen amb `matplotlib`.

## Arxius previs

Els arxius previs (amb l'índex `a`) contenen classes i funcions que s'usen a diversos dels arxius posteriors.

## Dades

Els arxius `c_errors` fan servir dades dels arxius `b`. L'arxiu `d_resolucio_problema` fa servir una dada de l'arxiu `c_errors`. Aquestes dades estan guardades en fitxers de tipus `.npy`. Com que els documents ja són a la carpeta, les línies de codi que generen aquests fitxers estan comentades.

## Obtenció de gràfiques

En executar algun arxiu `b` o `c`, la terminal mostra l'error de cada gamma, es mostren en pantalla les gràfiques de l'informe i s'indica a la terminal a quin mètode i gamma fan referència.

## Animació

En executar l'arxiu `d_animacio`, es mostra en pantalla l'animació. També es guarda com a arxiu `.gif`. Com que l'animació ja és a la carpeta, la línia de codi que la guarda està comentada.