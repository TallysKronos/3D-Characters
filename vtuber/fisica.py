"""Previa da fisica do VRM no Blender: le os spring bones do arquivo e simula com a mesma conta do UniVRM 0.x (verlet, 60 passos por segundo).
uso: blender -b --factory-startup --python vtuber/fisica.py -- copia.glb pasta_temp medir
     blender -b --factory-startup --python vtuber/fisica.py -- copia.glb pasta_temp quadros INI FIM ANGULO [so,estes,quadros]   (30 qps; grava f0000.png...)
A variavel FISICA (json) troca parametros sem exportar de novo: {"franja": {"stiffiness": 0.3}}"""
import bpy, sys, os, math, json, struct
from mathutils import Matrix, Vector, Quaternion
ARG = sys.argv[sys.argv.index('--')+1:]; ARQ, PASTA, MODO = ARG[:3]
aqui = os.path.dirname(os.path.abspath(__file__)); fonte = open(os.path.join(aqui, 'poses.py'), encoding='utf-8').read()
sys.argv = ['x', '--', ARQ, PASTA, 'x.png']; exec(fonte[:fonte.index('POSES = [')])           # mesma cena, materiais, luz e camera da prova de poses
b_ = open(ARQ, 'rb').read(); G = json.loads(b_[20:20+struct.unpack('<I', b_[12:16])[0]]); NOS = G['nodes']; SEC = G['extensions']['VRM']['secondaryAnimation']
for k, v in json.loads(os.environ.get('FISICA', '{}')).items(): [m.update(v) for m in SEC['boneGroups'] if m['comment'] == k]
OSSO = {b.name: b for b in arm.data.bones}; CAB = {n: b.head_local.copy() for n, b in OSSO.items()}; PAI = {n: b.parent.name if b.parent else None for n, b in OSSO.items()}
FILHOS = {n: [c.name for c in b.children] for n, b in OSSO.items()}; ORD = []; pilha = [n for n in OSSO if PAI[n] is None]
while pilha: n = pilha.pop(0); ORD.append(n); pilha += FILHOS[n]
# ---------- movimento de teste: vira, acena com a cabeca, inclina, balanca o corpo e da um pulinho
def curva(t, K):
    for (a, x), (b, y) in zip(K, K[1:]):
        if a <= t <= b: u = (t-a)/(b-a); return x+(y-x)*u*u*(3-2*u)
    return K[-1][1]
DUR = 9.
def movimento(t):
    yaw = curva(t, [(0,0),(.5,0),(.85,32),(1.4,32),(1.9,-32),(2.4,-32),(2.75,0)]); nod = curva(t, [(0,0),(3.2,0),(3.45,14),(3.75,-6),(4.05,12),(4.35,0)]); inc = curva(t, [(0,0),(4.8,0),(5.15,16),(5.6,16),(6.1,-16),(6.5,0)])
    corpo = curva(t, [(0,0),(6.7,0),(7.0,7),(7.4,-7),(7.7,0)]); pulo = curva(t, [(0,0),(7.9,0),(8.0,-.025),(8.17,.05),(8.34,0)]); resp = .6*math.sin(t*2*math.pi/3.6)
    P = {**baixo(62+corpo*.4), **omb(8+resp), **mao(14), 'spine': R('Y', corpo)@R('X', resp), 'chest': R('Y', corpo*.6), 'neck': R('Z', yaw*.35)@R('X', nod*.35)@R('Y', inc*.35), 'head': R('Z', yaw*.65)@R('X', nod*.65)@R('Y', inc*.65)}
    return {D[k.lower()]: v.to_quaternion() for k, v in P.items()}, Vector((corpo*.004, 0, pulo))
# ---------- spring bones: as mesmas contas do UniVRM
COL = [[(NOS[g_['node']]['name'], Vector((c_['offset']['x'], c_['offset']['z'], c_['offset']['y'])), c_['radius']) for c_ in g_['colliders']] for g_ in SEC['colliderGroups']]
JUN = {}
for m in SEC['boneGroups']:
    for r_ in m['bones']:
        fila = [NOS[r_]['name']]
        while fila:
            n = fila.pop(0); f = FILHOS[n]; ponta = CAB[f[0]] if f else CAB[n]+(CAB[n]-CAB[PAI[n]]).normalized()*.07
            gd = m['gravityDir']; JUN[n] = dict(g=m['comment'], raiz=NOS[r_]['name'], s=m['stiffiness'], grav=Vector((gd['x'], -gd['z'], gd['y']))*m['gravityPower'], drag=m['dragForce'], raio=m['hitRadius'], col=[c for q in m['colliderGroups'] for c in COL[q]], eixo=(ponta-CAB[n]).normalized(), L=(ponta-CAB[n]).length); fila += f
def quadro(t, est, dt):
    P, desl = movimento(t); rot, pos, loc = {}, {}, {}
    for n in ORD:
        p = PAI[n]; rp = rot[p] if p else Quaternion(); pos[n] = pos[p]+rp@(CAB[n]-CAB[p]) if p else CAB[n]+(desl if n == D['hips'] else Vector()); j = JUN.get(n)
        if not j: loc[n] = P.get(n, Quaternion()); rot[n] = rp@loc[n]; continue
        alvo = rp@j['eixo']; a = est.get(n)
        if a is None: a = est[n] = [pos[n]+alvo*j['L']]*2
        atual, ant = a; prox = atual+(atual-ant)*(1-j['drag'])+alvo*(j['s']*dt)+j['grav']*dt; prox = pos[n]+(prox-pos[n]).normalized()*j['L']
        for o, off, r in j['col']:
            c = pos[o]+rot[o]@off; r += j['raio']
            if (prox-c).length <= r: prox = pos[n]+(c+(prox-c).normalized()*r-pos[n]).normalized()*j['L']
        est[n] = [prox, atual]; q = alvo.rotation_difference(prox-pos[n]); rot[n] = q@rp; loc[n] = rp.inverted()@rot[n]
    return rot, pos, loc, desl
def simula(ate, a_cada=None):
    est = {}; dt = 1/60; [quadro(0, est, dt) for _ in range(90)]
    for i in range(int(round(ate*60))+1):
        e = quadro(i*dt, est, dt)
        if a_cada: a_cada(i, *e)
    return e
if MODO == 'medir':           # desvio de cada cadeia em relacao ao cabelo rigido, em graus
    S_ = {}
    def anota(i, rot, pos, loc, desl):
        for n, j in JUN.items():
            if n == j['raiz']:
                ponta = n
                while FILHOS[ponta]: ponta = FILHOS[ponta][0]
                p = PAI[n]; v = rot[p].inverted()@(pos[ponta]-pos[n]); S_.setdefault((j['g'], n), []).append(math.degrees(v.angle(CAB[ponta]-CAB[n])))
    simula(DUR, anota); gr = {}
    for (g_, n), v in S_.items(): gr.setdefault(g_, []).append((n, v))
    for g_, l in gr.items():
        parado = [v[0] for _, v in l]; mx = [max(v) for _, v in l]; tr = [sum(abs(v[i]-2*v[i-1]+v[i-2]) for i in range(2, len(v)))/len(v) for _, v in l]
        print('Q %-15s repouso %5.1f  maximo medio %5.1f (%.1f a %.1f)  tremor %.3f  comprimento %.3f' % (g_, sum(parado)/len(l), sum(mx)/len(l), min(mx), max(mx), sum(tr)/len(l), sum(j['L'] for j in JUN.values() if j['g'] == g_)/sum(j['g'] == g_ for j in JUN.values())))
else:
    ini, fim, ang = int(ARG[3]), int(ARG[4]), float(ARG[5]); S.render.resolution_x, S.render.resolution_y = 560, 640; S.eevee.taa_render_samples = 8; c.data.ortho_scale = .66; p_ = p; p_.location = (0, 0, 1.36); p_.rotation_euler = (0, 0, math.radians(ang)); os.makedirs(PASTA, exist_ok=True); SO = {int(q) for q in ARG[6].split(',')} if len(ARG) > 6 else None
    def grava(i, rot, pos, loc, desl):
        if i % 2 or not ini <= i//2 <= fim or SO and i//2 not in SO: return
        for n, q in loc.items():
            b = arm.pose.bones[n]; m = b.bone.matrix_local.to_3x3(); mt = (m.inverted()@q.to_matrix()@m).to_4x4(); mt.translation = m.inverted()@desl if n == D['hips'] else Vector(); b.matrix_basis = mt
        bpy.context.view_layer.update(); S.render.filepath = os.path.join(PASTA, 'f%04d.png' % (i//2)); bpy.ops.render.render(write_still=True)
    simula(fim/30, grava); print('Q quadros', ini, fim)
