# 22-dic · guirnaldas largas sin costura, fondo circular y cambios en index.html (la parte de página se corre UNA vez)
import sys,re,numpy as np
from PIL import Image
S=sys.argv[1]; pap=np.array([251,247,243.])
def largo(n,paso,copias):
    a=np.asarray(Image.open(f'fondos/{n}.webp').convert('RGB')).astype(float)/pap; H,W=a.shape[:2]; o=np.ones((H+paso*(copias-1),W,3))
    for i in range(copias): o[i*paso:i*paso+H]*=np.clip(a[:,::-1] if i%2 else a,0,1.02)   # como dos lavados de acuarela encimados
    im=Image.fromarray(np.clip(o*pap,0,255).astype(np.uint8)); im.save(f'fondos/{n}-largo.webp',quality=74,method=6); return im
A=[largo('jardin',905,3),largo('itinerario',900,3)]
c=np.asarray(Image.open('fondos/contador.webp').convert('RGB')).astype(float); H,W=c.shape[:2]; y0=(H-W)//2; q=c[y0:y0+W]; yy,xx=np.mgrid[:W,:W]; r=np.hypot(xx-W/2,yy-W/2)/(W/2); t=np.clip((r-.70)/.29,0,1); al=1-t*t*(3-2*t)
Image.fromarray(np.dstack([q,al*255]).astype(np.uint8),'RGBA').save('fondos/remolino.webp',quality=80,method=6)
o=Image.new('RGB',(900,760),(251,247,243)); x=0
for im in A: m=im.copy(); m.thumbnail((260,740)); o.paste(m,(x,0)); x+=m.width+20
m=Image.open('fondos/remolino.webp'); m.thumbnail((360,360)); o.paste(m,(x,0),m); o.save(S+'/largos.jpg')
p='index.html'; s=open(p,encoding='utf8').read()
def rr(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# vinil: había dos controles en el mismo botón (uno pausaba y el otro volvía a encender)
a=s.index("if(musicBtn){\n  musicBtn.addEventListener('click'"); b=s.index("// ------ SCROLL LIMIT",a); s=s[:a]+"// el toque para pausar/reproducir vive sólo en el bloque del sobre (dos controles se anulaban)\n\n"+s[b:]
# portada: la máscara queda fija y sólo se acerca la imagen
m=re.search(r'<div class="hero-bg-wrap">\n(.*?)\n    </div>',s,re.S); s=s.replace(m[0],'<div class="hero-bg-wrap"><div class="hero-zoom">\n'+m[1]+'\n    </div></div>',1)
rr('<img class="bienv-logo" src="assets/logo-dm.webp?v=4" alt="Logo de Diana y Marco" onerror="this.remove()">','<span class="dm-sello"><img class="bienv-logo" src="assets/logo-dm.webp?v=4" alt="Logo de Diana y Marco"><i class="dm-luz" aria-hidden="true"></i><i class="dm-chispa c1" aria-hidden="true"></i><i class="dm-chispa c2" aria-hidden="true"></i></span>')
rr('<div class="fondo f-contador una" aria-hidden="true"></div>','<div class="fondo f-contador una" aria-hidden="true"><i class="remolino"></i></div>')
i=s.rindex('</style>'); s=s[:i]+'''
/* 22-dic · junta limpia de la portada: el verde se deshace en 260px sobre el papel */
html body .hero{min-height:calc(100vh + 150px)!important;min-height:calc(100svh + 150px)!important;padding-bottom:236px!important;contain:none!important}
html body .hero .hero-bg-wrap{transform:none!important;overflow:hidden;inset:-20px 0 0 0!important;
  --m:linear-gradient(to bottom,#000 0,#000 calc(100% - 270px),rgba(0,0,0,.965) calc(100% - 243px),rgba(0,0,0,.88) calc(100% - 210px),rgba(0,0,0,.74) calc(100% - 178px),rgba(0,0,0,.56) calc(100% - 146px),rgba(0,0,0,.38) calc(100% - 114px),rgba(0,0,0,.21) calc(100% - 82px),rgba(0,0,0,.09) calc(100% - 50px),rgba(0,0,0,.02) calc(100% - 20px),transparent 100%);-webkit-mask-image:var(--m)!important;mask-image:var(--m)!important}
.hero-zoom{position:absolute;inset:0;transform:scale(1.09);transform-origin:46% 0}
@media (max-height:760px){html body .hero{padding-bottom:218px!important}.hero-zoom{transform:none}}
/* iniciales con brillo */
.dm-sello{position:relative;display:block;width:150px;height:150px;margin:0 auto 6px;color:inherit;padding:0!important}
html body .bienv-mono .dm-sello{font-size:0;padding:0}
.dm-sello .bienv-logo{margin:0!important}
.dm-luz{position:absolute;inset:0;-webkit-mask:url(assets/logo-oro.webp) center/100% 100% no-repeat;mask:url(assets/logo-oro.webp) center/100% 100% no-repeat;background:linear-gradient(112deg,rgba(255,250,225,0) 40%,rgba(255,247,205,.75) 46%,#fff 50%,rgba(255,247,205,.75) 54%,rgba(255,250,225,0) 60%) 130% 0/300% 100% no-repeat;animation:dmLuz 4.2s ease-in-out infinite}
@keyframes dmLuz{0%,12%{background-position:115% 0}62%,100%{background-position:-15% 0}}
.dm-chispa{position:absolute;width:46px;height:46px;margin:-23px;background:url(assets/flare-mini.webp) center/contain no-repeat;opacity:0;animation:dmChispa 4.2s ease-in-out infinite}
.dm-chispa.c1{left:37%;top:30%;animation-delay:.9s}.dm-chispa.c2{left:68%;top:37%;animation-delay:1.7s}
@keyframes dmChispa{0%,30%,100%{opacity:0;transform:scale(.3) rotate(0)}14%{opacity:1;transform:scale(1) rotate(35deg)}}
/* cuenta regresiva: el remolino gira */
html body .f-contador{background:none!important}
.remolino{position:absolute;left:50%;top:50%;width:max(660px,56vw);aspect-ratio:1;margin:calc(max(660px,56vw)/-2) 0 0 calc(max(660px,56vw)/-2);background:url(fondos/remolino.webp) center/100% 100% no-repeat;animation:gira 70s linear infinite}
@keyframes gira{to{transform:rotate(-360deg)}}
/* guirnaldas en su proporción real: una sola, larga y continua */
.f-jardin{background-image:url(fondos/jardin-largo.webp)}.f-itinerario{background-image:url(fondos/itinerario-largo.webp)}
@media (max-width:759px){html body .f-jardin,html body .f-itinerario{background-repeat:no-repeat;background-position:50% 0}}
html body .fondo.vivo{background-image:none}
html body .f-padres.vivo,html body .f-itinerario.vivo,html body .f-jardin.vivo{-webkit-mask-image:none;mask-image:none}
.f-lugares{opacity:.72}
@media (prefers-reduced-motion:reduce){.remolino,.dm-luz,.dm-chispa{animation:none!important}}
'''+s[i:]
i=s.rindex('</body>'); s=s[:i]+open('_src/bloques/fondos-vivos.html',encoding='utf8').read()+s[i:]
open(p,'w',encoding='utf8',newline='\n').write(s); print('ok')
