import io,re,json
s=io.open('index.html',encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:60]; s=s.replace(a,b)
rep('<h2>Faltan <em>muy</em> poco</h2>','<h2>Falta <em>muy</em> poco</h2>')
# álbum estándar
i=s.index('<div class="album-wrap">'); j=s.index('</section>',i)
s=s[:i]+'''<div class="album-wrap">
        <p class="album-text">Ayúdanos a guardar cada momento: sube aquí las fotos que tomes durante el evento.</p>
        <div class="album-qr-box" data-fecha="2027-08-07">
          <div class="album-qr"><img src="qr-album.png" alt="Código QR del álbum de fotos" width="220" height="220"></div>
          <a class="album-btn" href="/album">Subir mis fotos</a>
        </div>
        <p class="album-aviso">El álbum de fotos se habilita el día del evento. Regresa aquí y sube todas tus fotos de la noche.</p>
      </div>
    </div>
  '''+s[j:]
css='''
/* === Ajustes de entrega === */
.section-bg,.section-surface,.section-paper{background-color:#fbf7f3!important}
.seam{display:none!important}
.date-full{letter-spacing:.1em!important;font-size:clamp(17px,4.6vw,26px)!important}
.album-qr-box{display:inline-flex;flex-direction:column;align-items:center;gap:16px;margin-top:8px}
.album-qr-box.bloqueado .album-qr img{filter:blur(7px);opacity:.75}
.album-qr-box.bloqueado .album-btn{pointer-events:none;opacity:.45}
.album-qr-box:not(.bloqueado) + .album-aviso{display:none}
.album-aviso{font-family:var(--serif);font-style:italic;font-size:16px;font-weight:500;color:var(--ink-soft);max-width:420px;margin:18px auto 0;line-height:1.6}
/* contador sobre seda clara: texto oscuro */
html body .countdown h2,html body .countdown .eyebrow{color:var(--accent-deep)!important;text-shadow:0 0 18px rgba(251,247,243,.9)}
html body .countdown .countdown-sub{color:var(--gold-deep)!important;text-shadow:0 0 14px rgba(251,247,243,.9)}
html body .countdown .cd-lbl{color:var(--accent-deep)!important;font-family:var(--sans)!important;font-size:11px!important;font-weight:600!important}
/* hero: nombres abajo sobre velo olivo que se funde al marfil */
html body .hero{background:transparent!important;align-items:flex-end!important;padding-bottom:110px}
html body .hero .hero-bg-wrap{-webkit-mask-image:linear-gradient(to bottom,#000 0%,#000 60%,rgba(0,0,0,.45) 84%,transparent 98%);mask-image:linear-gradient(to bottom,#000 0%,#000 60%,rgba(0,0,0,.45) 84%,transparent 98%)}
html body .hero .hero-bg-overlay{background:linear-gradient(to bottom,rgba(28,28,20,.38) 0%,rgba(28,28,20,0) 20%,rgba(63,82,34,0) 32%,rgba(63,82,34,.55) 56%,rgba(63,82,34,.86) 80%,rgba(63,82,34,0) 100%)!important}
html body .hero-name{text-shadow:0 2px 22px rgba(28,28,20,.45)}
html body .hero-frame,html body .hero-frame-corners{display:none}
'''
k=s.index('/* ── Menú abajo al centro'); s=s[:k]+css+s[k:]
js='''
/* ── Álbum bloqueado hasta el día del evento ── */
(function(){var box=document.querySelector('.album-qr-box');if(!box)return;var p=box.dataset.fecha.split('-');if(new Date()<new Date(+p[0],+p[1]-1,+p[2],0,0,0))box.classList.add('bloqueado');})();
'''
k=s.index('// ------ INDICADOR DESLIZA'); s=s[:k]+js+s[k:]
io.open('index.html','w',encoding='utf-8',newline='\n').write(s)
v={"redirects":[{"source":"/album","destination":"https://panel-invitados.vercel.app/subir/boda-diana-laura-y-marco-antonio","permanent":False}],"rewrites":[{"source":"/((?!album).*)","destination":"/index.html"}]}
json.dump(v,open('vercel.json','w'))
print('ok')
