# Solución: Volquetes del tren eléctrico Línea 2

Enunciado: `ejemplos/volquetes_linea2.md`. Modelo: `volquetes_linea2.mod` (biblioteca `PROMOD.GLB`).
Layout: `volquetes_linea2_layout.png`. Resultados: `resultados_volquetes/` (**170 h, 6 réplicas**).

## Supuestos

- La corrida dura **170 h** (10 200 min) y tiene 6 réplicas, según la corrección del profesor en clase. El enunciado escrito decía 165 h.
- Material: llega un lote cada `E(30)` min, con `U(16,4)` t (uniforme de 12 a 20 t), y se acumula en la variable `VStock`. La tuneladora sigue produciendo hasta las 170 h.
- Cada volquete carga exactamente 10 t: espera en el patio hasta que haya al menos 10 t disponibles y hasta que una pala quede libre.
- Carga: "uniforme con media 8 y desvío 2" → `U(8,3.46)` (semiancho = 2·√3). Descarga: `U(8,2)` (de 6 a 10 min).
- Viajes: ida `E(45)` y retorno `E(40)`, como lógica de movimiento (`Move For`).
- A las 160 h, los volquetes vacíos se retiran: los que esperan en el patio salen con el siguiente lote de material (≤ 30 min en promedio) y los que vuelven del botadero salen al llegar. Los volquetes ya cargados terminan su viaje y su descarga.
- Las 10 toneladas cuentan como ingresadas al botadero al terminar la descarga. Los 10 volquetes llegan al patio en t = 0 y no hay calentamiento.

## Modelo

| Elemento | Definición |
| --- | --- |
| Locaciones | `Patio` (INF, material), `ColaPatio` (INF, volquetes esperando), `Carga` (cap. 2), `Botadero` (INF) |
| Entidades | `Volquete`, `Material` |
| Recurso | `Pala`, 2 unidades |
| Arribos | 10 `Volquete` en `ColaPatio` (una vez, t = 0); `Material` en `Patio`, `E(30)`, ocurrencias INF |
| Atributo | `A_T` (hora de llegada al patio) |
| Variables | `VStock` (t en el patio), `VTon` (t al botadero), `VNCarg`, `VSumEsp`, `VEspProm`, `VMaxEsp`, `VFin` (aviso de cierre) |

| Entidad | Locación | Operación | Destino (regla) |
| --- | --- | --- | --- |
| Material | Patio | `VStock = VStock + U(16,4)`; si `Clock(hr) >= 160` → `VFin = 1` | EXIT |
| Volquete | ColaPatio | `Wait Until VStock >= 10 Or VFin = 1`; si `Clock(hr) >= 160` → `Route 2`; si no: `VStock − 10`, `Get Pala`, registra la espera → `Route 1` | 1: Carga · 2: EXIT |
| Volquete | Carga | `Wait U(8,3.46)`; `Free Pala` | Botadero, `Move For E(45)` |
| Volquete | Botadero | `Wait U(8,2)`; `VTon = VTon + 10` | ColaPatio, `Move For E(40)` |

El volquete toma la pala en `ColaPatio`. Así, quien espera material o pala permanece en la cola, y las estadísticas de `ColaPatio` miden la espera real en la zona de excavación.

## Respuestas (6 réplicas de 170 h)

### a) Toneladas de material ingresadas al botadero

| Réplica | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| t | 4 950 | 5 130 | 4 910 | 4 860 | 4 890 | 5 330 |

**Mínimo 4 860 t (réplica 4) · Máximo 5 330 t (réplica 6)** · promedio 5 012 t.

### b) Espera de los volquetes en el patio de desmonte (min)

| Estadístico | Promedio | Mínimo | Máximo |
| --- | --- | --- | --- |
| Espera promedio por carga (`VEspProm`) | **91.31** | **79.52** (rép. 6) | **99.42** (rép. 4) |
| Espera máxima individual (`VMaxEsp`) | 359.9 | 224.5 (rép. 6) | 439.5 (rép. 5) |

Por réplica, la espera promedio fue: 91.89 · 88.14 · 94.27 · 99.42 · 94.63 · 79.52.
El campo nativo `ColaPatio` → *Average Minutes Per Entry* da 90.37 en promedio (80.60–98.04).
Es algo menor porque también cuenta las 10 salidas finales, que casi no esperan.
La espera mínima individual es ≈ 0 min (un volquete que llega cuando hay ≥ 10 t y una pala libre).

### c) Tiempo ocioso de las palas (% Idle del reporte)

| | Promedio | Mínimo | Máximo |
| --- | --- | --- | --- |
| Pala (2 unidades) | **80.47 %** | **79.64 %** (rép. 6) | **81.28 %** (rép. 5) |
| Pala.1 | 80.48 % | 79.67 % | 81.21 % |
| Pala.2 | 80.47 % | 79.60 % | 81.35 % |

En minutos, la media por unidad es ≈ 8 208 min ociosos de 10 200. Las palas se usan solo ≈ 19.5 %, porque el material es el cuello de botella.

### d) Cola de volquetes en la zona de excavación (`ColaPatio`)

| Estadístico | Promedio | Mínimo | Máximo |
| --- | --- | --- | --- |
| Cola promedio (*Average Contents*) | **4.52** | **4.29** (rép. 6) | **4.77** (rép. 4) |
| Cola máxima (*Maximum Contents*) | 10 | 10 | 10 |

La cola máxima es 10 en todas las réplicas, porque los 10 volquetes inician juntos en el patio. La cola mínima es 0.

## Validación

- **Conservación**: las entradas a `ColaPatio` (511.2) son iguales a las cargas (`VNCarg` = entradas a Carga = 501.2) más los 10 retiros. Salen los 10 volquetes en las 6 réplicas (`Total Exits` = 10).
- **Material**: se generan ≈ 338 lotes × 16 t ≈ 5 400 t, que son 5 012 t al botadero más ≈ 380 t que quedan en el patio (`VStock`).
- **Utilización de palas**: 501 cargas × 8 min / (2 × 10 200) = 19.6 %. El reporte da 19.53 % de uso.
- **Espera a mano**: el material llega a 32 t/h, una carga de 10 t cada 18.75 min. Con 10 volquetes, cada uno carga cada ≈ 187.5 min.
  Su ciclo sin espera es 8 + 45 + 8 + 40 = 101 min, así que espera ≈ 86 min. El modelo da 91 min.
