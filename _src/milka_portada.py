# 21-dic 19:05 · portada nueva (velo corregido) en movimiento y Milka animada
import sys,re,glob,subprocess
import cv2,numpy as np
from PIL import Image
S=sys.argv[1]; D='C:/Users/aleja/Downloads/'
src=open('_src/videos_acuarela.py',encoding='utf8').read(); exec(src[src.index('def leer'):src.index('# 1 sobre')])
# portada: franja de arriba quieta (Flow agrega focos), verde de abajo quieto, bucle fundido
f=leer('Animar_pintura_acuarela_de_novia_2f0bd086.mp4'); yy=np.linspace(0,1,1280)[:,None,None]
arriba=np.clip((440-np.arange(1280))/60,0,1)[:,None,None]; abajo=np.clip((np.arange(1280)-880)/50,0,1)[:,None,None]
fijo=f[0].astype(float); quieto=np.maximum(arriba,abajo)
i0,i1,X=6,190,28; out=[]
for i in range(i0+X,i1):
    v=f[i].astype(float)
    if i>=i1-X: e=sm((i-(i1-X))/X); v=v*(1-e)+f[i-(i1-X)+i0].astype(float)*e
    out.append(np.vstack([(v*(1-quieto)+fijo*quieto)[220:],(v*(1-quieto)+fijo*quieto)[-220:][::-1]]))  # escena más arriba para los nombres
esc('hero.mp4',out,720,1280,25)
Image.fromarray(np.clip(out[0],0,255).astype(np.uint8)).save('hero-foto.webp',quality=84,method=6)
# Milka: video vertical sobre papel claro, bucle fundido
f=leer('Animar_pintura_en_acuarela_81379d76.mp4'); N=len(f); X=18; out2=[]
for i in range(X,N):
    v=f[i].astype(float)
    if i>=N-X: e=sm((i-(N-X))/X); v=v*(1-e)+f[i-(N-X)].astype(float)*e
    out2.append(cv2.resize(v,(540,960),interpolation=cv2.INTER_AREA))
esc('milka.mp4',out2,540,960,26)
Image.fromarray(np.clip(out2[0],0,255).astype(np.uint8)).save('assets/milka.webp',quality=84,method=6)
o=Image.new('RGB',(1300,560),(40,40,40))
for j,im in enumerate([out[0],out[len(out)//2],out[-1]]): o.paste(Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((300,533)),(j*305,0))
o.paste(Image.fromarray(np.clip(out2[len(out2)//2],0,255).astype(np.uint8)).resize((300,533)),(930,0)); o.save(S+'/r2.jpg',quality=90)
# página
p='index.html'; s=open(p,encoding='utf8').read()
def rr(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
assert 'class="hero-vid"' not in s
m=re.search(r'src="hero-foto\.webp\?v=(\d+)"([^>]*)>',s); assert m
s=s.replace(m[0],f'src="hero-foto.webp?v=9"{m[2]}>\n      <video class="hero-vid" src="hero.mp4?v=3" muted loop playsinline webkit-playsinline preload="metadata" aria-hidden="true" style="opacity:0"></video>',1)
s=re.sub(r'hero-foto\.webp\?v=\d+','hero-foto.webp?v=9',s)
rr('<div class="milka-foto"><img src="assets/milka.webp" alt="Milka, la chihuahua de Diana y Marco, con su collar" width="520" height="520" loading="lazy" onerror="this.parentNode.remove()"></div>',
   '<div class="milka-foto"><video id="milka-vid" src="milka.mp4" poster="assets/milka.webp" muted loop playsinline webkit-playsinline preload="none" aria-label="Milka, la chihuahua de Diana y Marco, con su collar"></video></div>')
i=s.rindex('</style>'); s=s[:i]+'''
/* 21-dic 19:05 · Milka animada */
.milka-foto{width:min(240px,62vw);padding:0;border-radius:46% 46% 44% 44%/40% 40% 48% 48%;overflow:hidden;background:#fbf7f3;box-shadow:0 0 0 8px rgba(251,247,243,.35),0 0 46px 14px rgba(251,247,243,.38)}
.milka-foto video{display:block;width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;--m:radial-gradient(ellipse 50% 50% at 50% 50%,#000 72%,transparent 100%);-webkit-mask-image:var(--m);mask-image:var(--m)}
'''+s[i:]
i=s.rindex('</body>'); s=s[:i]+'''<script>
/* Milka se mueve sólo mientras se ve */
(function(){var v=document.getElementById('milka-vid');if(!v||!('IntersectionObserver' in window))return;
  new IntersectionObserver(function(e){if(e[e.length-1].isIntersecting){v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()},{threshold:.15}).observe(v)})();
</script>
'''+s[i:]
open(p,'w',encoding='utf8',newline='\n').write(s)
