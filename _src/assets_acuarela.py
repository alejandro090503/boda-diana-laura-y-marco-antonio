# Recorta y optimiza las láminas de Gemini (21-dic) para la invitación
import glob,sys
from PIL import Image,ImageFilter
import numpy as np,cv2
D='C:/Users/aleja/Downloads/'; PAP=np.array([251,247,243.])
def ab(i): return Image.open(glob.glob(D+'Gemini_Generated_Image_'+i+'*')[0]).convert('RGB')
def sv(im,p,q=82): im.save(p,quality=q,method=6)
# ---- fondos: papel igualado al marfil de la página, orillas de arriba y abajo exactas
F={'bienvenida':'01300a1e','dia':'d6862a93','padres':'c97fac28','padrinos':'21630118','lugares':'93e55996','contador':'d94de8f9','itinerario':'e921976d','velos':'9b35f3c3','jardin':'e614a6dd'}
for n,i in F.items():
    a=np.asarray(ab(i)).astype(float); h,w=a.shape[:2]; k=int(h*.05)
    def papel(z): z=z.reshape(-1,3); s=z.sum(1); return np.median(z[(s>=np.percentile(s,55))],axis=0)
    t,b=PAP/papel(a[:k]),PAP/papel(a[-k:]); y=np.linspace(0,1,h)[:,None,None]; a=a*(t*(1-y)+b*y)
    if n!='bienvenida':
        m=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/(h*.09),0,1); m=(m*m*(3-2*m))[:,None,None]; a=PAP*(1-m)+a*m
    sv(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),f'fondos/{n}.webp',74)
# ---- PNG: fuera el blanco del papel, bordes sin halo
def alfa(im):
    a=np.asarray(im).astype(np.float32); mn=a.min(2); casi=(mn>=247).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(casi,connectivity=4); h,w=mn.shape; bg=np.zeros((h,w),np.uint8)
    for c in range(1,n):
        x,y,ww,hh,ar=st[c]
        if x==0 or y==0 or x+ww==w or y+hh==h or (ar>50 and mn[l==c].mean()>253.2): bg[l==c]=1
    d=cv2.distanceTransform(1-bg,cv2.DIST_L2,5)
    c2a=np.clip((255-mn)/255*1.0,0,1); t=np.clip((d-1)/3,0,1); al=np.where(bg>0,np.clip((255-mn-6)/60,0,1)*0,np.maximum(c2a,t))
    al=np.where((bg==0)&(d<=4),np.clip(np.maximum(c2a*1.6,t),0,1),al); s=al[...,None]
    col=np.where(s>.02,(a-255*(1-s))/np.maximum(s,.02),a)
    return Image.fromarray(np.dstack([np.clip(col,0,255),al*255]).astype(np.uint8),'RGBA')
def caja(im,pad=4):
    x0,y0,x1,y1=im.getchannel('A').point(lambda v:255*(v>24)).getbbox(); return im.crop((max(0,x0-pad),max(0,y0-pad),min(im.width,x1+pad),min(im.height,y1+pad)))
def celdas(i,c,f):
    im=alfa(ab(i)); w,h=im.width/c,im.height/f
    return [caja(im.crop((int(x*w),int(y*h),int((x+1)*w),int((y+1)*h)))) for y in range(f) for x in range(c)]
def alto(im,H): return im.resize((max(1,round(im.width*H/im.height)),H),Image.LANCZOS)
for n,im in zip(['ramo-peonias','ramo-rosas','rama-olivo','rama-eucalipto'],celdas('bc962835',2,2)): sv(im,f'assets/{n}.webp',84)
P=celdas('25e120c6',4,3); hoja=Image.new('RGBA',(80*8,150))
for k,j in enumerate([0,4,1,6,2,5,3,7]):
    im=P[j]; e=min(76/im.width,146/im.height); im=im.resize((round(im.width*e),round(im.height*e)),Image.LANCZOS); hoja.paste(im,(k*80+(80-im.width)//2,148-im.height))
sv(hoja,'assets/petalos.webp',86); sv(alto(P[8],160),'assets/flor.webp')
for n,im in zip(['misa','civil','coctel','recepcion','comida','fiesta'],celdas('06697a77',3,2)): sv(alto(im,190),f'assets/it-{n}.webp',86)
for n,im in zip(['velacion','anillos','arras','lazo'],celdas('81c6b80d',2,2)): sv(alto(im,300),f'assets/pa-{n}.webp',86)
v=alfa(ab('123750da')); W=v.width; disco=caja(v.crop((0,0,int(W*.63),v.height)),0); brazo=caja(v.crop((int(W*.63),0,W,v.height)),2)
sv(disco.resize((220,220),Image.LANCZOS),'assets/vinil.webp',88); sv(alto(brazo,220),'assets/brazo.webp',88)
g=alfa(ab('b9c0388f')); m=int(g.width*.5)
for n,im in (('caballero',caja(g.crop((0,0,m,g.height)))),('dama',caja(g.crop((m,0,g.width,g.height))))): sv(im,n+'.webp',86); print(n,im.size)
# ---- lugares: papel igualado y orillas que se deshacen
def borde(a,mx,my):
    h,w=a.shape[:2]; x=np.minimum(np.arange(w),np.arange(w)[::-1])/(w*mx); y=np.minimum(np.arange(h),np.arange(h)[::-1])/(h*my); s=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1)); return (s(y)[:,None]*s(x)[None])[...,None]
a=np.asarray(ab('e9688062')).astype(float); a=a*(PAP/np.array([244,244,241])); al=borde(a,.07,.06); sv(Image.fromarray(np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8),'RGBA'),'iglesia.webp',82)
a=np.asarray(ab('0afe9c40').crop((0,330,756,985))).astype(float); al=borde(a,.13,.2); sv(Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA').resize((900,780),Image.LANCZOS),'salon.webp',82)
# ---- footer: mosaico vertical sin costura + capa cercana de flores
a=np.asarray(ab('f4f8ebbd')).astype(float); h=a.shape[0]; o=200; t=np.linspace(0,1,o)[:,None,None]; t=t*t*(3-2*t)
b=a[:h-o].copy(); b[:o]=a[h-o:]*(1-t)+a[:o]*t; print('costura',np.abs(b[0]-b[-1]).mean(),'normal',np.abs(b[1]-b[0]).mean()); sv(Image.fromarray(b.astype(np.uint8)),'assets/pozo-a.webp',74)
b=b*np.array([1.0,1.0,.88]); sv(Image.fromarray(b.astype(np.uint8)),'assets/pozo-a.webp',74)
r,gg,bb=[b[...,i] for i in range(3)]; lum=np.maximum(r-bb*1.0,0)+np.maximum(b.max(2)-95,0)*.7; al=np.clip((lum-52)/70,0,1); al=cv2.GaussianBlur(np.vstack([al]*3),(0,0),1.6)[b.shape[0]:2*b.shape[0]]
c=Image.fromarray(np.dstack([b,al*255]).astype(np.uint8),'RGBA').transpose(Image.FLIP_LEFT_RIGHT); sv(c.resize((480,round(480*b.shape[0]/756)),Image.LANCZOS),'assets/pozo-b.webp',66)
# ---- sobre y portada fija
K=np.array([.984,.969,.953]); s=np.asarray(ab('5ae0a129')).astype(float)*K; S=Image.fromarray(s.astype(np.uint8)); sv(S,'sobre.webp',86)
g=S.resize((1200,round(1344*1200/756)),Image.LANCZOS); y=g.height//2-315; g.crop((0,y,1200,y+630)).save('og-image.jpg',quality=86)
def olivo(a):
    h=a.shape[0]; y=np.linspace(0,1,h); t=np.clip((y-.565)/.13,0,1); t=(t*t*(3-2*t))[:,None,None]; return a*(1-t)+(a*np.array([.43,.505,.285])+np.array([2,2,0]))*t
if __name__=='__main__': sv(Image.fromarray(np.clip(olivo(np.asarray(ab('0afe9c40')).astype(float)),0,255).astype(np.uint8)),'hero-foto.webp',80)
# hoja de revisión
o=Image.new('RGB',(1700,760),(251,247,243)); x=0
for n in ['assets/ramo-peonias','assets/ramo-rosas','assets/rama-olivo','assets/rama-eucalipto','caballero','dama','iglesia','salon']:
    im=Image.open(n+'.webp').convert('RGBA'); im.thumbnail((205,330)); o.paste(im,(x,0),im); x+=212
x=0
for n in ['petalos','flor','it-misa','it-civil','it-coctel','it-recepcion','it-comida','it-fiesta','vinil','brazo']:
    im=alto(Image.open(f'assets/{n}.webp').convert('RGBA'),110); o.paste(im,(x,345),im); x+=im.width+10
x=0
for n in ['assets/pa-velacion','assets/pa-anillos','assets/pa-arras','assets/pa-lazo','assets/pozo-a','assets/pozo-b','hero-foto','og-image']:
    im=Image.open(n+('.jpg' if 'og' in n else '.webp')).convert('RGBA'); im=alto(im,280 if 'pa-' not in n else 200); o.paste(im,(x,470),im); x+=im.width+8
o.save(sys.argv[1]+'/rev.jpg',quality=90)
