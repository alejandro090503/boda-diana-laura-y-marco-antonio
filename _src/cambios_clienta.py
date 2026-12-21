# Cambios de la clienta (21-dic 13:30): portada con su acuarela, salón suyo, logo sobre sello verde
import numpy as np,cv2,sys
from PIL import Image
P=sys.argv[1]; PAP=np.array([251,247,243.]); OL=np.array([84,103,52.])
def sv(a,p,q=84): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p,quality=q,method=6)
# 1) portada vertical con la acuarela de la pareja
a=np.asarray(Image.open(P+'/002_1797881330690_1156944437100277.jpg').convert('RGB')).astype(float)
a=a*(PAP/np.median(a[:60].reshape(-1,3),axis=0)); H,W=1920,1080
h=1180; w=round(a.shape[1]*h/a.shape[0]); im=np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(float)
cx=int(w*.46); x0=min(max(0,cx-W//2),w-W); im=im[:,x0:x0+W]; y0=170
c=np.tile(PAP,(H,W,1)); c[y0:y0+h]=im
y=np.arange(H)[:,None,None]; t=np.clip((y-860)/380,0,1); t=t*t*(3-2*t); c=c*(1-t*.96)+OL*t*.96
sv(c,'hero-foto.webp',84)
# 2) salón: su acuarela, orillas que se deshacen sobre el papel
s=np.asarray(Image.open(P+'/010_1797881461170_1700833971591926.jpg').convert('RGB').resize((900,600),Image.LANCZOS)).astype(float)
h,w=s.shape[:2]; x=np.minimum(np.arange(w),np.arange(w)[::-1])/(w*.09); yy=np.minimum(np.arange(h),np.arange(h)[::-1])/(h*.12)
sm=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1)); al=(sm(yy)[:,None]*sm(x)[None])
Image.fromarray(np.dstack([s,al*255]).astype(np.uint8),'RGBA').save('salon.webp',quality=84,method=6)
# 3) logo dorado sobre sello verde (el sello de la portada del sobre, sin sus letras)
o=np.asarray(Image.open('sobre.webp').convert('RGB')); cx,cy,r=368,672,88
seal=o[cy-r-6:cy+r+6,cx-r-6:cx+r+6].copy(); m=np.zeros(seal.shape[:2],np.uint8)
hsv=cv2.cvtColor(seal,cv2.COLOR_RGB2HSV); oro=((hsv[...,0]>12)&(hsv[...,0]<32)&(hsv[...,1]>70)&(hsv[...,2]>110)).astype(np.uint8)*255
oro=cv2.dilate(oro,np.ones((5,5),np.uint8)); seal=cv2.inpaint(seal,oro,6,cv2.INPAINT_TELEA)
suave=cv2.GaussianBlur(seal,(0,0),9).astype(float); rng=np.random.default_rng(3); gr=cv2.GaussianBlur(rng.standard_normal(seal.shape[:2]),(0,0),5); gr=gr/gr.std()*5
mm=cv2.GaussianBlur(cv2.dilate(oro,np.ones((9,9),np.uint8)).astype(float)/255,(0,0),4)[...,None]
seal=np.clip(seal*(1-mm)+(suave+gr[...,None])*mm,0,255).astype(np.uint8)
L=np.asarray(Image.open(P+'/009_1797881406496_1025617617277799.jpg').convert('L')).astype(float); ys,xs=np.where(L<128); L=L[ys.min():ys.max()+1,xs.min():xs.max()+1]
S=seal.shape[0]; lw=int(S*.5); lh=round(L.shape[0]*lw/L.shape[1]); ink=1-np.asarray(Image.fromarray(L.astype(np.uint8)).resize((lw,lh),Image.LANCZOS)).astype(float)/255
f=seal.astype(float); oy,ox=(S-lh)//2+2,(S-lw)//2
sh=cv2.GaussianBlur(ink,(0,0),1.6); f[oy+2:oy+2+lh,ox+1:ox+1+lw]*=(1-.55*sh[...,None]); f[oy-1:oy-1+lh,ox-1:ox-1+lw]*=1  # sombra grabada
g=np.linspace(0,1,lh)[:,None,None]; oro_c=np.array([246,224,140.])*(1-g)+np.array([201,160,52.])*g
reg=f[oy:oy+lh,ox:ox+lw]; f[oy:oy+lh,ox:ox+lw]=reg*(1-ink[...,None])+oro_c*ink[...,None]
yy,xx=np.mgrid[:S,:S]; a2=np.clip((r+3-np.hypot(xx-S/2,yy-S/2))/2.5,0,1)
out=Image.fromarray(np.dstack([np.clip(f,0,255),a2*255]).astype(np.uint8),'RGBA'); out=out.resize((300,300),Image.LANCZOS); out.save('assets/logo-dm.webp',quality=92,method=6)
bg=Image.new('RGB',(1500,420),(251,247,243)); h1=Image.open('hero-foto.webp').convert('RGB'); h1.thumbnail((240,420)); bg.paste(h1,(0,0))
s2=Image.open('salon.webp'); s2.thumbnail((620,420)); bg.paste(s2,(250,0),s2); l2=out.copy(); bg.paste(l2,(880,10),l2); l2=out.resize((120,120)); bg.paste(l2,(1200,10),l2); bg.save(sys.argv[2]+'/rev2.jpg',quality=88)
