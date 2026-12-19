import re, io
P = 'index.html'
s = io.open(P, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:70], c)
    s = s.replace(a, b)

def cut(start, end, new=''):
    """reemplaza desde start (incl.) hasta end (excl.)"""
    global s
    i = s.index(start); j = s.index(end, i)
    assert s.count(start) == 1
    s = s[:i] + new + s[j:]

# ---- meta ----
rep('<title>Fernanda & Ricardo · 8 de Agosto 2026 · Saltillo</title>', '<title>Diana Laura & Marco Antonio · 7 de Agosto 2027 · Tulancingo</title>')
rep('Fernanda Ruiz & Ricardo Acosta · Nuestra Boda · Sábado, 8 de Agosto de 2026 · Saltillo, Coahuila', 'Diana Laura & Marco Antonio · Nuestra Boda · Sábado, 7 de Agosto de 2027 · Tulancingo, Hidalgo')
s = s.replace('Fernanda & Ricardo · 8 de Agosto 2026', 'Diana Laura & Marco Antonio · 7 de Agosto 2027')
s = s.replace('Nuestra Boda · Sábado, 8 de Agosto de 2026 · Saltillo, Coahuila', 'Nuestra Boda · Sábado, 7 de Agosto de 2027 · Tulancingo, Hidalgo')
s = s.replace('boda-fernanda-y-ricardo.vercel.app', 'boda-diana-laura-y-marco-antonio.vercel.app')

# ---- fuentes: Montserrat -> Inter Tight ----
rep('family=Montserrat:wght@400;500;600', 'family=Inter+Tight:wght@400;500;600;700')
s = s.replace("'Montserrat',system-ui,sans-serif", "'Inter Tight',system-ui,sans-serif")

# ---- audio / videos ajenos ----
rep('https://bsjoelxktbvlavfoozhk.supabase.co/storage/v1/object/public/fotos-clientes/audio/boda-fernanda-y-ricardo/cancion.mp3', 'cancion.mp3')
cut('  <video id="env-video"', '  <div id="env-hint">', '  <!-- SOBRE: video de apertura pendiente (prompt Flow). Sin video, abre con destello. -->\n')
cut('      <video class="hero-vid"', '    </div>\n    <div class="hero-bg-overlay">', '')

# ---- hero ----
rep('alt="Ilustración en acuarela del venio"', 'alt="Ilustración en acuarela de la hacienda"')
rep('<div class="hero-eyebrow" data-anim="hero-eyebrow">08 · Agosto · 2026</div>', '<div class="hero-eyebrow" data-anim="hero-eyebrow">07 · Agosto · 2027</div>')
rep('data-split="Fernanda"', 'data-split="Diana Laura"')
rep('data-split="Ricardo"', 'data-split="Marco Antonio"')
rep('<span>08</span><span class="sep">·</span><span>Agosto</span><span class="sep">·</span><span>2026</span>', '<span>07</span><span class="sep">·</span><span>Agosto</span><span class="sep">·</span><span>2027</span>')
rep('<div class="hero-place" data-anim="hero-place">Saltillo · Arteaga · Coahuila</div>', '<div class="hero-place" data-anim="hero-place">Tulancingo · Hidalgo</div>')

# ---- bienvenida: logo + chihuahua + frase literal del cliente ----
cut('      <div class="bienv-mono" aria-hidden="true">', '      <div class="eyebrow">Bienvenidos</div>',
    '      <div class="bienv-mono"><img class="bienv-logo" src="assets/logo-dm.webp" alt="Logo de Diana y Marco" onerror="this.remove()"><span class="bienv-mono-txt" aria-hidden="true">D<span>&amp;</span>M</span></div>\n'
    '      <img class="bienv-dog" src="chihuahua.webp" alt="Nuestra chihuahua">\n')
cut('      <h2>Con mucha <em>alegría</em></h2>', '    </div>\n  </section>',
    '      <h2>Nuestra <em>historia</em></h2>\n'
    '      <p class="bienv-text bienv-frase">&ldquo;Desde niños, nuestros corazones comenzaron a escribir esta historia; hoy, con el mismo amor y nuevos sueños, elegimos compartir la vida&rdquo;</p>\n')

# ---- quitar sección versículo (la frase del cliente va al inicio) ----
cut('  <!-- FRASE INICIAL -->', '  <!-- FECHA + FOTO EN ÓVALO -->', '')
cut('  const verseWords = splitToWords', "  gsap.fromTo('.verse-sig'", '')
s = re.sub(r"  gsap\.fromTo\('\.verse-sig'[^\n]*\n", '', s, count=1)

# ---- fecha + acuarela de los novios ----
rep('<div class="date-full">Sábado · 8 de Agosto de 2026</div>', '<div class="date-full">Sábado · 7 de Agosto de 2027</div>')
rep('<div class="soft-photo"><img src="foto1.webp" alt="Fernanda y Ricardo"></div>',
    '<div class="soft-photo"><img src="assets/acuarela-novios.webp" alt="Diana y Marco en acuarela" onerror="this.onerror=null;this.src=\'foto1.webp\'"></div>')

# ---- familia + padrinos ----
s = s.replace('<span class="mono-wm" aria-hidden="true">R &amp; F</span>', '<span class="mono-wm" aria-hidden="true">D &amp; M</span>')
rep('<div class="eyebrow">Con la bendición de</div>', '<div class="eyebrow">Con todo nuestro amor</div>')
i = s.index('<section class="section-surface familia">'); j = s.index('</section>', i)
fam = s[i:j]
fam = re.sub(r'(Padres de la novia</div>\s*<div class="familia-names">)[^<]*<br>[^<]*(</div>)', r'\1María Angélica Sánchez Licona<br>&amp; Misael Ríos Islas\2', fam)
fam = re.sub(r'(Padres del novio</div>\s*<div class="familia-names">)[^<]*<br>[^<]*(</div>)', r'\1Nohemi Torres Rodríguez<br>&amp; Marco Antonio Vargas Ramos\2', fam)
assert 'Misael' in fam and 'Nohemi' in fam
s = s[:i] + fam + s[j:]
pad = '''  <!-- PADRINOS -->
  <section class="section-surface padrinos">
    <div class="container" style="text-align:center">
      <div class="eyebrow">Nos acompañan</div>
      <h2>Nuestros <em>padrinos</em></h2>
      <div class="padrinos-grid">
        <div class="padrino-card" data-tilt><div class="padrino-tipo">Velación</div><div class="padrino-names">Mirna Roset Avalos Vega<br>&amp; Ernesto Torres Rodríguez</div></div>
        <div class="padrino-card" data-tilt><div class="padrino-tipo">Anillos</div><div class="padrino-names">Blanca Nathaly Sánchez García<br>&amp; Eric Román Vargas Tlacomulco</div></div>
        <div class="padrino-card" data-tilt><div class="padrino-tipo">Arras</div><div class="padrino-names">Sandra Torres Rodríguez</div></div>
        <div class="padrino-card" data-tilt><div class="padrino-tipo">Lazo</div><div class="padrino-names">Rosa Zambrano<br>&amp; Víctor Vargas Ramos</div></div>
      </div>
    </div>
  </section>
'''
rep('  <!-- PADRINOS: por confirmar (sección omitida hasta recibir datos del cliente) -->\n', pad)

# ---- ubicaciones ----
rep('<div class="locs-sub">Saltillo · Arteaga · Coahuila</div>', '<div class="locs-sub">Tulancingo · Hidalgo</div>')
rep('alt="Santuario de San Francisco de Asís en acuarela"', 'alt="Capilla de la Merced en acuarela"')
rep('<div class="loc-name">Santuario de San Francisco de Asís</div>', '<div class="loc-name">Capilla de la Merced</div>')
rep('<div class="loc-time">17:00</div>', '<div class="loc-time">12:00 p.m.</div>')
rep('<div class="loc-addr">Lic. Benito Juárez 594A<br>Zona Centro, 25000 · Saltillo, Coah.</div>', '<div class="loc-addr">Tulancingo de Bravo, Hidalgo</div>')
rep('https://maps.google.com/?cid=3488210108793462537', 'https://maps.app.goo.gl/kmSF59Uk5A6VjJU46')
rep('alt="Jardín y Salón Montecielo en acuarela"', 'alt="Hacienda Tres Alejandras en acuarela"')
rep('<div class="loc-name">Jardín &amp; Salón Montecielo</div>', '<div class="loc-name">Hacienda Tres Alejandras</div>')
rep('<span class="loc-sch-time">18:30</span><span class="loc-sch-ev">Ceremonia Civil</span>', '<span class="loc-sch-time">2:00 p.m.</span><span class="loc-sch-ev">Ceremonia civil</span>')
rep('<span class="loc-sch-time">19:30</span><span class="loc-sch-ev">Cóctel y Fotos</span>', '<span class="loc-sch-time">2:30 p.m.</span><span class="loc-sch-ev">Coctel</span>')
rep('<span class="loc-sch-time">21:00</span><span class="loc-sch-ev">Recepción</span>', '<span class="loc-sch-time">3:30 p.m.</span><span class="loc-sch-ev">Recepción</span>')
rep('<div class="loc-addr">Arteaga, 25354 · Coahuila</div>', '<div class="loc-addr">Tulancingo, Hidalgo</div>')
rep('https://maps.google.com/?cid=14833657692889864227', 'https://maps.app.goo.gl/ZZfbq8vEydXoqcXf8')

# ---- countdown ----
rep("new Date('2026-08-08T17:00:00-06:00')", "new Date('2027-08-07T12:00:00-06:00')")

# ---- hospedaje fuera (sin hoteles) ----
cut('  <!-- HOSPEDAJE -->', '  <section class="section-bg dress">', '<!--DRESS-->\n')
s = s.replace('<!--DRESS-->\n', '', 1)

# ---- no niños -> invitación personal e intransferible ----
i = s.index('  <section class="section-paper kids-policy">'); j = s.index('</section>', i) + len('</section>')
s = s[:i] + '''  <section class="section-paper kids-policy pase-personal">
    <div class="container">
      <div class="eyebrow">Invitación personal</div>
      <h2>Especialmente <em>para ti</em></h2>
      <p class="kids-text">Esta invitación es personal e intransferible: los pases son exclusivamente para las personas a quienes fue nombrada.</p>
    </div>
  </section>''' + s[j:]

# ---- regalos: solo lluvia de sobres (CLABE/mesas pendientes) ----
i = s.index('<section class="section-surface gifts"'); i = s.index('<div class="container">', i) + len('<div class="container">')
j = s.index('  </section>', i)
s = s[:i] + '''
      <!--C-SOBRES-->
      <div class="gifts-head">
        <div class="eyebrow">Mesa de regalos</div>
        <h2 style="margin-bottom:16px;">Un detalle <em>de corazón</em></h2>
        <p class="gifts-sub">Tu presencia es nuestro mejor regalo. Si deseas tener un detalle con nosotros, tendremos lluvia de sobres el día de la boda.</p>
      </div>
      <!-- PENDIENTE: mesa de regalos (Liverpool/Amazon) y CLABE si la pareja los comparte -->
    </div>
''' + s[j:]

# ---- RSVP deadline ----
rep('var DEADLINE  = new Date(2099, 11, 31, 23, 59, 59, 999);', 'var DEADLINE  = new Date(2027, 5, 30, 23, 59, 59, 999);')

# ---- footer / restos ----
rep('<div class="footer-names">Fernanda <span class="amp">&amp;</span> Ricardo</div>', '<div class="footer-names">Diana Laura <span class="amp">&amp;</span> Marco Antonio</div>')
rep('<div class="footer-date">08 · Agosto · 2026 · Saltillo, Coahuila</div>', '<div class="footer-date">07 · Agosto · 2027 · Tulancingo, Hidalgo</div>')
s = s.replace('<span class="itinerary-sub">Sábado, 8 de Agosto · 2026</span>', '<span class="itinerary-sub">Sábado, 7 de Agosto · 2027</span>')

# ---- paleta del cliente (los dos :root) + nombres en serif ----
s = s.replace('</style>', '''
/* === PALETA DIANA & MARCO (olivo · durazno · dorado) === */
:root{
  --bg:#f7ecdc;--surface:#f3e3c9;--paper:#fbf7f3;--taupe:#e9d6b8;
  --olive:#688237;--sage:#688237;--sage-deep:#3f5222;--sage-band:#3f5222;
  --accent:#688237;--accent-soft:#c1bc7a;--accent-deep:#3f5222;
  --gold:#D4AF37;--gold-soft:#e6cc7a;--gold-deep:#8a6d1a;
  --wine:#3f5222;--rust:#8a6d1a;--copper:#8a6d1a;--navy:#3f5222;
  --ink:#1c1c14;--ink-soft:#4a4a36;--champan:#F7E7CE;
  --sans:'Inter Tight',system-ui,sans-serif;
}
html{background:#fbf7f3}
/* Nombres SIEMPRE en serif legible (regla de la casa) */
html body .hero-name{font-family:var(--display)!important;font-style:italic!important;font-weight:500!important;font-size:clamp(50px,13vw,112px)!important;line-height:1.02!important;letter-spacing:-.01em}
html body .footer-names{font-family:var(--display)!important}
.bienv-logo{display:block;max-width:150px;max-height:150px;margin:0 auto 8px;object-fit:contain}
.bienv-mono:has(.bienv-logo) .bienv-mono-txt{display:none}
.bienv-frase{font-family:var(--display);font-style:italic;font-size:clamp(22px,5.4vw,30px)!important;line-height:1.5!important;color:var(--accent-deep)!important;max-width:560px}
.padrinos{padding:min(10vh,90px) 0}
.padrinos-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:720px;margin:40px auto 0}
.padrino-card{background:rgba(251,247,243,.72);border:1px solid var(--hair-gold);border-radius:14px;padding:26px 14px}
@media(max-width:420px){.padrinos-grid{grid-template-columns:1fr}}
</style>''', 1) if False else s
# (la paleta se agrega al final del ÚLTIMO <style>)
k = s.rindex('</style>')
s = s[:k] + '''
/* === PALETA DIANA & MARCO (olivo · durazno · dorado) === */
:root{
  --bg:#f7ecdc;--surface:#f3e3c9;--paper:#fbf7f3;--taupe:#e9d6b8;
  --olive:#688237;--sage:#688237;--sage-deep:#3f5222;--sage-band:#3f5222;
  --accent:#688237;--accent-soft:#c1bc7a;--accent-deep:#3f5222;
  --gold:#D4AF37;--gold-soft:#e6cc7a;--gold-deep:#8a6d1a;
  --wine:#3f5222;--rust:#8a6d1a;--copper:#8a6d1a;--navy:#3f5222;
  --ink:#1c1c14;--ink-soft:#4a4a36;--champan:#F7E7CE;
  --sans:'Inter Tight',system-ui,sans-serif;
}
html{background:#fbf7f3}
html body .hero-name{font-family:var(--display)!important;font-style:italic!important;font-weight:500!important;font-size:clamp(50px,13vw,112px)!important;line-height:1.02!important;letter-spacing:-.01em}
html body .footer-names{font-family:var(--display)!important}
.bienv-logo{display:block;max-width:150px;max-height:150px;margin:0 auto 8px;object-fit:contain}
.bienv-mono:has(.bienv-logo) .bienv-mono-txt{display:none}
.bienv-frase{font-family:var(--display);font-style:italic;font-size:clamp(22px,5.4vw,30px)!important;line-height:1.5!important;color:var(--accent-deep)!important;max-width:560px}
.padrinos{padding:min(10vh,90px) 0}
.padrinos-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:720px;margin:40px auto 0}
.padrino-card{background:rgba(251,247,243,.72);border:1px solid var(--hair-gold);border-radius:14px;padding:26px 14px}
@media(max-width:420px){.padrinos-grid{grid-template-columns:1fr}}
''' + s[k:]

# colores fijos de la base (ámbar/burdeos) -> paleta
for a, b in [('#cf8a1f', '#D4AF37'), ('207,138,31', '212,175,55'), ('#e0b25a', '#e6cc7a'), ('#9a5e12', '#8a6d1a'),
             ('#551029', '#3f5222'), ('#791a3d', '#3f5222'), ('#ad3e00', '#8a6d1a'), ('#d38301', '#D4AF37'),
             ('#3a1620', '#1c1c14'), ('#c9a044', '#c9a234'), ('#f5dfa0', '#f2dc8c'), ('201,160,68', '212,175,55')]:
    s = s.replace(a, b)

io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
left = [w for w in ['Fernanda', 'Ricardo', 'Saltillo', 'Coahuila', 'R&amp;F', 'R &amp; F', '2026'] if w in s]
print('restos:', left)
