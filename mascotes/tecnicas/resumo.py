"""Mostra só o que falhou no último lote (relatorio.csv)."""
import csv, os
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'relatorio.csv'), encoding='utf8'), delimiter=';')); g = lambda x, c: float(x[c] or 0)
for c, lim in (('deslize', 3), ('tranco', 70), ('fundo_cm', 3), ('raio_m', 7)):
    v = sorted((x for x in r if abs(g(x, c)) > lim), key=lambda x: -abs(g(x, c))); print(f'{c} acima de {lim}: {len(v)} ·', ', '.join(f"{x['mon']} [{x['tipo']}] {x[c]}" for x in v[:24]))
