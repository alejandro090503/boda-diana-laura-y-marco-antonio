# Coloca los recursos de acuarela en index.html. Se corre UNA vez (desde b1506b9).
import re
p='index.html'; s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def fuera(rx,n):
    global s
    s,k=re.subn(rx,'',s); assert k==n,(k,rx)
# fondos viejos fuera
fuera(r'    <div class="ink-bg[^\n]*\n',8); fuera(r'    <canvas class="lp-seda" aria-hidden="true"></canvas>\n',3); fuera(r'    <div class="kv kv-[^\n]*\n',6 if s.count('<div class="kv kv-')==6 else s.count('<div class="kv kv-')); fuera(r'    <img class="adorno [^\n]*\n',5)
def fondo(abre,clase,extra=''): 
    global s
    assert s.count(abre)==1,(s.count(abre),abre); s=s.replace(abre,abre+f'\n    <div class="fondo {clase}" aria-hidden="true"></div>'+extra)
def rama(n,st): return f'\n    <img class="rama" src="assets/{n}.webp" alt="" aria-hidden="true" loading="lazy" decoding="async" style="{st}">'
fondo('<section class="section-paper bienvenida">','f-bienvenida una')
fondo('<section class="section-paper date-statement" style="text-align:center">','f-dia una',rama('ramo-peonias','width:46%;max-width:220px;left:-9%;bottom:-20px')+rama('rama-olivo','width:44%;max-width:230px;right:-8%;top:10px'))
fondo('<section class="section-surface familia">','f-padres una')
fondo('<section class="section-surface padrinos" style="position:relative;isolation:isolate">','f-padrinos')
fondo('<section class="section-surface locs" data-lp-union="velo">','f-lugares')
fondo('<section class="section-bg countdown" style="position:relative;isolation:isolate">','f-contador una')
fondo('<section id="siti" class="sit-sec" data-lp-union="velo">','f-itinerario')
fondo('<section class="section-bg dc" id="dresscode" aria-label="Código de vestimenta">','f-velos')
fondo('<section class="gx" id="galeria" aria-label="Galería de fotos">','f-velos esp',rama('rama-olivo','width:42%;max-width:240px;right:-7%;top:0')+rama('rama-eucalipto','width:42%;max-width:240px;left:-7%;bottom:0'))
fondo('<section class="section-paper kids-policy pase-personal" style="position:relative;isolation:isolate">','f-dia una')
r('      <div class="eyebrow">Invitación personal</div>','      <img class="ramo-c" src="assets/ramo-rosas.webp" alt="" aria-hidden="true" loading="lazy">\n      <div class="eyebrow">Invitación personal</div>')
m=re.search(r'<section class="section-surface gifts"[^>]*>',s); fondo(m[0],'f-jardin')
fondo('<section class="section-bg album" data-lp-union="velo">','f-bienvenida una esp')
m=re.search(r'<section class="section-bg rv" id="rsvp"[^>]*>',s); fondo(m[0],'f-jardin')
# portada
r('alt="Ilustración en acuarela de la hacienda" fetchpriority="high" loading="eager">','alt="Hacienda Tres Alejandras en acuarela" fetchpriority="high" loading="eager">\n      <video class="hero-vid" src="hero.mp4" muted loop playsinline webkit-playsinline preload="metadata" aria-hidden="true" style="opacity:0"></video>')
r('src="hero-foto.webp"','src="hero-foto.webp?v=3"'); r('href="hero-foto.webp"','href="hero-foto.webp?v=3"')
fuera(r'    <canvas class="lp-caida" data-sprites="assets/caida-1\.webp,assets/caida-2\.webp" aria-hidden="true"></canvas>\n',1)
a=s.index("    try{ hv.currentTime = 0; }catch(e){}"); b=s.index("  })();",a)
s=s[:a]+'''    hv.addEventListener('playing', function(){ gsap.to(hv,{opacity:1,duration:.8}); }, {once:true});
    var p = hv.play(); if(p && p.catch) p.catch(function(){});
    // fuera de pantalla no gasta batería
    new IntersectionObserver(function(e){ if(e[e.length-1].isIntersecting){ var q=hv.play(); if(q&&q.catch) q.catch(function(){}); } else hv.pause(); },{threshold:.02}).observe(hv);
'''+s[b:]
r("gsap.to('.hero-bg',{yPercent:5,","gsap.to('.hero-bg,.hero-vid',{yPercent:4,")
# sobre
r('  <!-- SOBRE: video de apertura pendiente (prompt Flow). Sin video, abre con destello. -->','  <video id="env-video" src="sobre.mp4" muted playsinline webkit-playsinline preload="auto" aria-hidden="true"></video>')
r('sobre.webp?v=2','sobre.webp?v=3'); r('og-image.jpg?v=2','og-image.jpg?v=3',2)
r("const VIDEO_CUT = 7.2; // segundos máximos del video (dura 8s)","const VIDEO_CUT = 4.9; // la luz ya cubre todo (el video dura 5.4s)")
r("          envVideo.pause();\n          envVideo.removeEventListener('timeupdate', onTick);","          envVideo.removeEventListener('timeupdate', onTick);")
r("gsap.to(envFlash,{opacity:1,duration:1.4,","gsap.to(envFlash,{opacity:1,duration:.7,")
r("      gsap.to(envImage,{opacity:0,duration:.4});\n      gsap.to(envVideo,{opacity:1,duration:.4});","      gsap.to(envVideo,{opacity:1,duration:.4});\n      setTimeout(triggerFlash,9000); // red lenta: nunca se queda atorado")
# foto
r('<div class="soft-photo"><img src="foto1.webp" alt="Diana y Marco"></div>','<div class="soft-photo"><video id="foto-dia" src="foto.mp4" poster="foto-acuarela.webp" muted playsinline webkit-playsinline preload="auto" aria-label="Diana y Marco: su acuarela se convierte en la foto real"></video></div>')
# iconos
for a,b in(('ic-church.webp','misa'),('ic-rings.webp','civil'),('ic-cocktail.webp','coctel'),('ic-plate.webp','comida')): r(f'src="{a}"',f'src="assets/it-{b}.webp"')
sv=re.findall(r'<svg viewBox="0 0 48 48" class="sit-svg".*?</svg>',s); assert len(sv)==2
for x,n in zip(sv,('recepcion','fiesta')): r(x,f'<img class="sit-ic" src="assets/it-{n}.webp" alt="" aria-hidden="true">')
for n in('velacion','anillos','arras','lazo'): r(f'assets/ic-p-{n}.webp',f'assets/pa-{n}.webp')
r('src="caballero.png" alt="Caballero en traje formal" width="300" height="610"','src="caballero.webp" alt="Caballero en traje formal" width="301" height="998"'); r('src="dama.png" alt="Dama en vestido formal" width="248" height="604"','src="dama.webp" alt="Dama en vestido de gala" width="330" height="975"')
r('src="iglesia.webp"','src="iglesia.webp?v=2"'); r('src="salon.webp"','src="salon.webp?v=2"')
r('src="assets/aguja.webp"','src="assets/brazo.webp"')
# corona del contador con pétalos y hojas de la lámina
a=s.index("    COL.forEach(function(k,n){var s=document.createElement('canvas')"); b=s.index("    function talla()",a)
s=s[:a]+"    var hoja=new Image();hoja.onload=function(){for(var n=0;n<8;n++){var q=document.createElement('canvas');q.width=80;q.height=150;q.getContext('2d').drawImage(hoja,n*80,0,80,150,0,0,80,150);sp.push(q)}if(W)pinta()};hoja.src='assets/petalos.webp';\n"+s[b:]
r("    /* pétalo de acuarela: lavados translúcidos encimados, con borde de pigmento */\n","    /* pétalos y hojas pintados en acuarela */\n")
s=re.sub(r",COL=\[\[104.*?\]\];",";",s,count=1); r("function petalo(s,i,t,an,lar,r0,al,es,fuera){if(al<=.004)return;","function petalo(s,i,t,an,lar,r0,al,es,fuera){if(al<=.004||!s)return;")
# css y js
i=s.rindex('</style>'); s=s[:i]+open('_src/bloques/acuarela.css',encoding='utf8').read()+s[i:]
i=s.rindex('</body>'); s=s[:i]+'''<script>
/* la acuarela se vuelve foto al llegar; tocar la repite */
(function(){var v=document.getElementById('foto-dia');if(!v)return;var hecho=false;
  function ir(){try{v.currentTime=0}catch(e){}var p=v.play();if(p&&p.catch)p.catch(function(){v.poster='foto-real.webp';v.load()})}
  new IntersectionObserver(function(e){if(e[e.length-1].isIntersecting&&!hecho){hecho=true;setTimeout(ir,900)}},{threshold:.6}).observe(v);
  v.addEventListener('click',ir)})();
</script>
'''+s[i:]
open(p,'w',encoding='utf8',newline='\n').write(s); print('ok')
