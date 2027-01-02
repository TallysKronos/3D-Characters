"""Tabela dos 400 do caderno do Vigilia: python mapa_vigilia.py <Guia-3D-Opus.md> -> vigilia/MAPA.md"""
import os, re, sys, json
AQ = os.path.dirname(os.path.abspath(__file__)); C = {x['id']: x for x in json.load(open(f'{AQ}/catalogo.json', encoding='utf8'))}
MESMO = {k: v.split('+') for k, v in (x.split('=') for x in 'V004=fogo|V013=bau|V016=pocao|V025=tecido|V033=fornalha|V034=lingote|V042=machado-cobre|V043=picareta-cobre|V048=tonicorio|V054=barril|V056=prato-peixe|V061=poco|V064=isca|V069=barraca|V072=pergaminho|V073=forja|V081=lingote-ferro|V085=bau-grande|V091=voltrizLamina|V094=garraAlma|V099=hiporibaGuarda|V102=guardaAlma|V107=aracantoArco|V115=sino|V126=treinoAlma'.split('|'))}
PERTO = dict(x.split('=') for x in 'V002=machado|V003=picareta|V021=leito|V045=canteiro|V053=comedouro|V062=camaSoul|V080=vara|V087=paobrasa|V111=guizo|V120=selaViagem|V129=cozinha|V130=lanterna|V135=prato-caldo|V139=chaveVertedouro|V173=boneco|V191=prato-sopa|V228=deposito|V233=liga'.split('|'))
g, L = '', []
for l in open(sys.argv[1], encoding='utf8'):
    if l.startswith('## '): g = l[3:].split('•')[0].strip()
    m = re.match(r'\| (V\d{3}) \| (\d+) \| ([^|]+?) \|', l)
    if m: L.append((m[1], int(m[2]), m[3], g))
L.sort(); assert len(L) == 400 and len({x[0] for x in L}) == 400, len(L)
feito = {f[8:12].upper() for f in os.listdir(f'{AQ}/vigilia') if re.fullmatch(r'vigilia_v\d{3}\.glb', f)}; ref = lambda i: C[i].get('modelo') or ' + '.join(C[i]['pronto']); T = []
for i, n, o, gr in L:
    e, a = ('feito', f'vigilia/vigilia_{i.lower()}.glb') if i in feito else ('já existe', ref(MESMO[i][0])) if i in MESMO else ('adaptar', ref(PERTO[i])) if i in PERTO else ('fazer', ''); T.append((i, n, o, gr, e, a))
c = {e: sum(t[4] == e for t in T) for e in ('feito', 'já existe', 'adaptar', 'fazer')}
open(f'{AQ}/vigilia/MAPA.md', 'w', encoding='utf8').write('# Mapa do caderno do Vigília\n\nGerado por `mapa_vigilia.py`. **Já existe**: mesmo objeto, falta só conferir a silhueta do caderno e dar o nome novo. **Adaptar**: há um parecido que serve de partida.\n\n'+' · '.join(f'{k}: {v}' for k, v in c.items())+'\n\n| ID | Nv. | Objeto | Grupo | Situação | Modelo |\n|---|---|---|---|---|---|\n'+'\n'.join('| '+' | '.join(map(str, t)) + ' |' for t in T)+'\n'); print(c)
