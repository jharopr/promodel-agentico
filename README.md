# ProModel agéntico

Resolver casos de simulación en **ProModel** con un agente de IA (Claude Code o Codex): a partir del enunciado,
el agente construye el modelo en la interfaz de ProModel, lo guarda como un `.mod` auténtico, ejecuta la simulación,
lee los resultados nativos y escribe la solución.

Ejemplo resuelto: [Archivo de la Nación](soluciones/archivo_de_la_nacion_curso.md), con su
[modelo](soluciones/archivo_de_la_nacion_curso.mod) y su [layout](soluciones/archivo_de_la_nacion_curso_layout.png).

![Layout del modelo](soluciones/archivo_de_la_nacion_curso_layout.png)

## Cómo funciona

ProModel Student no permite construir modelos por COM, así que el agente **opera la interfaz gráfica** como lo haría una persona:

```
enunciado (.md)
   │  skill promodel-modelar-caso: supuestos y tabla del modelo
   ▼
ProModel abierto ──► promodel-ui (pywinauto): locaciones, entidades, recursos, arribos, procesos, layout
   │                  run_sim.py: corre N réplicas y cierra el diálogo final
   ▼
.rdb de resultados ──► promodel-resultados (COM RDBDataServer, 32 bits): % Idle, Maximum Contents, variables
   ▼
soluciones/<caso>.md + .mod + layout.png + resumen CSV
```

Las cuatro skills en [`.claude/skills/`](.claude/skills) guardan el conocimiento que hace falta para no tener que redescubrirlo en cada caso:

| Skill | Qué contiene |
| --- | --- |
| [`promodel-modelar-caso`](.claude/skills/promodel-modelar-caso/SKILL.md) | Pasos para ir del enunciado a la solución validada y errores conocidos |
| [`promodel-estilo-curso`](.claude/skills/promodel-estilo-curso/SKILL.md) | Convenciones del curso (UNI-FIIS) y reglas de layout: biblioteca `PROMOD.GLB`, íconos uniformes, nombres, contadores, líneas de flujo |
| [`promodel-ui`](.claude/skills/promodel-ui/SKILL.md) | Ids de menú, receta de construcción verificada, `pmui.py` y `run_sim.py` |
| [`promodel-resultados`](.claude/skills/promodel-resultados/SKILL.md) | `leer_rdb.ps1` y `resumen.py`: estadísticas por réplica, con mínimo y máximo |

## Requisitos

- Windows 10/11 con **ProModel 9.3** (la edición Student sirve) instalado en
  `C:\Program Files (x86)\ProModel Corporation\ProModel\9.3`.
- Pantalla de **1920×1080 con escala al 100 %**: algunas coordenadas de la receta (herramientas del layout) dependen de ella.
- **Python 3.12** (64 bits sirve; los resultados se leen con el PowerShell de 32 bits de Windows).
- [Claude Code](https://claude.com/claude-code) o Codex.

## Instalación

```powershell
git clone https://github.com/jharopr/promodel-agentico.git
cd promodel-agentico
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Comprobar que el lector de resultados funciona (debe imprimir `True`):

```powershell
& "$env:WINDIR\SysWOW64\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -Command "(New-Object -ComObject RDBDataServer) -ne `$null"
```

## Uso

1. Abrir ProModel (con un modelo nuevo o el que se quiera corregir).
2. Escribir el enunciado en `ejemplos/<caso>.md`.
3. Abrir el agente en la carpeta del repositorio y pedirle, por ejemplo:
   > Resuelve el caso `ejemplos/<caso>.md` en ProModel al estilo del curso y deja la solución en `soluciones/`.
4. **No tocar el mouse ni ProModel mientras el agente construye**: la automatización usa el mouse real.
5. Revisar `soluciones/<caso>.md` (supuestos, respuestas por inciso y validaciones) y abrir el `.mod` en ProModel.

Claude Code carga las skills de `.claude/skills/` y las instrucciones de `CLAUDE.md` → `AGENTS.md`.
Codex lee `AGENTS.md`, que indica qué `SKILL.md` leer en cada paso.

### Usar los scripts sin agente

```powershell
# Correr el modelo abierto (si hay varias ventanas de ProModel, elegir una por su título)
$env:PROMODEL_TITULO = 'archivo_de_la_nacion_curso'
.\.venv\Scripts\python.exe .claude\skills\promodel-ui\scripts\run_sim.py

# Leer resultados y resumir N réplicas
& "$env:WINDIR\SysWOW64\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass `
  -File .claude\skills\promodel-resultados\scripts\leer_rdb.ps1 `
  -Rdb soluciones\resultados_curso\archivo_de_la_nacion_curso.Baseline.rdb `
  -Campos '% Idle|Maximum Contents|Maximum Value' | Out-File -Encoding utf8 $env:TEMP\rdb.csv
.\.venv\Scripts\python.exe .claude\skills\promodel-resultados\scripts\resumen.py $env:TEMP\rdb.csv --minutos 480
```

## Estructura

```
.claude/skills/   skills y scripts (pmui.py, run_sim.py, leer_rdb.ps1, resumen.py)
ejemplos/         enunciados de casos
soluciones/       .mod, solución escrita, layout y resúmenes CSV (las salidas crudas .rdb/.rdt se ignoran)
docs/             material de referencia del curso (no incluido en Git)
AGENTS.md         instrucciones para agentes; CLAUDE.md las importa
```

## Limitaciones

- La edición Student limita el tamaño del modelo y muestra la marca "Student Version".
- La construcción depende de coordenadas de pantalla y de la interfaz en español; con otra resolución o idioma hay que ajustar la receta de `promodel-ui`.
- Los resultados cambian con las semillas: los números solo coinciden con los de otra persona si el modelo y los flujos aleatorios son los mismos.
