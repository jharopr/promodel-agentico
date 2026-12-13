"""Resume la salida CSV de leer_rdb.ps1: mínimo, máximo y promedio entre réplicas.

Uso: python resumen.py datos.csv [--minutos 480]
Con --minutos, los campos en % (p. ej., % Idle) se convierten también a minutos.
"""
import argparse
import csv
import sys
from collections import defaultdict

p = argparse.ArgumentParser()
p.add_argument('csv')
p.add_argument('--minutos', type=float)
a = p.parse_args()

with open(a.csv, encoding='utf-8-sig') as f:
    filas = [r for r in csv.DictReader(f) if r.get('valor')]
if not filas:
    sys.exit('Sin datos')

grupos = defaultdict(dict)
for r in filas:
    grupos[(r['registro'], r['campo'])][int(r['replica'])] = float(r['valor'])

print('registro,campo,n,min,rep_min,max,rep_max,promedio,rep1' + (',min_min,max_min' if a.minutos else ''))
for (reg, campo), vals in grupos.items():
    rmin = min(vals, key=vals.get)
    rmax = max(vals, key=vals.get)
    prom = sum(vals.values()) / len(vals)
    linea = f'{reg},{campo},{len(vals)},{vals[rmin]:.4g},{rmin},{vals[rmax]:.4g},{rmax},{prom:.4g},{vals.get(1, "")}'
    if a.minutos and campo.startswith('%'):
        linea += f',{vals[rmin] * a.minutos / 100:.2f},{vals[rmax] * a.minutos / 100:.2f}'
    print(linea)
