# Aplica los cambios del 21-dic sobre index.html. Se corre UNA vez (partiendo del commit 200c9c4).
import re
p='index.html'; s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
def bloque(ini,fin,nuevo):
    global s
    assert s.count(ini)==1,(s.count(ini),ini); a=s.index(ini); b=s.index(fin,a)+len(fin); s=s[:a]+nuevo+s[b:]
# hero
bloque('<span class="hero-name-p">','Marco Antonio</span></span></span>','<span class="hero-name-p" data-t="Diana Laura">Diana Laura</span>\n        <span class="hero-and">&amp;</span>\n        <span class="hero-name-l" data-t="Marco Antonio">Marco Antonio</span>')
# foto
r('''<div class="soft-photo"><img src="assets/acuarela-novios.webp" alt="Diana y Marco en acuarela" onerror="this.onerror=null;this.src='foto1.webp'"></div>''','<div class="soft-photo"><img src="foto1.webp" alt="Diana y Marco"></div>')
# padrinos
P=[('velacion','Velación','Mirna Roset Avalos Vega<br>&amp; Ernesto Torres Rodríguez'),('anillos','Anillos','Blanca Nathaly Sánchez García<br>&amp; Eric Román Vargas Tlacomulco'),('arras','Arras','Sandra Torres Rodríguez'),('lazo','Lazo','Rosa Zambrano<br>&amp; Víctor Vargas Ramos')]
g=re.search(r'<div class="padrinos-grid">.*?\n      </div>',s,re.S); assert g
for x in P: assert x[2] in g[0]
s=s.replace(g[0],'<div class="pn-stage" id="pn-stage">\n'+'\n'.join(f'        <article class="pn"><span class="pn-nube" aria-hidden="true"></span><img class="pn-ic" src="assets/ic-p-{a}.webp" alt=""><div class="pn-tipo">{b}</div><div class="pn-n">{c}</div></article>' for a,b,c in P)+'\n      </div>\n      <div class="pn-dots" id="pn-dots"></div>')
# contador
g=re.search(r'<div class="countdown-grid" id="cd">.*?Segundos</div></div>\n      </div>',s,re.S); assert g
s=s.replace(g[0],'''<div class="wc" id="cd"><canvas id="wc-c" aria-hidden="true"></canvas><div class="wc-mid"><div class="wc-num" id="cd-d">000</div><div class="wc-lbl">Días</div></div></div>
      <div class="wc-row"><div><div class="wc-num" id="cd-h">00</div><div class="wc-lbl">Horas</div></div><div><div class="wc-num" id="cd-m">00</div><div class="wc-lbl">Minutos</div></div><div><div class="wc-num" id="cd-s">00</div><div class="wc-lbl">Segundos</div></div></div>''')
bloque("  gsap.fromTo(el,{rotateX:0},{rotateX:-90","  }});\n","  gsap.to(el,{opacity:.15,duration:.16,onComplete:()=>{el.textContent=newVal;gsap.to(el,{opacity:1,duration:.4,ease:'power2.out'})}});\n")
bloque("gsap.fromTo('.cd-block'","}});\n","gsap.fromTo('.wc',{opacity:0,scale:.9,rotate:-14},{opacity:1,scale:1,rotate:0,duration:1.6,ease:'power3.out',scrollTrigger:{trigger:'.wc',start:'top 85%'}});\n")
bloque("gsap.fromTo('.padrino-card'","}});\n","")
# confirmacion
esq='<svg class="rj-c rj-{}" viewBox="0 0 52 52" fill="none" aria-hidden="true"><path d="M2 50 L2 2 L50 2" stroke="var(--gold)" stroke-width=".9" opacity=".6"/><circle cx="2" cy="2" r="2.5" fill="var(--gold)" opacity=".5"/></svg>'
orn='<svg class="rj-orn" viewBox="0 0 320 56" fill="none" aria-hidden="true"><g stroke="var(--gold)" stroke-width=".9" opacity=".8" fill="none"><path d="M18 28 Q50 10 82 28 Q106 42 130 28"/><path d="M190 28 Q214 42 238 28 Q270 10 302 28"/><circle cx="160" cy="28" r="5.5"/><circle cx="160" cy="28" r="2" fill="var(--gold)" stroke="none"/><path d="M148 28 L154 28" opacity=".5"/><path d="M166 28 L172 28" opacity=".5"/><path d="M154 20 Q160 13 166 20" opacity=".55"/><path d="M154 36 Q160 43 166 36" opacity=".55"/></g></svg>'
r('  <div class="rv-wrap">','  <div class="rj-card">\n    '+''.join(esq.format(x) for x in('tl','tr','bl','br'))+'\n  <div class="rv-wrap">\n    '+orn)
bloque('<h2 class="rv-title">RSVP</h2>','30 de junio de 2027</p>','<h2 class="rv-title">Tu presencia lo es <em>todo</em></h2>\n    <p class="rj-text">Por favor confirma tu asistencia antes del <strong>30 de junio de 2027</strong>. Nos hará muy felices saber que estarás ahí.</p>\n    <div class="rj-div"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 21.593c-5.63-5.539-11-10.297-11-14.402 0-3.791 3.068-5.191 5.281-5.191 1.312 0 4.151.501 5.719 4.457 1.59-3.968 4.464-4.447 5.726-4.447 2.54 0 5.274 1.621 5.274 5.181 0 4.069-5.136 8.625-11 14.402z"/></svg></div>')
r('<p class="rv-feedback" id="rsvp-feedback" role="status" aria-live="polite"></p>\n  </div>','<p class="rv-feedback" id="rsvp-feedback" role="status" aria-live="polite"></p>\n    <div class="rj-limite"><svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10 10-4.5 10-10S17.5 2 12 2zm.5 5v5.25l4.5 2.67-.75 1.23L11 13V7h1.5z"/></svg>Fecha límite · 30 de junio</div>\n  </div>\n  </div>')
# footer
r('  <footer>\n','  <footer>\n    <div class="ft-pozo" aria-hidden="true"><i class="z1"></i><i class="z2"></i><i class="z3"></i></div>\n')
r('<div class="footer-names">Diana Laura <span class="amp">&amp;</span> Marco Antonio</div>','<div class="footer-names"><span>Diana Laura</span><span class="amp">&amp;</span><span>Marco Antonio</span></div>')
r("{opacity:1,letterSpacing:'.5em',duration:1.2,scrollTrigger:{trigger:'.footer-date'","{opacity:1,letterSpacing:'.12em',duration:1.2,scrollTrigger:{trigger:'.footer-date'")
# css y js
i=s.rindex('</style>'); s=s[:i]+open('_src/bloques/21-cambios.css',encoding='utf8').read()+s[i:]
i=s.rindex('</body>'); s=s[:i]+open('_src/bloques/21-cambios.js.html',encoding='utf8').read()+s[i:]
open(p,'w',encoding='utf8',newline='\n').write(s); print('ok')
