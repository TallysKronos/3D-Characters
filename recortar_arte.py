# separa as linhas/cores da pele nas referencias, com transparencia
from PIL import Image; import numpy as np
def rec(src, dst, boxes, corte=None):
    a=np.array(Image.open(src).convert('RGB').resize((2508,2508),Image.LANCZOS)).astype(float); o=np.zeros((2508,2508,4))
    yy,xx=np.mgrid[0:2508,0:2508]/2
    for x0,y0,x1,y1,sx,sy in boxes:
        sk=np.median(a[int(sy*2)-6:int(sy*2)+6,int(sx*2)-6:int(sx*2)+6].reshape(-1,3),0); print(dst,sk)
        al=np.clip((np.abs(a-sk).max(2)-14)/45,0,1); m=(xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)
        if corte is not None: m&=corte(xx,yy)
        al=al*m; c=np.where(al[...,None]>0,(a-sk*(1-al[...,None]))/np.maximum(al[...,None],.02),sk); o[m]=np.dstack([np.clip(c,0,255),al*255])[m]
    Image.fromarray(o.astype('uint8'),'RGBA').save(dst)
ly=[430,484,514,544,575,600,640,690]; lx=[251,257,264,272,286,294,307,324]; rx=[996,990,985,977,968,960,946,928]
rec('refs/frente.png','refs/arte_rosto.png',[(286,427,966,688,626,600),(572,717,682,883,626,780)],lambda x,y:(x>np.interp(y,ly,lx)+np.where(y>566,17,5))&(x<np.interp(y,ly,rx)-np.where(y>566,17,5)))
from PIL import ImageDraw
E=np.array([(615,625),(625,595),(645,565),(670,549),(688,545),(710,551),(732,575),(746,610),(750,640),(744,675),(722,712),(690,752),(665,782),(640,793),(620,792),(603,784),(604,740),(608,680)],float)
E=np.array([676.,662.])+(E-[676.,662.])*[.86,.90]; im=Image.new('L',(2508,2508)); ImageDraw.Draw(im).polygon([tuple(p*2) for p in E],fill=1)
dentro=lambda x,y:np.array(im).astype(bool)|((x<640)&(x>609)&(y>690)&(y<749))
rec('refs/perfil.png','refs/arte_orelha.png',[(609,567,735,749,715,680)],dentro)
