# 21-dic 13:50 · sobre con logo DM, portada animada de la clienta y sello real
import glob,subprocess,sys,io,base64,re
import cv2,numpy as np
from PIL import Image
D='C:/Users/aleja/Downloads/'; S=sys.argv[1]; K=np.array([.984,.969,.953]); MAR=np.array([251,247,243.])
src=open('_src/videos_acuarela.py',encoding='utf8').read(); exec(src[src.index('def leer'):src.index('# 1 sobre')])
# sobre
a=np.asarray(Image.open(D+'Gemini_Generated_Image_880d41aff2fa8b60.jpeg').convert('RGB')); Z=Image.fromarray((a*K).astype(np.uint8)); Z.save('sobre.webp',quality=86,method=6)
g=Z.resize((1200,round(1344*1200/756)),Image.LANCZOS); y=round(g.height*.5)-315; g.crop((0,y,1200,y+630)).save('og-image.jpg',quality=86)
f=leer('Waterfowl*fd3a0226.mp4'); out=[]
for i in range(int(6.1*24)): t=sm((i/24-4.9)/1.0); out.append(f[i]*K*(1-t)+MAR*t)
esc('sobre.mp4',out,720,1280,25,fps=29)
# sello con su forma real de cera
h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); m=((h[...,0]>28)&(h[...,0]<62)&(h[...,1]>70)).astype(np.uint8); m[:480]=0; m[880:]=0; m[:,:180]=0; m[:,570:]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); c,_=cv2.findContours((l==k).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
q=np.zeros_like(m); cv2.drawContours(q,[max(c,key=cv2.contourArea)],-1,1,-1); q=cv2.erode(cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((25,25),np.uint8)),np.ones((3,3),np.uint8)); x,y,w,hh=cv2.boundingRect(q); print('sello',x,y,w,hh)
al=cv2.GaussianBlur(q.astype(np.float32),(0,0),1.1)*255; r=max(w,hh)//2+3; cx,cy=x+w//2,y+hh//2
Image.fromarray(np.dstack([a,al.astype(np.uint8)])[cy-r:cy+r,cx-r:cx+r],'RGBA').save('assets/logo-dm.webp',quality=92,method=6)
# portada: fuera la franja de arriba (focos inventados), se prolonga el verde; sólo el tramo con árbol completo; bucle fundido
f=leer('Animate_watercolor*222f2860.mp4'); Q=276; yy=np.linspace(0,1,1280)[:,None,None]; t=np.clip((yy-.5)/.12,0,1); t=t*t*(3-2*t)
def cu(x): x=np.vstack([x[Q:],x[-Q:][::-1]]).astype(float); return x*(1-t)+x*np.array([.80,.80,.86])*t
i0,i1,X=18,134,26; out=[]; fijo=cu(np.median(np.stack(f[i0:i1:9]),axis=0)); q2=np.clip((yy-.405)/.035,0,1)  # piso y verde quietos: sin motas
for i in range(i0+X,i1):
    v=f[i].astype(float)
    if i>=i1-X: e=sm((i-(i1-X))/X); v=v*(1-e)+f[i-(i1-X)+i0]*e
    out.append(cu(v)*(1-q2)+fijo*q2)
esc('hero.mp4',out,720,1280,25); c=cv2.VideoCapture('hero.mp4'); _,z=c.read(); Image.fromarray(z[...,::-1]).save('hero-foto.webp',quality=84,method=6)
o=Image.new('RGB',(1500,540),(251,247,243))
for j,im in enumerate([out[0],out[len(out)//2],out[-1]]): o.paste(Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((300,533)),(j*305,0))
L=Image.open('assets/logo-dm.webp'); L.thumbnail((400,400)); o.paste(L,(950,40),L); o.save(S+'/r.jpg',quality=90)
# página
p='index.html'; s=open(p,encoding='utf8').read()
def rr(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
b=io.BytesIO(); Z.resize((360,640),Image.LANCZOS).save(b,'WEBP',quality=45,method=6)
s,k=re.subn(r'(<div id="envelope-screen" style="background:#f6ebdd url\()data:[^)]*\)',lambda m_:m_[1]+'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+')',s); assert k==1
rr('sobre.webp?v=3','sobre.webp?v=4',2); rr('src="sobre.mp4"','src="sobre.mp4?v=2"'); rr('og-image.jpg?v=3','og-image.jpg?v=4',2); rr('assets/logo-dm.webp?v=3','assets/logo-dm.webp?v=4',2)
rr('const VIDEO_CUT = 4.9;','const VIDEO_CUT = 4.5;')
rr('src="hero-foto.webp?v=6" alt="Hacienda Tres Alejandras en acuarela" loading="eager">','src="hero-foto.webp?v=7" alt="Diana y Marco con su perrita frente al lago, en acuarela" loading="eager">\n      <video class="hero-vid" src="hero.mp4?v=2" muted loop playsinline webkit-playsinline preload="metadata" aria-hidden="true" style="opacity:0"></video>')
i=s.rindex('</style>'); s=s[:i]+'''
/* 21-dic · portada de los novios con movimiento */
html body .hero .hero-bg-wrap{inset:-60px 0 0 0!important}
html body .hero .hero-bg,html body .hero .hero-vid{object-position:50% 50%!important}
html body .bienv-logo{max-width:150px!important;max-height:150px!important}
.sb-seal{background:none!important;box-shadow:none!important;width:27%!important;margin:-13.5% 0 0 -13.5%!important}.sb-seal img{border-radius:0!important;filter:drop-shadow(0 3px 4px rgba(28,28,20,.35))}
'''+s[i:]
open(p,'w',encoding='utf8',newline='\n').write(s)
