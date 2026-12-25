# orelhas do Bento e proporcoes do corpo. A forma da cabeca esta em bento/cranio.py; olhos, sobrancelhas e bocas vem de bento/medir_rosto.py
for ob in objs[1:]+[o for o in decs if o.name.startswith('Arte_Orelha')]:
    c = np.empty(len(ob.data.vertices)*3, 'f4'); ob.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3); q = estica(c); q[:, 0] = c[:, 0]*1.215; ob.data.vertices.foreach_set('co', q.ravel().astype('f4')); ob.data.update()
# ---------- corpo gordo e compacto: cada tabela leva uma medida da B (px do corpo) ate a da ficha dele. Vale para malha e ossos; a roupa e desenhada direto nas medidas finais
AY = [(0,0),(286,286),(344,362),(505,500),(596,602),(690,720),(758,858),(1010,1030),(1412,1310),(1502,1386)]        # altura
LX_ = [(286,PESCOCO[0]),(298,PESCOCO[0]),(302,1.25),(321,1.1),(336,1.2),(352,1.25),(412,1.32),(458,1.55),(482,1.72),(508,1.88),(534,2.05),(560,2.07),(586,1.93),(612,1.75),(640,1.6),(668,1.53),(694,1.46),(724,1.42),(758,1.41),(800,1.42)]        # largura do tronco
FX_ = [(286,PESCOCO[1]),(310,1.4),(352,1.4),(418,1.37),(458,1.66),(482,1.9),(508,2.1),(534,2.3),(560,2.43),(586,2.48),(612,2.43),(640,2.37),(668,2.3),(696,2.2),(724,2.05),(758,1.88),(800,1.85)]       # barriga
BX_ = [(286,PESCOCO[2]),(352,1.37),(418,1.8),(458,2.28),(482,2.5),(508,2.67),(534,2.7),(560,2.5),(586,2.04),(612,1.75),(640,1.6),(668,1.53),(696,1.48),(724,1.5),(758,1.55),(800,1.75)]       # costas
RBR_ = [(118,1.45),(133,1.55),(173,1.7),(213,1.75),(253,1.78),(293,1.88),(345,1.74),(400,1.72),(433,1.82),(525,1.82),(555,1.28),(590,1.15),(700,1.12)]       # grossura do braco e da mao
PB_ = [(792,9,146,82,-66),(858,21,141,74,-56),(930,35,130,61,-46),(1010,47,126,48,-40),(1118,64,148,35,-59),(1195,72,150,30,-54),(1275,86,141,23,-42),(1350,94,136,19,-34),(1385,92,139,20,-34)]        # perna da B: lado de dentro, de fora, frente, costas
PN_ = [(792,13,207,150,-116),(858,22,208,118,-102),(930,34,205,98,-90),(1010,50,200,82,-80),(1118,62,195,60,-80),(1195,70,192,52,-74),(1275,82,186,44,-62),(1350,96,180,37,-51),(1385,98,182,38,-50)]      # a mesma, nele
_tb = lambda T, y, k: I(y, [(q[0], q[k]) for q in T])
def molda(p):
    x, y, f = p; a = abs(x); s = 1 if x > 0 else -1; yn = I(y, AY); t = sm((a-70)/30)*sm((400-y)/12)*sm((y-292)/20) if a < 330 else 1.
    xt, yt, ft = x*I(y, LX_), yn, f*I(y, FX_ if f > 0 else BX_)
    if y > 792 and a > 0:
        u = sm((y-792)/40)
        if y <= 1385: xi, xo, fr, bk = (_tb(PB_, y, k) for k in (1, 2, 3, 4)); Xi, Xo, Fr, Bk = (_tb(PN_, y, k) for k in (1, 2, 3, 4)); xl, fl = s*(Xi+(a-xi)/(xo-xi)*(Xo-Xi)), Bk+(f-bk)/(fr-bk)*(Fr-Bk)
        else: q = sm((y-1385)/60); xl, fl = s*(140+16*q+(a-116)*(1.8-.15*q)), f*1.1+2
        xt, ft = xt*(1-u)+xl*u, ft*(1-u)+fl*u
    if t > 0:
        k = I(a, RBR_); xa = s*(I(a, [(0,0),(109,144),(128,160),(525,518),(700,700)])); xt, yt, ft = xt*(1-t)+xa*t, yt*(1-t)+(362+(y-344)*k)*t, ft*(1-t)+(-2+(f+2)*k)*t
    return (xt, yt, ft)
