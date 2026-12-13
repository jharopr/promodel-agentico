---
name: promodel-estilo-curso
description: Convenciones de modelado ProModel del curso de Simulación UNI-FIIS (Ing. Sotelo), tomadas de docs/ y de sus modelos Fichas1-10, Peaje y Factoria. Usar al resolver un ejercicio o práctica del curso para que el .mod, el layout y las respuestas sigan el estilo de clase y no tengan sobre-ingeniería.
---

# Estilo del curso

Fuente: `docs/UNI-Simulación-08-Modelado en Promodel.pdf` y `docs/Modelados/*.mod`.

## Estructura del modelo

- Cada estación tiene delante una **locación de cola** de capacidad `INFINITE` (`ColaCor`, `ColaMec`, `ColaG1`).
- Varios servidores idénticos se modelan como **un recurso con N unidades** (`Mecanico.1`, `Mecanico.2`),
  no como recursos separados con `Or`.
- En la operación de la estación se pide y libera el recurso: `Get Operador` / `Wait N(…)` / `Free Operador`.
- Lotes: `Combine n` (fichas, empacado). Unión con otra entidad: `Join 1 Caja` (requiere regla *If Join Request*).
  Separar una entidad: varios bloques de salida en el enrutamiento (Factoria).
- Destinos por probabilidad: regla *Probability* en el enrutamiento (0.95 / 0.05).
  Destinos por condición: atributo y `Route n` (Peaje).
- Distribuciones tal como aparecen en el enunciado: `E(8)`, `N(5,1)`, `U(8,1)` (U = media ± semiancho).
  Valores discretos con porcentajes → distribución de usuario (Fichas10). Sin flujos (*streams*) ni truncamiento.
  "a, b y c" sin porcentajes → `T(a,b,c)`, indicándolo como supuesto.
- Traslados: solo si el enunciado da un tiempo (`Move For U(1,0.5)`, `Move On Ruta`, `Move With … Then Free`).
  Sin tiempo de traslado, la velocidad de las entidades (150 ppm o 50 mpm por defecto) no influye.
- Contadores: variables globales (`TotDef = TotDef + 1`). Hora: `Clock(min)`, por ejemplo en la lógica de arribo.

## Layout (obligatorio)

- **Biblioteca gráfica `ProMod.glb`** (`C:\Program Files (x86)\ProModel Corporation\ProModel\9.3\Graphics\`), la misma que usa el profesor:
  se elige en Construir → Información General **antes** de asignar íconos. No usar `OFFICE.GLB` ni otras bibliotecas de 2011:
  sus íconos son de baja resolución y tienen tamaños base muy distintos. Si se cambia la biblioteca después, hay que volver a asignar todos los íconos.

- **Íconos del mismo tamaño** en todas las locaciones comparables: las colas iguales entre sí y las estaciones iguales entre sí.
  Las entidades también deben verse de un tamaño similar.
- **Nombre visible sobre cada locación** (herramienta "Aa"): el layout debe entenderse sin abrir tablas.
- **Contador de contenido** en cada locación (herramienta "00"), sobre todo en las colas: muestra en vivo cuántas entidades hay.
- **Rótulos de entrada y salida** por flujo (p. ej., "EntradaEnt", "EntradaSol", "SalidaSol" o "LLEGAN ENTREGAS", "EXIT").
- **Líneas de flujo**: crear los enrutamientos desde el layout para que se vean las líneas
  cola → estación → salida (Ver → Mostrar Rutas de Enrutamiento, id 3015).
- Ordenar de izquierda a derecha según el flujo, con un flujo por fila.

## Respuestas

- Ocio, utilización y colas: leerlos del reporte nativo (`promodel-resultados`), no de variables propias.
- Espera máxima: un atributo `A_T = Clock(min)` al llegar y una variable con el máximo al tomar el recurso.
  Tras `Combine`, el lote no conserva la hora de cada miembro: declarar qué espera se mide.
- Con N réplicas, reportar el mínimo y el máximo del estadístico entre réplicas.
