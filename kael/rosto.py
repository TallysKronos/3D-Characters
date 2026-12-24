# orelhas do Kael e proporcoes do corpo. A forma da cabeca esta em kael/cranio.py; olhos, sobrancelhas e bocas vem de kael/medir_rosto.py
for ob in objs[1:]+[o for o in decs if o.name.startswith('Arte_Orelha')]:
    c = np.empty(len(ob.data.vertices)*3, 'f4'); ob.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3); q = estica(c); q[:, 0] = c[:, 0]*1.205; ob.data.vertices.foreach_set('co', q.ravel().astype('f4')); ob.data.update()
# ---------- proporcoes do corpo dele, aplicadas ao corpo comum, aos ossos e a roupa (px do corpo): ombros mais largos, peito plano, quadril estreito, pernas mais longas
def molda(p):
    x, y, f = p; a = abs(x); s = 1 if x > 0 else -1 if x < 0 else 0; k = sm((318-y)/25)*sm((90-a)/30); perto = sm((178-a)/12) if y > 420 else sm((140-a)/20)
    if y > 420: x *= 1+(I(y, [(420,1),(500,1.07),(545,1.09),(600,1.),(660,.91),(740,.87),(900,.90),(1010,.93),(1502,.95)])-1)*(1 if y > 700 else perto)
    x += s*14*sm((a-20)/90)*sm((520-y)/110); x += x*.13*k*(1-sm((a-45)/40)); f = f+(f+5.5)*.10*k*(1-sm((a-45)/40))
    if f > 0: f *= 1-.10*math.exp(-((y-412)/55)**2)*perto
    elif 560 < y < 860: f *= 1-.15*math.exp(-((y-705)/75)**2)
    return (x, y+58*min(1, max(0, (y-800)/520)), f)
