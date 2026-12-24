# Separa a arte de refs/frente.png em camadas animaveis (tudo no mesmo sistema de pixels 1254, salvo em 2x)
from PIL import Image, ImageDraw, ImageFilter; import numpy as np, os
os.makedirs('camadas',exist_ok=True); K=2; N=1254*K
A=np.array(Image.open('refs/frente.png').convert('RGB').resize((N,N),Image.LANCZOS)).astype(float); yy,xx=np.mgrid[0:N,0:N]/K
R,B=A[...,0],A[...,2]; PELE=np.array([254,209,184.])
CIMA=[(361,573),(375,560),(395,552),(418,546),(440,545),(465,548),(490,557),(510,569),(531,590)]
BAIXO=[(361,573),(363,592),(370,612),(381,631),(400,650),(420,659),(445,662),(470,661),(503,658),(520,635),(529,612),(531,590)]
I=lambda x,p:np.interp(x,[q[0] for q in p],[q[1] for q in p])
def poli(pts,blur=1.):
    im=Image.new('L',(N,N)); ImageDraw.Draw(im).polygon([(x*K,y*K) for x,y in pts],fill=255); return np.array(im.filter(ImageFilter.GaussianBlur(blur))).astype(float)/255
def salva(n,cor,al):
    o=np.zeros((N,N,4)); o[...,:3]=cor; o[...,3]=np.clip(al,0,1)*255; Image.fromarray(o.astype('uint8'),'RGBA').save(f'camadas/{n}.png')
olho=poli(CIMA+BAIXO[::-1]); esq=xx<560
# cilios (marrom escuro), separados da iris (azulada) e da dobra da palpebra
marrom=np.clip((178-R)/110,0,1)*np.clip((R-B+8)/16,0,1)*esq*(yy>495)*(yy<685)*(xx>np.interp(yy,[430,484,514,544,575,600,640,690],[251,257,264,272,286,294,307,324])+np.where(yy>566,17,5))
sep=np.where(xx<412,0,I(xx,[(412,505),(420,517),(440,521),(470,524),(500,536),(520,549),(540,560),(552,572)]))
dentro=(olho>.5)&(yy>I(xx,CIMA)+4)&(yy<I(xx,[(361,573),(381,626),(400,645),(420,654),(445,658),(503,655)]))
dentro&=~((xx<384)&(xx<np.interp(yy,[573,592,612,631],[361,363,370,381])+3))
inf=(yy>631)
salva('cilio_sup',[43,20,13],marrom*(yy>sep)*~dentro*~inf); salva('cilio_inf',[43,20,13],marrom*~dentro*inf)
# iris completa: topo escondido pelo cilio e preenchido
cx,cy,rx,ry=458.5,598,55.5,62; d=np.hypot((xx-cx)/rx,(yy-cy)/ry); cor=A.copy()
topo=(yy<I(xx,CIMA)+4); cor[topo]=[13,57,63]; borda=(d>.955)&(yy<575); cor[borda]=[14,42,50]; cor[np.hypot((xx-470.5)/15.5,(yy-567)/17)<1]=[254,254,254]
fora=(R>200)&(B>200)&(d>.90); cor[fora]=[20,48,56]
cor[(d>.925)&(yy<640)]=[16,44,52]; salva('iris',cor,(1-d)*40+.5)
# branco do olho com a sombra do cilio
s=np.clip((I(xx,CIMA)+21-yy)*1.2+.5,0,1)[...,None]; salva('esclera',np.array([248,238,232.])*(1-s)+np.array([185,182,182.])*s,poli([(x,y-(3 if x<525 else 0)) for x,y in CIMA]+BAIXO[::-1]))
# sobrancelha + dobra (metade esquerda; o modelo espelha) e nariz
al=np.clip((np.abs(A-PELE).max(2)-14)/45,0,1); c=np.where(al[...,None]>0,(A-PELE*(1-al[...,None]))/np.maximum(al[...,None],.02),PELE)
salva('sobrancelha',np.clip(c,0,255),al*(xx>300)*(xx<565)*(yy>427)*(yy<485)); salva('dobra',np.clip(c,0,255),al*(xx>412)*(xx<560)*(yy>495)*(yy<560)*(yy<sep))
salva('nariz',np.clip(c,0,255),al*(xx>610)*(xx<645)*(yy>717)*(yy<765)); salva('boca_fechada',np.clip(c,0,255),al*(xx>572)*(xx<682)*(yy>825)*(yy<883))
M=np.array(Image.open('refs/boca_a.png').convert('RGB').resize((N,N),Image.LANCZOS)).astype(float)
salva('boca_a',M,np.clip((np.abs(M-PELE).max(2)-20)/40,0,1)*(xx>555)*(xx<698)*(yy>798)*(yy<929))
F=np.array(Image.open('refs/olhos_fechados.png').convert('RGB').resize((N,N),Image.LANCZOS)).astype(float)
salva('cilio_fechado',[43,20,13],np.clip((178-F[...,0])/110,0,1)*(xx>np.interp(yy,[575,600,640,690],[302,311,324,341]))*(xx<560)*(yy>572)*(yy<660))
salva('dobra_fechada',[120,60,45],np.clip((225-F[...,0])/50,0,1)*(xx>355)*(xx<550)*(yy>515)*(yy<565)*(yy<np.interp(xx,[355,370,560],[566,566,566])))
v=Image.new('RGB',(1500,1000),(254,209,184))
for i,n in enumerate(['esclera','iris','cilio_sup','cilio_inf','dobra','sobrancelha']):
    im=Image.open(f'camadas/{n}.png').crop((560,840,1140,1380)).resize((500,465)); v.paste(im,(i%3*500,i//3*500),im)
v.save('camadas/_previa.png')
