import io, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
s = io.open('index.html', encoding='utf-8').read()
assert 'id="dm-menu-btn"' not in s

html = '''
<button id="dm-menu-btn" type="button" aria-label="Abrir menú" aria-expanded="false"><span class="dmm-lines"><i></i><i></i><i></i></span><span class="dmm-txt">Menú</span></button>
<nav id="dm-menu" aria-hidden="true">
  <button id="dm-menu-x" type="button" aria-label="Cerrar menú">&times;</button>
  <div class="dmm-rule"></div>
  <ul>
    <li><a data-go=".hero">Inicio</a></li>
    <li><a data-go=".bienvenida">Nuestra historia</a></li>
    <li><a data-go=".familia">Padres y padrinos</a></li>
    <li><a data-go=".locs">Ceremonia y recepción</a></li>
    <li><a data-go="#siti">Itinerario</a></li>
    <li><a data-go="#dresscode">Código de vestimenta</a></li>
    <li><a data-go="#galeria">Galería</a></li>
    <li><a data-go=".gifts">Regalos</a></li>
    <li><a data-go=".album">Álbum</a></li>
    <li class="dmm-rsvp"><a data-go="#rsvp">Confirmar asistencia</a></li>
  </ul>
  <div class="dmm-rule"></div>
</nav>
'''
css = '''
/* ── Menú abajo al centro + flotantes (principal §4) ── */
#scroll-hint{display:none!important}
#dm-menu-btn{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(18px + env(safe-area-inset-bottom));z-index:900;height:46px;padding:0 20px;display:flex;align-items:center;gap:10px;border-radius:999px;background:rgba(251,247,243,.72);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border:1px solid rgba(212,175,55,.75);box-shadow:0 6px 22px rgba(63,82,34,.16);color:var(--accent-deep);font-family:var(--sans);font-size:11px;font-weight:600;letter-spacing:.32em;text-transform:uppercase;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .8s ease}
#dm-menu-btn.on{opacity:1;pointer-events:auto}
.dmm-lines{display:flex;flex-direction:column;gap:4px}.dmm-lines i{display:block;width:16px;height:1px;background:currentColor}
.dmm-lines i:nth-child(2){width:11px}
#dm-menu{position:fixed;inset:0;z-index:1000;background:#fbf7f3;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;opacity:0;pointer-events:none;transition:opacity .45s ease;padding:40px 24px}
#dm-menu.open{opacity:1;pointer-events:auto}
#dm-menu ul{list-style:none;text-align:center;display:flex;flex-direction:column;gap:14px}
#dm-menu a{font-family:var(--display);font-style:italic;font-weight:500;font-size:clamp(22px,6vw,30px);color:var(--accent-deep);cursor:pointer;text-decoration:none}
.dmm-rule{width:120px;height:1px;background:linear-gradient(90deg,transparent,#D4AF37,transparent)}
#dm-menu-x{position:absolute;top:calc(14px + env(safe-area-inset-top));right:16px;width:44px;height:44px;border:0;background:none;font-size:30px;font-weight:300;color:var(--accent-deep);cursor:pointer;line-height:1}
.vn-btn{opacity:0;transition:opacity .8s ease}.vn-btn.on{opacity:1}
footer{padding-bottom:110px!important}
'''
js = '''
/* ── Menú ── */
(function(){
  var btn=document.getElementById('dm-menu-btn'),nav=document.getElementById('dm-menu'),x=document.getElementById('dm-menu-x');
  function show(o){nav.classList.toggle('open',o);nav.setAttribute('aria-hidden',!o);btn.setAttribute('aria-expanded',o);}
  btn.addEventListener('click',function(){show(true)});x.addEventListener('click',function(){show(false)});
  nav.querySelectorAll('a[data-go]').forEach(function(a){a.addEventListener('click',function(){
    var t=document.querySelector(a.dataset.go);show(false);
    if(t){setTimeout(function(){window.scrollTo({top:t.getBoundingClientRect().top+scrollY-10,behavior:'smooth'})},120)}});});
  var r=document.getElementById('rsvp');var li=nav.querySelector('.dmm-rsvp');
  function chk(){if(li)li.style.display=(r&&getComputedStyle(r).display!=='none')?'':'none'}chk();setTimeout(chk,4000);
  window.__dmShowFloat=function(){btn.classList.add('on');var v=document.getElementById('music-btn');if(v)v.classList.add('on');};
})();
'''
auto = io.open('../boda-guadalupe-y-luis-alberto/_src/bloques/P-autoscroll.js', encoding='utf-8').read().split('\n', 1)[1]
auto = auto.replace("['#hero', '#gallery', '#countdown', '#itinerary']", "['.hero', '#galeria', '.countdown', '#siti']").replace('#navBtn', '#dm-menu-btn')

k = s.index('<div class="wrap">'); s = s[:k] + html + s[k:]
k = s.rindex('</style>'); s = s[:k] + css + s[k:]
k = s.index('// ------ INDICADOR DESLIZA'); s = s[:k] + js + '\n' + s[k:]
k = s.rindex('</body>'); s = s[:k] + auto + '\n' + s[k:]
# arrancar flotantes + recorrido al abrir la invitación
n = s.count('function launchInvitation(){')
assert n == 1, n
s = s.replace('function launchInvitation(){', 'function launchInvitation(){\n  setTimeout(function(){window.__dmShowFloat&&window.__dmShowFloat();window.__startAutoScroll&&window.__startAutoScroll();},900);', 1)
io.open('index.html', 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
