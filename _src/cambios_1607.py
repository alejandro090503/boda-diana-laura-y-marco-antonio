# 21-dic 16:07 · portada corregida (velo), Nos casamos verde, texto del sobre de regalos, bloque de Milka
import numpy as np,re,sys
from PIL import Image
P=sys.argv[1]; PAP=np.array([251,247,243.]); OL=np.array([84,103,52.])
a=np.asarray(Image.open(P+'/002_1797890683922_1043260984925072.jpg').convert('RGB')).astype(float)
a=a*(PAP/np.median(a[:60].reshape(-1,3),axis=0)); H,W=1920,1080; h=1180; w=round(a.shape[1]*h/a.shape[0])
im=np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(float)
x0=min(max(0,int(w*.46)-W//2),w-W); im=im[:,x0:x0+W]; c=np.tile(PAP,(H,W,1)); c[170:170+h]=im
y=np.arange(H)[:,None,None]; t=np.clip((y-985)/250,0,1); t=t*t*(3-2*t); c=c*(1-t*.93)+OL*t*.93
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('hero-foto.webp',quality=84,method=6)
p='index.html'; s=open(p,encoding='utf8').read()
def r(a_,b_,n=1):
    global s
    assert s.count(a_)==n,(s.count(a_),a_[:70]); s=s.replace(a_,b_)
s,k=re.subn(r'\n\s*<video class="hero-vid"[^>]*></video>','',s); assert k==1
r('hero-foto.webp?v=7','hero-foto.webp?v=8',2) if s.count('hero-foto.webp?v=7')==2 else r('hero-foto.webp?v=7','hero-foto.webp?v=8')
r('<h3>Tu presencia es nuestro regalo</h3>\n    <p>Tu presencia es nuestro mayor regalo. Si deseas tener un detalle con nosotros, el día del evento habrá un buzón para recibir tu sobre.</p>','<h3>Gracias de corazón</h3>\n    <p>El día de la boda encontrarás un buzón para dejar tu sobre. Cada detalle lo guardaremos con mucho cariño.</p>')
blk='''<div class="milka" id="milka">
      <div class="milka-foto"><img src="assets/milka.webp" alt="Milka, la chihuahua de Diana y Marco, con su collar" width="520" height="520" loading="lazy" onerror="this.parentNode.remove()"></div>
      <p class="milka-frase">Ella nos esperó en cada regreso a casa.<br>Hoy, <em>Milka</em> también celebra con nosotros.</p>
    </div>
      '''
r('    <div class="container footer-inner">\n      ','    <div class="container footer-inner">\n      '+blk,1)
i=s.rindex('</style>'); s=s[:i]+'''
/* 21-dic 16:07 · Nos casamos verde, bloque de Milka */
html body .hero-invitation{color:#33471a!important;text-shadow:0 0 12px rgba(251,247,243,.95),0 0 26px rgba(251,247,243,.75),0 1px 2px rgba(251,247,243,.9)!important;font-weight:500}
.milka{margin:0 auto 64px;max-width:380px}
.milka-foto{width:min(300px,72vw);margin:0 auto 6px;border-radius:50%;background:radial-gradient(closest-side,rgba(251,247,243,.95),rgba(251,247,243,.72) 62%,rgba(251,247,243,0));padding:16px;animation:milkaFlota 6s ease-in-out infinite}
.milka-foto img{display:block;width:100%;height:auto}
@keyframes milkaFlota{0%,100%{transform:translateY(4px) rotate(-1.2deg)}50%{transform:translateY(-8px) rotate(1.2deg)}}
.milka-frase{font-family:var(--display);font-style:italic;font-weight:500;font-size:clamp(22px,6vw,28px);line-height:1.45;color:#fff;margin:0;text-shadow:0 0 16px rgba(24,34,9,.7),0 1px 3px rgba(24,34,9,.6)}
.milka-frase em{color:#f2dc8c;font-style:italic}
@media (prefers-reduced-motion:reduce){.milka-foto{animation:none}}
'''+s[i:]
open(p,'w',encoding='utf8',newline='\n').write(s)
