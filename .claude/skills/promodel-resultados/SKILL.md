---
name: promodel-resultados
description: Leer las estadísticas nativas de una corrida de ProModel (.rdb) sin abrir el Output Viewer: % Idle de recursos, Maximum Contents de locaciones y demás campos por réplica, con mínimo, máximo y promedio entre réplicas. Usar al responder preguntas de ocio, utilización, colas o contenido, o al validar variables propias contra el reporte.
---

# Resultados de ProModel

ProModel guarda cada escenario en `<salida>/<modelo>.<escenario>.rdb`
(la carpeta de salida está en Simulación → Opciones). El lector COM `RDBDataServer` es de **32 bits**.

## Uso

```powershell
$ps32 = "$env:WINDIR\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"
& $ps32 -NoProfile -ExecutionPolicy Bypass -File .claude\skills\promodel-resultados\scripts\leer_rdb.ps1 `
  -Rdb ruta\modelo.Escenario.rdb -Campos '% Idle|Maximum Contents' | Out-File -Encoding utf8 $env:TEMP\rdb.csv
.\.venv\Scripts\python.exe .claude\skills\promodel-resultados\scripts\resumen.py $env:TEMP\rdb.csv --minutos 480
```

- `leer_rdb.ps1`: CSV `replica,tabla,registro,campo,valor`. Filtrar siempre con `-Tablas` y `-Campos`
  (regex) para no volcar todo el archivo: el volcado completo supera los 100 KB.
- `resumen.py`: una fila por registro y campo con `min, rep_min, max, rep_max, promedio, rep1`;
  con `--minutos` convierte los `%` a minutos.

## Tablas verificadas (ProModel 2026, Student)

| Tabla | Campos útiles |
|---|---|
| `LOCATIONS` | Total Entries, Average Minutes Per Entry, Average Contents, **Maximum Contents**, Current Contents, % Util |
| `LOCATION STATES BY PERCENTAGE (Multiple Capacity)` | % Empty, % Partially Occupied, % Full |
| `RESOURCES` | Units, Work Hours, Number Of Times Used, Average Minutes Per Usage, % Util |
| `RESOURCE STATES BY PERCENTAGE` | % In Use, **% Idle**, % Down |
| `FAILED ARRIVALS` | Total Failed |

`SelectData(1, replica, 1, tabla, campo, registro)`: el 2.º argumento es la réplica (verificado);
los métodos `TableName()`, `RecordName()`, `FieldName()` y `GetValue()` requieren paréntesis.

## Qué pregunta responde cada campo

- Ocio de un recurso: `% Idle × duración / 100`. Si el recurso tiene varias unidades, el reporte trae una fila por unidad.
- Cola máxima: `Maximum Contents` de la locación de cola (un lote combinado cuenta como 1).
- Espera máxima: **no** está en el reporte; requiere un atributo con `Clock()` y una variable (ver `promodel-estilo-curso`).
- "Mínimo y máximo con N réplicas": `min` y `max` del campo entre réplicas (columnas de `resumen.py`).
