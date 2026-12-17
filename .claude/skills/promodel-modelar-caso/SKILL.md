---
name: promodel-modelar-caso
description: Flujo completo para resolver un caso de simulación en ProModel desde un enunciado (.md o PDF) hasta un .mod validado y una solución escrita en soluciones/. Usar cuando el usuario pida modelar, resolver o corregir un ejercicio de ProModel.
---

# Resolver un caso en ProModel

Skills relacionadas: `promodel-estilo-curso` (cómo modelar), `promodel-ui` (cómo construir y correr),
`promodel-resultados` (cómo leer resultados) y `promodel-word` (cómo generar el informe).

## Pasos

1. **Leer el enunciado** y listar las preguntas (a, b, c…) junto con el estadístico que responde cada una.
2. **Supuestos**: escribir en `soluciones/<caso>.md` las distribuciones, las condiciones iniciales y las interpretaciones ambiguas.
3. **Tabla del modelo**: locaciones (cola y estación), entidades, recursos (con sus unidades), arribos, procesos y variables.
4. **Construir** con `promodel-ui` en el modelo abierto y guardar en `soluciones/<caso>.mod`.
   Aplicar las reglas de layout de `promodel-estilo-curso`: íconos del mismo tamaño, nombres visibles y líneas de flujo.
   Revisar con `pmui.capture()`.
5. **Correr** con `run_sim.py`. Si devuelve `DIALOGO`, es un error de compilación: leerlo, corregir y repetir.
6. **Validar**:
   - conservación: llegadas = atendidos + en cola + en servicio;
   - cada variable propia comparada con el campo nativo del `.rdb` (p. ej., ocio = % Idle × duración);
   - orden de magnitud con un cálculo a mano (utilización ≈ λ·E[S] / servidores).
7. **Responder** en `soluciones/<caso>.md` con una tabla por inciso: una réplica (réplica 1) y N réplicas (mínimo y máximo).
   Escribir también los supuestos que cambian el número.
8. **Generar el Word con `promodel-word`** a partir de la solución validada y las capturas del modelo.
   Guardar el informe en `soluciones/<caso>.docx`.

## Trampas conocidas

- `Group` y `Combine` no conservan los atributos de cada miembro: una hora de llegada guardada en un atributo se pierde.
  Para medir desde el primer miembro, guardar las horas en un arreglo indexado por número de llegada.
- `ResQty(Recurso)` devuelve las unidades de ese recurso que tiene la entidad actual (verificado contra % Idle).
- Las corridas sobrescriben el `.rdb` y los archivos externos; copiar los resultados antes de cambiar el modelo.
- Las duraciones de `N()` pueden ser negativas; con medias grandes respecto del desvío es despreciable,
  y el curso no las trunca.
- La edición Student limita el tamaño del modelo y no permite construirlo por COM: usar la interfaz.
- No leer el `.rdb` completo en el contexto: filtrar campos.
