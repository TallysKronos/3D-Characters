# trecho executado dentro do leve/animar.py (mesmas funcoes e medidas): corrida que repete, com os pes plantados e fase de voo. Hoje so os guardas de rota usam este arquivo; os tamers usam locomocao.py.
TC, DC, SC = 20, .36, (.84 if not GORDO else .68)       # quadros por ciclo, parte do ciclo com o pe no chao, quanto o pe recua apoiado (em pernas)
def pe_correndo(p):
    ini = -.42*SC
    def chao(u): g = -6*(1-smooth(u/.2)) if u < .2 else 48*smooth((u-.42)/.58) if u > .42 else 0.; piv = CALC if g < 0 else BOLA; return v3(0, 0, (ini+SC*u)*LP)+piv-rx(-g)@piv, g
    if p < DC: return chao(p/DC)
    w = (p-DC)/(1-DC); a, b = chao(1.)[0], chao(0.)[0]; vt = SC*LP/DC*(1-DC); h = (2*w**3-3*w*w+1, w**3-2*w*w+w, -2*w**3+3*w*w, w**3-w*w); z = h[0]*a+h[1]*v3(0, .30*LP, vt*.55)+h[2]*b+h[3]*v3(0, -.10*LP, vt*.8); z[1] += (.23 if not GORDO else .17)*LP*math.sin(math.pi*w**.82)**2
    g = 48+30*math.sin(math.pi*min(1, w/.56)/1.) if w < .28 else (48+30*math.sin(math.pi*.5))*(1-smooth((w-.28)/.62))-6*smooth((w-.28)/.62); return z, g
def correr(baixa=0.):
    o = []; J = 1. if not GORDO else .75
    for i in range(TC+1):
        f = (i % TC)/TC; ap = cs_(f-DC/2); q = P(N, quad=(-.012*ap, -.075-baixa-.034*cs_(2*(f-DC/2-.02)), -.01), rq=(-9*J*cs_(f), 9, 2.5*ap), tr=(19*J*cs_(f), 9+1.5*cs_(2*(f-.25)), -3.5*ap), cab=(1.5*cs_(f), 4+1.5*cs_(2*(f-.30)), .8*ap), face=dict(browDownLeft=.25, browDownRight=.25, jawOpen=.16, mouthSmileLeft=.35, mouthSmileRight=.35))
        for k, d, s in (('e', 0., -1), ('d', .5, 1)):
            z, g = pe_correndo((f+d) % 1); q['pe_'+k] = tuple(z/LP-v3(s*(.030 if not GORDO else 0), 0, 0)); q['rp_'+k] = (-s*3, g, 0); q['jo_'+k] = (s*.10, .2, -1); a = -cs_(f+d-.04); t = rad(-8+(42 if a > 0 else 46)*J*a); c = rad(88+10*a); u = v3(0, -math.cos(t), -math.sin(t)); fo = v3(-s*(.30+.14*a), -math.cos(t+c), -math.sin(t+c)); fo = un(fo)
            q['mp_'+k] = tuple(v3(s*(KS+.05), 0, 0)+.52*u+.48*fo); q['md_'+k] = tuple(fo); q['mn_'+k] = tuple(un(v3(-s, -.15, 0))); q['co_'+k] = (s*.45, -.7, 1); q['dedos_'+k] = 58.
        o.append(q)
    return np.arange(TC+1)/FPS, o
BC = next((b for b in np.arange(0, .13, .006) if solta_pe(correr(b)[1]) < .004), .13); CORR = correr(BC)
for i, q in enumerate(CORR[1]):
    for _ in range(2):
        V = pele(*resolve(q)[:2])
        for l, k, d in (('left', 'e', 0.), ('right', 'd', .5)):
            y = V[de(l+'Foot', l+'Toes')][:, 1].min(); p = q['pe_'+k]; ap = ((i/TC+d) % 1) < DC
            if ap or y < .004: q['pe_'+k] = (p[0], p[1]-(y if ap else y-.004)/LP, p[2])
VC = SC*LP/(DC*TC/FPS); CLIPES['correr'] = (CORR, dict(repete=True, velocidade=round(float(VC), 3), pisa=dict(esquerdo=0., direito=round(TC/FPS/2, 3)))); print('correr: baixa %.3f  velocidade %.2f m/s  pe fora do lugar %.1f mm' % (BC, VC, 1000*solta_pe(CORR[1])))
