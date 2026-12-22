# 22-dic · montañas en capas para movimiento infinito y máscara dorada de las iniciales
import sys,cv2,numpy as np
from PIL import Image
S=sys.argv[1]; a=np.asarray(Image.open('fondos/lugares.webp').convert('RGB')).astype(np.float32); H,W=a.shape[:2]; X=np.arange(W); Y=np.arange(H)[:,None]
def linea(p): p=np.array(p,float); return np.interp(X,p[:,0],p[:,1])[None]
medio=linea([(0,668),(60,654),(130,654),(200,677),(260,692),(320,700),(360,693),(430,674),(520,652),(600,629),(680,634),(756,627)])
cerca=linea([(0,812),(90,808),(150,816),(200,832),(255,852),(340,830),(420,803),(490,788),(560,765),(620,745),(700,745),(756,740)])
sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def capa(al,n):
    al=np.repeat(al,W,1) if al.shape[1]==1 else al
    r=np.dstack([a,al*255])[:,26:-26]; r=np.hstack([r,r[:,::-1]])[500:1150]   # espejo: une sin costura
    Image.fromarray(np.clip(r,0,255).astype(np.uint8),'RGBA').save(f'fondos/monte-{n}.webp',quality=78,method=6); return r
c1=capa(sm((Y-528)/34)*(1-sm((Y-medio-6)/70)),1)
c2=capa(sm((Y-medio+3)/7)*(1-sm((Y-cerca-6)/80)),2)
c3=capa(sm((Y-cerca+3)/7)*(1-sm((Y-985)/140)),3)
pap=np.array([251,247,243.],np.float32); t=sm((Y-520)/60)[...,None]; cielo=a*(1-t)+pap*t
Image.fromarray(np.clip(cielo,0,255).astype(np.uint8)).save('fondos/cielo.webp',quality=74,method=6)
def junta(d):
    o=np.tile(pap,(650,W*2,1)); o[:]=np.hstack([cielo,cielo])[500:1150]
    for c,k in((c1,.35),(c2,.65),(c3,1)):
        r=np.roll(c,-int(d*k),1)[:,:W*2]; r=np.hstack([r,r])[:,:W*2]; al=r[...,3:]/255; o=o*(1-al)+r[...,:3]*al
    return o
Image.fromarray(np.clip(np.vstack([junta(0),junta(420)]),0,255).astype(np.uint8)).resize((1134,975)).save(S+'/montes.jpg')
# iniciales: sólo el oro del sello
L=np.asarray(Image.open('assets/logo-dm.webp').convert('RGBA')); h=cv2.cvtColor(L[...,:3],cv2.COLOR_RGB2HSV).astype(int); n=L.shape[0]
oro=((h[...,0]>12)&(h[...,0]<27)&(h[...,1]>62)&(h[...,2]>122)).astype(np.uint8); yy,xx=np.mgrid[:n,:n]; oro[np.hypot(xx-n/2,yy-n/2)>n*.33]=0
k,l,st,_=cv2.connectedComponentsWithStats(oro); oro=np.isin(l,[i for i in range(1,k) if st[i,4]>25]).astype(np.uint8); oro=cv2.morphologyEx(oro,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
al=cv2.GaussianBlur(oro.astype(np.float32),(0,0),.8)*255; Image.fromarray(np.dstack([np.full((n,n,3),255,np.uint8),al.astype(np.uint8)]),'RGBA').save('assets/logo-oro.webp',lossless=True)
Image.fromarray(np.hstack([L[...,:3],np.repeat(al[...,None],3,2).astype(np.uint8)])).save(S+'/oro.png'); print(L.shape,int(oro.sum()))
