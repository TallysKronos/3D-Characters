"""O que cada base aceita, para consultar sem abrir o codigo: python lista.py            -> as bases
 python lista.py espada pote camisa   -> formas, areas da folha (com a dica do mapa), encaixes e parametros"""
import sys, inspect, importlib
sys.stdout.reconfigure(encoding='utf8')
from kit import *
def bases():
    import armas, objetos, natureza, coleta
    F = dict(espada=(armas.espada, 'lamina: reta larga folha fina curva chama serra gancho | guarda: cruz asa lua disco broto | pomo: gema bola disco garra'), escudo=(armas.escudo, 'redondo gota pipa brasao octo flor coracao folha'), arco=(armas.arco, 'simples recurvo lua quina'), cajado=(armas.cajado, 'lua sol folha chama coroa gancho asa joia'),
             pote=(objetos.pote, 'redondo alto cone facetado vaso barril saco balde tigela lampiao | tampa: rolha gema aberta chata no telhado'), bau=(objetos.bau, 'tampa: redonda alta chata'), caixa=(objetos.caixa, ''), placa=(objetos.placa, 'reta seta arco lasca brasao'), medalha=(objetos.medalha, ''), ferramenta=(objetos.ferramenta, 'machado picareta martelo pa enxada foice ancinho'), movel=(objetos.movel, 'mesa banco cadeira cama armario estante balcao'))
    for m in ('itens', 'cenario', 'natureza', 'coleta', 'masmorra', 'efeito', 'fazenda', 'marco', 'transporte'): F.update({k: v for k, v in importlib.import_module(m).BASES.items()})
    return F
def mostra(n, f, fs):
    mod = sys.modules[f.__module__]; C = next(c for k, c in vars(mod).items() if isinstance(c, type) and k.lower() == n); print(f'\n## {n}{inspect.signature(f)}\nformas: {fs or "uma so"}')
    for k, a in C.AREAS.items(): print(f'  area {k}: {a[4]} ({a[5]})'.replace('|', ' '))
    try: o = f('x', '#eeeeee #cccccc #999999 #777777'); E = getattr(o, 'E', {}); E and print('  encaixes o.E (metros):', ', '.join(f'{k} {tuple(round(float(x), 3) for x in np.ravel(v)[:3])}' for k, v in E.items()))
    except Exception as e: print('  (sem encaixes:', repr(e)[:60], ')')
if __name__ == '__main__':
    A = sys.argv[1:]; F = bases(); R = ('chapeu', 'rosto', 'costas', 'camisa', 'baixo', 'pes')
    if not A: print('bases:', *F, 'armadura roupa parceiro'); print('roupa, peca por peca:', *R)
    for n in A:
        if n == 'parceiro':
            import parceiro as Q; print('\n## parceiro', inspect.signature(Q.parceiro)); [print(f'{k}: {v}') for k, v in Q.FORMAS.items()]
            for k, a in Q.Parceiro.AREAS.items(): print(f'  area {k}: {a[4]} ({a[5]})'.replace('|', ' '))
            print('  encaixes de o.em:', '; '.join(f'{k} ({v})' for k, v in Q.ENCAIXES.items()))
        elif n in F: mostra(n, *F[n])
        elif n in (*R, 'roupa', 'armadura'):
            import armadura, vestuario as V; C = armadura.Armadura if n == 'armadura' else V.Roupa; print(f'\n## {n}'); [print(f'{q}: {V.FORMAS[q][1]}') for q in (R if n == 'roupa' else [n] if n in R else [])]; n == 'armadura' and print(inspect.signature(armadura.armadura))
            for k, a in C.AREAS.items(): print(f'  area {k}: {a[4]} ({a[5]})'.replace('|', ' '))
        else: print('nao existe:', n)
