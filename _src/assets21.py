# Assets del 21-dic: iconos de padrinos, acuarela provisional, tile infinito del footer y referencias a Descargas
from PIL import Image,ImageFilter,ImageChops,ImageDraw
import numpy as np,cv2,os,random,shutil
R='C:/Users/aleja/'; P=R+'boda-diana-laura-y-marco-antonio/'; S=R+'AppData/Local/Temp/claude/s/077548696246/scratchpad/ref/'
# iconos (trazo -> olivo oscuro, mismo peso que el itinerario)
for n in ['velacion','anillos','arras','lazo']:
    im=Image.open(R+f'boda-dorian-y-sarahi/iconos/{n}.webp').convert('RGBA'); a=im.split()[3]
    o=Image.new('RGBA',im.size,(63,82,34,0)); o.putalpha(a); o.save(P+f'assets/ic-p-{n}.webp',quality=92)
# tile infinito: vetas claras sobre transparente, sin costura vertical
def costura(a,k=300):
    H=a.shape[0]-k; t=np.linspace(0,1,k)[:,None]; t=t*t*(3-2*t); o=a[:H].copy(); o[:k]=a[:k]*t+a[H:H+k]*(1-t); return o
L=[np.asarray(Image.open(P+f'ink/{n}.webp').convert('L').resize((768,1376))).astype(float) for n in('ink-footer','ink-hero')]
A=np.vstack(L); 
k=260; t=np.linspace(0,1,k)[:,None]; mid=L[0][-k:]*(1-t)+L[1][:k]*t; A=np.vstack([L[0][:-k],mid,L[1][k:]])
A=costura(A); v=np.clip((246-A)/70,0,1)**1.25
T=np.zeros(A.shape+(4,),np.uint8); T[...,0]=236;T[...,1]=232;T[...,2]=190; T[...,3]=(v*150).astype(np.uint8)
Image.fromarray(T).resize((420,int(A.shape[0]*420/768))).save(P+'assets/pozo-1.webp',quality=50,alpha_quality=55)
W,H=640,1800; B=Image.new('RGBA',(W,H),(0,0,0,0)); random.seed(8)
src=[Image.open(P+f'assets/{n}.webp').convert('RGBA') for n in('adorno-flor-1','adorno-olivo-2','adorno-flor-2')]
pos=[(-120,60),(420,330),(-150,760),(430,1010),(-110,1330),(400,1560)]
for i,(x,y) in enumerate(pos):
    im=src[i%3].copy(); s=random.uniform(.46,.62); im=im.resize((int(im.width*s),int(im.height*s))).rotate(random.uniform(-40,40),expand=True,resample=3)
    for dy in(0,-H,H): B.alpha_composite(im,(max(x,0),max(y+dy,0)),(max(-x,0),max(-(y+dy),0))) if -im.height<y+dy<H and max(-x,0)<im.width else None
B=np.asarray(B).astype(float); B[...,3]*=.8; Image.fromarray(B.astype(np.uint8)).save(P+'assets/pozo-2.webp',quality=72)
# Descargas
D=R+'Downloads/diana-marco-referencias/'; os.makedirs(D,exist_ok=True)
shutil.copy(S+'iglesia-0.jpg',D+'iglesia-capilla-de-la-merced-1.jpg'); shutil.copy(S+'iglesia-2.jpg',D+'iglesia-capilla-de-la-merced-2.jpg')
shutil.copy(S+'salon-0.jpg',D+'recepcion-hacienda-tres-alejandras.jpg')
for a,b in(('sobre.webp','sobre-original.png'),('foto1.webp','foto-gran-dia-real.png'),('hero-foto.webp','estilo-hero-actual.png'),('chihuahua.webp','estilo-chihuahua-actual.png'),('salon.webp','estilo-lugar-actual.png')):
    im=Image.open(P+a); im.convert('RGBA' if im.mode in('RGBA','P') else 'RGB').save(D+b)
print(os.listdir(D)); import glob
print([(os.path.basename(x),os.path.getsize(x)//1024) for x in glob.glob(P+'assets/*')])
