import re, io, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
B = '_src/bloques/'
s = io.open('index.html', encoding='utf-8').read()

def blk(n):
    t = io.open(B + n, encoding='utf-8').read()
    return t.split('\n', 1)[1]  # quita la línea INSERTAR

def replace_section(open_pat, new):
    """reemplaza la <section ...> que coincide con open_pat hasta su </section> (sin anidación)."""
    global s
    m = re.search(open_pat, s); assert m, open_pat
    assert len(re.findall(open_pat, s)) == 1, open_pat
    j = s.index('</section>', m.start()) + len('</section>')
    s = s[:m.start()] + new.strip() + s[j:]

def cut(a, b, new=''):
    global s
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j:]

# ---------- HTML ----------
# vinilo
i = s.index('<button class="vinyl-btn" id="music-btn"'); j = s.index('</button>', i) + len('</button>')
s = s[:i] + blk('C-vinilo.html').strip() + s[j:]
# galería, dress, rsvp, itinerario
replace_section(r'<section class="gallery"[^>]*>', blk('C-galeria.html'))
replace_section(r'<section class="section-bg dress">', blk('C-dresscode.html'))
replace_section(r'<section class="section-bg rsvp" id="rsvp"[^>]*>', blk('C-rsvp.html'))
replace_section(r'<section id="siti"[^>]*>', blk('D-itinerario.html'))
# sobres
s = s.replace('<!--C-SOBRES-->', blk('C-sobres.html').strip(), 1)
m = re.search(r'<section class="section-surface gifts"[^>]*>', s)
s = s[:m.end()] + '\n    <div class="sb-rain" id="sb-rain" aria-hidden="true"></div>' + s[m.end():]
# hero
h = blk('D-hero.html')
names = re.findall(r'<span class="hero-name-[pl]">.*</span>', h)
assert len(names) == 2
s = re.sub(r'<span class="hero-name-p" data-split="[^"]*"></span>', names[0], s, count=1)
s = re.sub(r'<span class="hero-name-l" data-split="[^"]*"></span>', names[1], s, count=1)
capas = h.split('<!-- (B) capas de portada -->', 1)[1].strip()
s = s.replace('<div class="hero-frame-corners"></div>', '<div class="hero-frame-corners"></div>\n    ' + capas, 1)

SEC = {
    '.bienvenida': r'<section class="[^"]*\bbienvenida\b[^"]*"[^>]*>',
    '.familia': r'<section class="[^"]*\bfamilia\b[^"]*"[^>]*>',
    '.padrinos': r'<section class="[^"]*\bpadrinos\b[^"]*"[^>]*>',
    '.locs': r'<section class="[^"]*\blocs\b[^"]*"[^>]*>',
    '.countdown': r'<section class="[^"]*\bcountdown\b[^"]*"[^>]*>',
    '#siti': r'<section id="siti"[^>]*>',
    '.dress': r'<section [^>]*id="dresscode"[^>]*>',
    '.gifts': r'<section class="[^"]*\bgifts\b[^"]*"[^>]*>',
    '.album': r'<section class="[^"]*\balbum\b[^"]*"[^>]*>',
    '.rsvp': r'<section [^>]*id="rsvp"[^>]*>',
    '.pase': r'<section class="[^"]*\bpase-personal\b[^"]*"[^>]*>',
}
def after_open(key, html):
    global s
    m = re.search(SEC[key], s); assert m, key
    s = s[:m.end()] + '\n    ' + html + s[m.end():]

def add_attr(key, attr):
    global s
    m = re.search(SEC[key], s); assert m, key
    tag = m.group(0)
    if attr.split('=')[0] in tag: return
    s = s[:m.start()] + tag[:-1] + ' ' + attr + '>' + s[m.end():]

# elemento vivo (kv) -> primero, luego adornos, luego tintas (quedan tinta, adorno, kv)
kv_l = '<div class="kv kv-l kv-t" aria-hidden="true"><canvas class="kv-c" width="240" height="240"></canvas></div>'
kv_r = '<div class="kv kv-r kv-b kv-flip" aria-hidden="true"><canvas class="kv-c" width="240" height="240"></canvas></div>'
for k, v in [('.bienvenida', kv_l), ('.familia', kv_r), ('.countdown', kv_l.replace('kv-t', 'kv-b')), ('.dress', kv_r.replace('kv-b', 'kv-t')), ('.gifts', kv_l)]:
    after_open(k, v)

def pairs(name):
    t = blk(name)
    return re.findall(r'<!-- EN: (\S+)[^>]*-->\s*\n(<[^\n]+>)', t)
for k, v in pairs('A-adornos.html'):
    after_open(k, v)
for k, v in pairs('A-tintas.html'):
    after_open(k, v)

# uniones: velo y seda alternada
for k in ['.locs', '.gifts', '.album']:
    add_attr(k, 'data-lp-union="velo"')
for k in ['.padrinos', '.countdown', '.pase']:
    after_open(k, '<canvas class="lp-seda" aria-hidden="true"></canvas>')
    m = re.search(SEC[k], s); tag = m.group(0)
    s = s.replace(tag, tag[:-1] + ' style="position:relative;isolation:isolate">' if 'style=' not in tag else tag, 1)

# ---------- JS ----------
cut('// ------ RSVP · PANEL INTEGRATION', '// ------ SPLIT helpers', blk('C-rsvp.js').strip() + '\n\n')
cut('// ------ ITINERARIO (compacto)', '// ------ LIGHTBOX', '')
cut('// ------ GIFTS / LLUVIA DE SOBRES', '// ------ CLABE COPY', '')
hj = blk('D-hero.js')
p_line = re.search(r'const pChars = [^\n]+', hj).group(0); l_line = re.search(r'const lChars = [^\n]+', hj).group(0)
s, n1 = re.subn(r"const pChars = splitToChars\(document\.querySelector\('\.hero-name-p'\)\);", p_line, s)
s, n2 = re.subn(r"const lChars = splitToChars\(document\.querySelector\('\.hero-name-l'\)\);", l_line, s)
assert n1 == 1 and n2 == 1, (n1, n2)
hero_rest = hj.split(l_line, 1)[1]
js_tail = '\n'.join([hero_rest, blk('C-galeria.js'), blk('C-sobres.js'), blk('C-dresscode.js'), blk('C-vinilo.js'),
                     blk('D-brillo.js'), blk('D-itinerario.js'), blk('D-vivo.js'),
                     "try{initBrillo()}catch(e){console.error(e)}\ntry{initItinerario()}catch(e){console.error(e)}\ntry{initVivo()}catch(e){console.error(e)}\n"])
k = s.index('// ------ INDICADOR DESLIZA')
s = s[:k] + js_tail + '\n' + s[k:]
k = s.rindex('</body>')
s = s[:k] + '<script>\n' + blk('E-luz.js') + '\n</script>\n' + s[k:]

# ---------- CSS ----------
css = '\n'.join(blk(n) for n in ['E-luz.css', 'A-tintas.css', 'A-adornos.css', 'C-galeria.css', 'C-vinilo.css', 'C-sobres.css',
                                   'C-dresscode.css', 'C-rsvp.css', 'D-hero.css', 'D-brillo.css', 'D-itinerario.css', 'D-vivo.css'])
k = s.index('/* === PALETA DIANA & MARCO')
s = s[:k] + css + '\n' + s[k:]

io.open('index.html', 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(s))
