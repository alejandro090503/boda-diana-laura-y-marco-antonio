import re
p='index.html'; s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('<h2>Especialmente <em>para ti</em></h2>','<h2>Especialmente<br><em>para ti</em></h2>')
r('class="fondo f-padres una"','class="fondo f-padres"')
r('src="iglesia.webp?v=2"','src="iglesia.webp?v=2" width="895" height="1120"'); r('src="salon.webp?v=2"','src="salon.webp?v=2" width="900" height="780"')
r('class="ramo-c" src="assets/ramo-rosas.webp"','class="ramo-c" width="495" height="500" src="assets/ramo-rosas.webp"')
r("    gsap.to(envHint,{opacity:0,duration:.25});","    envHint.style.transition='opacity .25s';envHint.style.setProperty('opacity','0','important');setTimeout(function(){envHint.style.setProperty('display','none','important')},300);")
i=s.rindex('</style>'); s=s[:i]+'''
/* 21-dic · legibilidad sobre la acuarela */
#env-flash{background:#fbf7f3!important}
html body #env-hint{top:68%!important;bottom:auto!important;padding:13px 20px!important;border-radius:40px;background:radial-gradient(closest-side,rgba(251,247,243,.96),rgba(251,247,243,.8) 65%,rgba(251,247,243,0))}
html body #env-hint .eh-txt{color:#3f5222!important;font-size:13px!important;letter-spacing:.24em!important;text-shadow:none!important;white-space:nowrap}
html body .hero{min-height:calc(100vh + 10px)!important;min-height:calc(100svh + 10px)!important;padding-bottom:164px!important}
html body .hero .hero-bg-wrap{inset:-190px 0 0 0!important}
html body .hero-invitation{font-size:30px!important;margin:0 0 2px!important;opacity:1;color:#fff!important;text-shadow:0 0 10px rgba(40,52,20,.8),0 1px 3px rgba(40,52,20,.6)!important}
@media (max-width:759px){
  html body .f-padres{background-size:100% auto;background-repeat:no-repeat;background-position:50% 0}
  html body .f-jardin{background-size:128% auto}
  html body .f-itinerario{background-size:126% auto}
  .gifts .gifts-sub,.gifts .container>p{max-width:272px!important;margin-left:auto!important;margin-right:auto!important}
}
.f-lugares{opacity:.6}
.locs .locs-sub{color:var(--accent-deep)!important;font-weight:600}
.locs .loc-time{color:#6d5410!important}
'''+s[i:]
s=s.replace('hero-foto.webp?v=3','hero-foto.webp?v=4')
open(p,'w',encoding='utf8',newline='\n').write(s)
