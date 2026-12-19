"""Modulo A: tintas, flares, adornos difuminados y sprites de caida (Diana Laura & Marco Antonio)."""
import os, glob, io, numpy as np
from PIL import Image, ImageFilter
R = 'C:/Users/aleja/boda-diana-laura-y-marco-antonio/'
A, INK = R + 'assets/', R + 'ink/'
H = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float) / 255

# ---------- 1. TINTAS ----------
stops = [H(c) for c in ('#fbf7f3', '#f7ecdc', '#f3dcbc', '#c1bc7a', '#688237', '#3f5222')]
pos = np.array([1.0, .82, .62, .42, .22, 0.0])  # luminosidad de cada parada
GOLD, BRILLO = H('#D4AF37'), H('#f2dc8c')
def tinta(name):
    im = Image.open(f'C:/Users/aleja/save-the-date-lekshmy-jaylin/ink-{name}.jpg').convert('L')
    L = np.asarray(im, float) / 255
    L = (L - L.min()) / (L.max() - L.min() + 1e-6)
    order = np.argsort(pos); p = pos[order]
    rgb = np.dstack([np.interp(L, p, np.array(stops)[order][:, k]) for k in range(3)])
    bl = np.asarray(im.filter(ImageFilter.GaussianBlur(5)), float) / 255
    vena = np.clip(np.abs(bl - np.asarray(im, float) / 255) * 6, 0, 1)[..., None]
    metal = GOLD * (1 - vena) + BRILLO * vena
    rgb = rgb * (1 - .85 * vena) + metal * (.85 * vena)
    out = Image.fromarray((rgb.clip(0, 1) * 255).astype('uint8'))
    for q in (96, 92, 88, 84, 80, 72, 64):
        b = io.BytesIO(); out.save(b, 'WEBP', quality=q, method=6)
        if b.tell() < 118000: break
    open(INK + f'ink-{name}.webp', 'wb').write(b.getvalue())
    print('ink', name, b.tell() // 1024, 'KB q', q)
for n in ('hero', 'top', 'oval', 'corner', 'footer'): tinta(n)

# ---------- 2. FLARES ----------
BLANCO = np.array([1, 1, 1.]); CHAMP = H('#F7E7CE'); DUR = H('#f3dcbc'); ORO = H('#f2dc8c')
def rej(n):
    c = (n - 1) / 2; y, x = np.mgrid[0:n, 0:n]; return (x - c) * 512 / n, (y - c) * 512 / n
def rayo(u, v, a, l): return np.exp(-(v / a) ** 2) * np.exp(-np.abs(u) / l)
def guarda(rgb, nombre, n):
    rgb = 1 - np.exp(-rgb * 1.5)
    b = np.clip((256 - np.hypot(*rej(n))) / 44, 0, 1); rgb *= (b * b * (3 - 2 * b))[..., None]
    al = rgb.max(2); col = rgb / np.maximum(al[..., None], .004)
    Image.fromarray((np.dstack([col, al]).clip(0, 1) * 255 + .5).astype('uint8'), 'RGBA').save(A + nombre + '.webp', quality=88, alpha_quality=95, method=6)
n = 420; x, y = rej(n); r = np.hypot(x, y); u, v = (x + y) / np.sqrt(2), (x - y) / np.sqrt(2)
rgb = (np.exp(-(r / 6.5) ** 2) * 3.2)[..., None] * BLANCO
rgb += (np.exp(-r / 15) * .75)[..., None] * CHAMP
rgb += (np.exp(-r / 48) * .24)[..., None] * DUR
rgb += (rayo(x, y, 1.25, 92) * 1.15)[..., None] * CHAMP
rgb += (rayo(x, y, 5.5, 62) * .13)[..., None] * ORO
rgb += (rayo(y, x, 1.05, 38) * .95)[..., None] * BLANCO
rgb += (rayo(u, v, .8, 15) * .42)[..., None] * ORO
rgb += (rayo(v, u, .8, 15) * .42)[..., None] * ORO
rgb += (np.exp(-((r - 74) / 3.2) ** 2) * .035)[..., None] * DUR
for gx, gr, ga in ((-112, 8, .05), (92, 5, .06), (150, 11, .03)):
    rgb += (np.exp(-(np.hypot(x - gx, y) / gr) ** 4) * ga)[..., None] * DUR
guarda(rgb, 'flare', n)
n = 150; x, y = rej(n); r = np.hypot(x, y); u, v = (x + y) / np.sqrt(2), (x - y) / np.sqrt(2)
rgb = (np.exp(-(r / 17) ** 2) * 3)[..., None] * BLANCO
rgb += (np.exp(-r / 42) * .5)[..., None] * CHAMP
rgb += (rayo(x, y, 3.4, 62) * 1.25)[..., None] * BLANCO
rgb += (rayo(y, x, 3.4, 62) * 1.25)[..., None] * BLANCO
rgb += (rayo(u, v, 2.2, 24) * .45)[..., None] * ORO
rgb += (rayo(v, u, 2.2, 24) * .45)[..., None] * ORO
guarda(rgb, 'flare-mini', n)

# ---------- 3/4. RECOLOR + ADORNOS + SPRITES ----------
def hsv(arr):
    return np.asarray(Image.fromarray((arr * 255).astype('uint8')).convert('HSV'), float) / 255
def recolor(im, verde=('#3f5222', '#6b7f2f', '#b9b46c'), claro=('#f8ecdd', '#f3dcbc', '#e8b88c', '#d29268')):
    im = im.convert('RGBA'); a = np.asarray(im, float) / 255
    L = (a[..., :3] @ np.array([.299, .587, .114]))
    h = hsv(a[..., :3]); isg = ((h[..., 0] > .19) & (h[..., 0] < .50) & (h[..., 1] > .12))
    isg = np.asarray(Image.fromarray((isg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)), float)[..., None] / 255
    def ramp(cols, Lv):
        c = [H(k) for k in cols]; xs = np.linspace(0, 1, len(c))
        return np.dstack([np.interp(Lv, xs, np.array(c)[:, k]) for k in range(3)])
    # verdes: oscuro->claro segun luminosidad; flores: oscuro durazno->marfil
    Lg = np.clip((L - .15) / .75, 0, 1)
    rg = ramp(verde, Lg); rf = ramp(claro[::-1], np.clip((L - .45) / .55, 0, 1))
    rgb = rg * isg + rf * (1 - isg)
    return Image.fromarray(np.dstack([rgb.clip(0, 1), a[..., 3]]).__mul__(255).astype('uint8'), 'RGBA')
def difumina(im, rad, anchor=None):
    im = im.convert('RGBA')
    bg = Image.new('RGBA', im.size, (0, 0, 0, 0))
    pad = rad * 3; big = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); big.paste(im, (pad, pad))
    # premultiplicar para no sangrar halos
    a = np.asarray(big, float) / 255; pm = a[..., :3] * a[..., 3:]
    ch = [np.asarray(Image.fromarray((pm[..., k] * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)), float) / 255 for k in range(3)]
    al = np.asarray(Image.fromarray((a[..., 3] * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)), float) / 255
    col = np.dstack(ch) / np.maximum(al[..., None], 1e-3)
    out = np.dstack([col.clip(0, 1), al]); return Image.fromarray((out * 255).astype('uint8'), 'RGBA')
def borde_suave(im, f=.12):
    a = np.asarray(im, float); h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]) / (min(h, w) * f)
    m = np.clip(d, 0, 1); m = m * m * (3 - 2 * m); a[..., 3] *= m
    return Image.fromarray(a.astype('uint8'), 'RGBA')
def guarda_webp(im, path, maxw=None, q=82):
    if maxw and im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(path, 'WEBP', quality=q, alpha_quality=90, method=6)
    print(os.path.basename(path), im.size, os.path.getsize(path) // 1024, 'KB')
C = 'C:/Users/aleja/'
AN = glob.glob(C + 'boda-anette*/assets/')[0]
ADORNOS = [
    ('adorno-flor-1', C + 'boda-ana-y-christos/public/assets/esquina-floral.png', 9),
    ('adorno-flor-2', C + 'boda-ana-y-christos/public/assets/ramo-floral.png', 8),
    ('adorno-olivo-1', AN + 'rama-1.webp', 9),
    ('adorno-olivo-2', AN + 'rama-3.webp', 10),
]
for nombre, src, rad in ADORNOS:
    im = Image.open(src).convert('RGBA')
    if im.width < 700: im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im = borde_suave(recolor(im), .10)
    guarda_webp(difumina(im, rad), A + nombre + '.webp', maxw=640, q=78)

# sprites de caida ~120 px
def sprite(src, nombre, tam=120, rot=0, verde=False):
    im = Image.open(src).convert('RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox(); im = im.crop(bb)
    im.thumbnail((tam - 12, tam - 12), Image.LANCZOS)
    if verde: im = recolor(im, verde=('#3f5222', '#688237', '#a9a95e'))
    else: im = recolor(im, claro=('#f8ecdd', '#f3dcbc', '#e8b88c', '#d29268')) if nombre != 'caida-2' else recolor(im, claro=('#fff7e6', '#F7E7CE', '#ecd2a0', '#d8b46a'))
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    lienzo = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); lienzo.paste(im, ((tam - im.width) // 2, (tam - im.height) // 2), im)
    guarda_webp(lienzo, A + nombre + '.webp', q=85)
PET = glob.glob(C + 'boda-andrea-giovana*/flores/')[0]
sprite(PET + 'petalo-1.webp', 'caida-1', rot=20)
sprite(PET + 'petalo-2.webp', 'caida-2', rot=-35)
sprite(AN + 'hoja-5.webp', 'caida-3', rot=25, verde=True)
