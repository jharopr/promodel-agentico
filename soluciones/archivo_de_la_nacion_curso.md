# Solución al estilo del curso: Archivo de la Nación

Modelo: `archivo_de_la_nacion_curso.mod`. Biblioteca gráfica: `PROMOD.GLB` (la del profesor).
Layout: `archivo_de_la_nacion_curso_layout.png`. Resultados: `resultados_curso/` (8 h, 15 réplicas).

## Modelo

| Elemento | Definición |
| --- | --- |
| Locaciones | `ColaEnt` (INFINITE) → `Recepcion` (cap. 2); `ColaSol` (INFINITE) → `ColaLote` (INFINITE) → `Consulta` (cap. 2) |
| Entidades | `Entrega`, `Solicitud`, `Lote` |
| Recurso | `Empleado`, 2 unidades, compartido por ambas estaciones |
| Arribos | `Entrega` en `ColaEnt`, `T(5,10,25)`; `Solicitud` en `ColaSol`, `E(7)`; primera vez 0 (valor por defecto) |
| Atributos | `A_T` (hora de llegada o de formación del lote), `A_P` (llegada de la primera solicitud del lote) |
| Variables | `VMaxEsp1`, `VMaxEsp2`, `VMaxEsp2P`, `VIniLote`, `VNSol` |

| Entidad | Locación | Operación | Destino |
| --- | --- | --- | --- |
| Entrega | ColaEnt | `GET Empleado`; actualiza `VMaxEsp1` | Recepcion |
| Entrega | Recepcion | `WAIT N(10,3)`; `FREE Empleado` | EXIT |
| Solicitud | ColaSol | `COMBINE 4`; `A_T = Clock(min)`; `A_P = VIniLote` | ColaLote (como Lote) |
| Lote | ColaLote | `GET Empleado`; actualiza `VMaxEsp2` y `VMaxEsp2P` | Consulta |
| Lote | Consulta | `WAIT N(15,6)`; `FREE Empleado` | EXIT |

El empleado se pide en la cola, así que quien espera empleado permanece en la cola y `Maximum Contents` mide la cola real.

## Respuestas (del reporte nativo de ProModel)

### Una réplica (réplica 1)

| Inciso | Valor |
| --- | --- |
| a) Ocio | Empleado.1: 182.46 min (38.0 %); Empleado.2: 171.37 min (35.7 %); total: 353.83 min |
| b) Espera máxima, estación 1 | 5.81 min |
| b) Espera máxima, estación 2 | 2.38 min (lote formado esperando empleado)¹ |
| c) Cola máxima | Estación 1 (ColaEnt): 1 · Estación 2 (ColaLote): 1² |

### Quince réplicas (mínimo y máximo entre réplicas)

| Inciso | Mínimo | Máximo |
| --- | --- | --- |
| d) Cola máxima, estación 1 (ColaEnt) | 1 | 2 |
| d) Cola máxima, estación 2 (ColaLote)² | 1 | 1 |
| e) Ocio Empleado.1 | 139.55 min (réplica 3) | 226.40 min (réplica 14) |
| e) Ocio Empleado.2 | 149.62 min (réplica 3) | 220.33 min (réplica 14) |
| e) Ocio Empleado (promedio de las 2 unidades) | 30.1 % (144.58 min) | 46.5 % (223.36 min) |

La cola mínima durante la jornada es 0 en todas las colas (el sistema empieza vacío).
Detalle por réplica: `resultados_curso/resumen_15_replicas.csv` y `resultados_curso/datos_por_replica.csv`.

## Notas

1. Medida desde la llegada de la primera solicitud del lote (incluye la formación del lote), la espera máxima es
   47.66 min en la réplica 1 (`VMaxEsp2P`; 39.11 a 63.63 min en 15 réplicas).
2. La cola de la estación 2 cuenta lotes que esperan empleado. Antes de formar el lote se juntan hasta 4 solicitudes en `ColaSol`
   (máximo 4 en todas las réplicas).

## Validación

- Conservación: llegan 36 entregas y 71 solicitudes en la réplica 1; se forman 17 lotes (68 solicitudes) y quedan 3 esperando lote (`VNSol` = 3).
- Un modelo construido por separado por otra persona, con la misma estructura, obtiene las mismas esperas máximas (5.80 y 2.38 min) y las mismas colas máximas.
- Supuestos: "5, 10 y 25" se toma como `T(5,10,25)`; normales sin truncar; primera llegada en el minuto 0; ProModel elige la unidad del recurso.
