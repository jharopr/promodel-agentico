# Alcance del trabajo

- Limitar los cambios de archivos y las operaciones Git a este repositorio: la carpeta que contiene este archivo y sus descendientes.
- No modificar el repositorio padre `Proyectos`, otros proyectos, configuraciones globales ni el registro de Windows sin una solicitud explícita del usuario.
- Antes de preparar cambios o crear commits, comprobar con `git rev-parse --show-toplevel` que la raíz es esta carpeta. Usar rutas explícitas al preparar archivos.
- Instalar dependencias de Python en `.venv` dentro de este repositorio; no instalarlas globalmente.
- Si el trabajo necesita escribir fuera del repositorio o controlar ProModel de forma que modifique archivos externos, explicar la necesidad y obtener autorización antes de hacerlo.

# Objetivo

Automatizar el modelado en ProModel desde Python y preparar una Skill para Claude y Codex: crear locaciones, entidades y procesos, guardar un `.mod` auténtico, ejecutar la simulación y validar resultados.

En ProModel Student (9.3) el modelo se construye mediante la interfaz gráfica (`pywinauto`); no se usa COM para construir. Los resultados se leen con el componente COM de 32 bits `RDBDataServer`. No asumir métodos COM por el nombre del componente.

# Skills

Leer la skill que corresponda antes de trabajar. Están en `.claude/skills/` y Claude Code las carga solo; Codex y otros agentes deben leer el `SKILL.md` directamente.

| Skill | Cuándo |
| --- | --- |
| `.claude/skills/promodel-modelar-caso/SKILL.md` | Resolver un caso de principio a fin (empezar aquí) |
| `.claude/skills/promodel-estilo-curso/SKILL.md` | Convenciones del curso y del layout |
| `.claude/skills/promodel-ui/SKILL.md` | Construir, editar y correr el modelo en la interfaz |
| `.claude/skills/promodel-resultados/SKILL.md` | Leer resultados del `.rdb` |

- Enunciados en `ejemplos/`; soluciones (`.mod`, `.md`, layout y resúmenes CSV) en `soluciones/`.
- La automatización mueve el mouse real: pedir al usuario que no toque ProModel mientras dura.
