"""Ejecuta la simulación del modelo abierto en ProModel y cierra el diálogo final.

Uso: python run_sim.py [--guardar] [--timeout 300]
Imprime una sola línea: OK <segundos> | DIALOGO <título> <textos> | TIMEOUT.
"""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import pmui  # noqa: E402
import win32con  # noqa: E402
import win32gui  # noqa: E402
from pywinauto import Desktop  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument('--guardar', action='store_true', help='Guardar & Correr (7000) en vez de Correr (1701)')
p.add_argument('--timeout', type=float, default=300)
a = p.parse_args()

pmui.command(7000 if a.guardar else 1701)
t0 = time.time()
while time.time() - t0 < a.timeout:
    for w in Desktop(backend='win32').windows(process=pmui.app.process):
        if not (w.is_visible() and w.class_name() == '#32770'):
            continue
        textos = [c.window_text() for c in w.children() if c.is_visible() and c.window_text()]
        if w.window_text().startswith('Simulaci') and 'Completa' in w.window_text():
            no = [c for c in w.children() if c.window_text() == '&No'][0]
            win32gui.PostMessage(w.handle, win32con.WM_COMMAND, no.control_id(), no.handle)
            print(f'OK {time.time() - t0:.1f}s')
            sys.exit(0)
        # Error de compilación u otro aviso: se informa y no se toca.
        print('DIALOGO', repr(w.window_text()), textos)
        sys.exit(2)
    time.sleep(0.5)
print('TIMEOUT')
sys.exit(1)
