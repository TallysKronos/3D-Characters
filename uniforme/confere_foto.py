"""Confere os clipes de tirar foto em todos os arquivos: existem, encadeiam sem salto (espera > levar > mirar > clicar > mirar > baixar > espera) e tem a mesma duracao no tamer, na camera e na capa.
uso: python confere_foto.py [pasta_com_copias_antigas]   (com a pasta: tambem compara os clipes que ja existiam; nomes iguais aos de hoje, em animados/, leve/ e capa/)"""
import sys, os, glob, json, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); LE = f'{AQ}/../leve'; sys.path[:0] = [AQ, f'{LE}/acessorios']; import balanco as B
FO = ('foto_levar', 'foto_mirar', 'foto_clicar', 'foto_baixar')
def abre(f):
    G, b = B.abre(f); o = {}
    for a in G['animations']: o[a['name']] = ({(c['target']['node'], c['target']['path']): B.le(G, b, a['samplers'][c['sampler']]['output']) for c in a['channels']}, max(G['accessors'][s['input']]['max'][0] for s in a['samplers']), json.dumps(a.get('extras', {}), sort_keys=True))
    return o
def salto(a, b, fim, ini):                               # maior giro (graus) e maior passo (mm) entre o fim de um clipe e o comeco do outro
    g = p = 0.
    for k in a[0].keys() & b[0].keys():
        x, y = a[0][k][-1 if fim else 0].astype(float), b[0][k][0 if ini else -1].astype(float)
        if k[1] == 'rotation': g = max(g, np.degrees(2*np.arccos(min(1, abs(x@y/np.linalg.norm(x)/np.linalg.norm(y))))))
        elif k[1] == 'translation': p = max(p, np.linalg.norm(x-y)*1000)
    return g, p
def um(f, velho=None, dur=None):
    A = abre(f); nm = os.path.relpath(f, f'{AQ}/..').replace('\\', '/'); falta = [k for k in FO if k not in A]
    if falta: print('FALTA', nm, falta); return A
    e, l, m, c, b = (A[k] for k in ('espera',)+FO); s = [salto(*z) for z in ((e, l, False, True), (l, m, True, True), (m, m, True, True), (m, c, False, True), (c, m, True, True), (m, b, False, True), (b, e, True, True))]; r = f'{len(A)} clipes  salto {max(x for x, _ in s):.1f} graus {max(x for _, x in s):.1f} mm'
    if dur: r += '  duracao '+('ok' if all(abs(A[k][1]-dur[k][1]) < 1e-3 for k in FO) else 'DIFERENTE')
    if velho and os.path.exists(velho):
        V = abre(velho); mu = [k for k in V if k not in A or V[k][2] != A[k][2] or V[k][0].keys() != A[k][0].keys() or any(V[k][0][q].shape != A[k][0][q].shape or abs(V[k][0][q]-A[k][0][q]).max() > 1e-6 for q in V[k][0])]; r += f'  antigos {"iguais" if not mu else "MUDARAM "+str(mu)} ({len(V)})'
    print(nm, r); return A
if __name__ == '__main__':
    v = sys.argv[1] if len(sys.argv) > 1 else '-'
    for n in ('masculino', 'feminino', 'robusto', 'kael', 'kaela', 'bento', 'rubi'):
        u = os.path.exists(f'{AQ}/animados/{n}.glb'); base = f'{AQ}/animados/{n}.glb' if u else f'{LE}/animados/{n}_leve.glb'; T = um(base, f'{v}/{"animados" if u else "leve"}/{os.path.basename(base)}'); P = f'{AQ}/acessorios/{n}' if u else f'{LE}/acessorios/{n}'
        for p in ('camera_rastreador', 'capa_dobracula'): os.path.exists(f'{P}/{p}.glb') and um(f'{P}/{p}.glb', f'{v}/capa/{n}.glb' if 'capa' in p else None, T)
        for f in sorted(glob.glob(f'{AQ}/animados/{n}_chapeu.glb' if u else f'{LE}/animados/{n}_*.glb')+glob.glob(f'{AQ}/animados/fantasias/{n}_*.glb')):
            if f != base and not os.path.samefile(f, base): um(f, f'{v}/{"leve" if not u else "animados"}/{os.path.basename(f)}', T)
