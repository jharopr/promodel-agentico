---
name: promodel-ui
description: Controlar la interfaz de ProModel (versión Student, en español) desde Python en Windows: ejecutar comandos de menú, abrir tablas, pegar lógica, correr la simulación y cerrar diálogos. Usar cuando haya que construir, editar, guardar o correr un modelo .mod abierto en ProModel.
---

# Control de la interfaz de ProModel

La edición Student no ofrece COM para construir modelos: todo se hace por la interfaz.
No hay que adivinar métodos COM a partir del nombre de un componente.

## Requisitos

- Python del `.venv` del repositorio con `pywin32`, `pywinauto` y `Pillow`.
- Una ventana de ProModel (clase `pmWClass`) que coincida con `PROMODEL_TITULO` (vacío = todas);
  `pmui` falla y lista los títulos si no coincide exactamente una.

## Scripts

- `scripts/pmui.py`: importar con `sys.path.insert(0, '.claude/skills/promodel-ui/scripts')`.
  - `state()`: lista ventanas y controles visibles (diagnóstico breve).
  - `capture(path=None)`: captura la ventana en PNG (por defecto en %TEMP%) para revisar el layout.
  - `command(id)`: envía un comando de menú (tabla abajo).
  - `setcell(table, i, valor)`, `logic(texto)`, `modal_logic(titulo, texto)`: escriben celdas y lógica.
    `paste_editor` vuelve a copiar el texto y falla si no coincide con el original.
  - `save_dialog(titulo, ruta)`: completa un diálogo Guardar.
- `scripts/run_sim.py [--guardar]`: corre el modelo y cierra "Simulación Completa" con **No**.
  Imprime `OK`, `DIALOGO …` (p. ej., error de compilación) o `TIMEOUT`.

## Comandos de menú (WM_COMMAND)

| Acción | Id | Acción | Id |
|---|---|---|---|
| Guardar | 4300 | Locaciones | 1180 |
| Guardar como | 4410 | Entidades | 1080 |
| Ver texto del modelo | 4500 | Recursos | 1006 |
| Correr (F10) | 1701 | Procesos | 1190 |
| Guardar y correr | 7000 | Arribos | 1090 |
| Opciones de simulación | 1700 | Atributos | 1110 |
| Ver estadísticas | 2500 | Variables | 1100 |
| Zoom para ajustar layout | 10110 | Arreglos | 1113 |
| Información general | 1185 | Archivos externos | 1182 |
| Distribución de usuario | 1123 | Redes de ruta | 1165 |
| Gráficas de Fondo | 1160 | Mostrar Rutas de Enrutamiento | 3015 |

Si un id no responde, listar el menú real con `win32gui.GetMenu(pmui.MAIN)` y volver a mapearlo.

## Layout (editor de Locaciones, id 1180)

Usa el mouse real: pedir al usuario que no toque ProModel mientras dura y no guardar si el estado es dudoso.

- Varias ventanas de ProModel: fijar `PROMODEL_TITULO=<texto del título>` antes de importar `pmui`.
- Mover un ícono: arrastrarlo en el layout (press → move por pasos → release).
- Líneas de flujo: Ver → Mostrar Rutas de Enrutamiento (3015). Solo se dibujan entre locaciones con gráfico.
- Cambiar el ícono de una locación: seleccionarla, **desmarcar "Nuevo"**, elegir el ícono de la biblioteca
  y hacer clic en el layout (se **agrega** un gráfico a la locación); luego seleccionar el gráfico viejo y presionar Supr.
- Las miniaturas de la biblioteca engañan: recortar y ampliar la captura antes de elegir (`PIL.Image.resize`).
- Cambiar el tamaño: arrastrar el tirador exacto de la esquina (localizar sus píxeles en la captura);
  si se hace clic un píxel fuera, el gráfico se mueve en vez de cambiar de tamaño.
- "Aa" en el panel de gráficos agrega el nombre de la locación como texto.
- Si aparece "Gráficas de Fondo" en lugar de "Locaciones", el editor cambió de modo: detenerse y revisar.

## Receta verificada para construir un modelo (ProModel 9.3 Student, 1920×1080)

1. **Nuevo** (4100): si pregunta "¿Guardar Modelo Actual?", responder No (id 7). En "Información General":
   título (Edit 33), Minutos (radio 125), biblioteca (Edit 146, por defecto `PROMOD.GLB`), OK (1). Guardar como (4410) de inmediato.
2. **Locaciones** (1180), con "Nuevo" marcado: clic en el ícono de la biblioteca y luego clic en el layout (crea la locación).
   Renombrar y fijar la capacidad en la tabla: los edits son Nombre(0), Cap(1), Unidades(2).
   Con "Nuevo" desmarcado y la locación seleccionada: "Aa" + clic agrega el nombre; "00" + clic agrega el contador.
3. **Entidades** (1080) y **Recursos** (1006): un clic en el ícono de la biblioteca crea el registro. En Recursos: Nombre(0), Unidades(1);
   "Agregar" bajo "Posición Layout" + clic en el layout muestra el recurso.
   - **Red de rutas** (1165). Para iniciar un tramo en un nodo existente, hacer clic sobre él.
     Cada clic izquierdo agrega un quiebre y el clic derecho crea el nodo final.
     En "Interfaces...", hacer clic primero en el nodo y luego en el ícono de la locación.
   - **Recursos** (1006). En "Especif.", elegir la red (combo 900) y el nodo de origen o *home* (combo 920).
     Para un tiempo muerto, pulsar "TMs..." y enviar `{DOWN}{ENTER}` para abrir "Reloj".
     Completar Frecuencia, Primera Vez, Prioridad y Lógica (botón 386).
4. **Atributos** (1110, botón Tipo 381) y **Variables** (1100, botón Tipo 382): escribir el nombre, pulsar el botón Tipo y teclear `r` para Real.
   La celda Tipo se actualiza al volver a seleccionar la fila. Para cada fila nueva, usar Editar → Agregar (6).
5. **Arribos** (1090): Entidad(0), Locación(1), Cantidad(2), Ocurrencias(3), Frecuencia(4); lógica con el botón 386 + `pmui.logic()`.
6. **Procesos** (1190): tablas `Proceso` y `Enrutamiento…`; operación con el botón 382 + `pmui.logic()`; en la ruta: Salida(0), Destino(1), Regla(2)=`FIRST 1`.
   Para añadir filas, usar Editar → Agregar (6). Eliminar es 4.
   En "Regla de Ruta", marcar "Iniciar Nuevo Bloque" (120) en la primera fila de cada bloque adicional.
   Para destinos probabilísticos, elegir "Probabilidad" (110) y escribir el valor en Edit 111.
7. **Opciones** (1700): carpeta de resultados (Edit 155), horas (503), réplicas (145), deshabilitar animación (132), Aceptar.
8. **Textos de fondo y líneas** (1160). Elegir "A" y hacer clic en el layout para abrir "Opciones de Texto"
   (Edit 120, Centro 124, Aceptar 1). Con la herramienta línea, hacer clic en el inicio y **doble clic** en el final.
   En esta resolución, usar (24,147) para "A" y (24,175) para línea solo como referencia.
9. `run_sim.py`, después `promodel-resultados`. Para documentar, capturar el layout con `pmui.capture(window=Layout)`.

## Trampas verificadas

- "Guardar como" restablece la carpeta de resultados. Volver a fijarla en Opciones (1700, Edit 155) antes de correr.
- Al reabrir el editor, "Nuevo" vuelve a quedar marcado. Desmarcarlo antes de editar una locación existente.
- El panel de gráficos puede desplazarse. Recalcular los clics a partir del rectángulo actual del panel (clase `LGD`).
- Las flechas de ruta no siguen a las locaciones movidas. Borrar y recrear las rutas afectadas.
- En la red, el clic izquierdo crea un quiebre. Para terminar en un nodo, usar el derecho.
- En Procesos, añadir una fila no inicia otro bloque. Configurarlo en "Regla de Ruta" (paso 6).
- Los menús emergentes se cierran al cambiar el foco. Enviar las teclas sin reenfocar la ventana.
  En Recursos, enviar `{DOWN}{ENTER}` inmediatamente después de pulsar "TMs..." para elegir "Reloj".
- Una variable con "Icono" en "Sí" aparece como contador en el layout.
- Nunca borrar el último gráfico de una locación. Agregar primero el reemplazo.

## Reglas

- Antes de escribir una celda, verificar la tabla con `state()`; no hacer clic a ciegas.
- Un diálogo modal bloquea `button()`: cerrarlo primero.
- Para leer la lógica de un `.mod` sin la interfaz: extraer las cadenas ASCII del binario (≥ 3 caracteres).
- Los resultados se leen con la skill `promodel-resultados`, no con capturas de pantalla.
