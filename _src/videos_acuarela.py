# Videos de Flow (21-dic): sobre, portada en bucle y foto acuarela→real estabilizada
import glob,subprocess,sys
import cv2,numpy as np
from PIL import Image
D='C:/Users/aleja/Downloads/'; S=sys.argv[1]
def leer(p):
    c=cv2.VideoCapture(glob.glob(D+p)[0]); f=[]
    while True:
        ok,x=c.read()
        if not ok: break
        f.append(x[...,::-1])
    return f
def esc(p,fr,w,h,crf,fps=24):
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','slow','-crf',str(crf),'-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart',p],stdin=subprocess.PIPE)
    for x in fr: q.stdin.write(np.clip(x,0,255).astype(np.uint8).tobytes())
    q.stdin.close(); q.wait()
sm=lambda t:(lambda u:u*u*(3-2*u))(min(1,max(0,t)))
# 1 sobre: tinte marfil, hasta que la luz lo cubre todo (antes de que reaparezcan las rosas)
f=leer('Animaci*813ce530.mp4'); K=np.array([.984,.969,.953]); MAR=np.array([251,247,243.])
out=[]; n=int(6.55*24)
for i in range(0,n): 
    t=sm((i/24-5.75)/.75); out.append(f[i]*K*(1-t)+MAR*t)
esc('sobre.mp4',out,720,1280,25,fps=29)
# 2 portada: prado olivo para leer los nombres y bucle fundido
f=leer('Anima_acuarela*f428e7bb.mp4'); h=1280; y=np.linspace(0,1,h); t=np.clip((y-.565)/.13,0,1); t=(t*t*(3-2*t))[:,None,None]
ol=lambda a:a*(1-t)+(a*np.array([.43,.505,.285])+np.array([2,2,0]))*t
N=len(f); X=30; out=[]
for i in range(X,N):
    a=f[i].astype(float)
    if i>=N-X: k=sm((i-(N-X))/X); a=a*(1-k)+f[i-(N-X)]*k
    out.append(ol(a))
esc('hero.mp4',out,720,1280,27)
Image.fromarray(np.clip(out[0],0,255).astype(np.uint8)).save('hero-foto.webp',quality=82,method=6)
# 3 foto: cada cuadro se alinea con la foto real; termina en la foto real
real=np.asarray(Image.open('foto1.webp').convert('RGB').resize((720,725),Image.LANCZOS)); Y0=277
R=np.full((1280,720,3),(251,247,243),np.uint8); R[Y0:Y0+725]=real
acu=np.asarray(Image.open(glob.glob(D+'Gemini_Generated_Image_c4d666ef*')[0]).convert('RGB').resize((720,1280),Image.LANCZOS))
f=leer('Watercolor*e63ef479.mp4'); sift=cv2.SIFT_create(4000); g=lambda a:cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
m=np.zeros((1280,720),np.uint8); m[Y0+20:Y0+705]=255; kr,dr=sift.detectAndCompute(g(R),m)
def alin(a):
    k,d=sift.detectAndCompute(g(a),None); q=[x for x,z in cv2.BFMatcher().knnMatch(d,dr,k=2) if x.distance<.75*z.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([k[x.queryIdx].pt for x in q]),np.float32([kr[x.trainIdx].pt for x in q]),method=cv2.RANSAC,ransacReprojThreshold=5); return M,int(inl.sum())
i0,i1=int(1.2*24),int(4.3*24); Ms=[]; ii=list(range(i0,i1,3))
for i in ii: M,c=alin(f[i]); Ms.append([M[0,0],M[0,1],M[0,2],M[1,2]]); print(i,c,np.round(Ms[-1],3)) if i%12==0 else None
Mac,c=alin(acu); print('acuarela',c,np.round(Mac,3))
Ms=np.array(Ms); pol=[np.poly1d(np.polyfit(ii,Ms[:,j],3)) for j in range(4)]; print('error ajuste',[round(float(np.abs(pol[j](ii)-Ms[:,j]).max()),3) for j in range(4)])
mk=np.zeros((1280,720),np.uint8); mk[4:-4,3:-3]=255; mk=cv2.distanceTransform(mk,cv2.DIST_L2,5); mk=np.clip(mk/70,0,1).astype(np.float32)
def pon(a,M,base,pluma=True):
    w=cv2.warpAffine(a,M,(720,1280),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(float)
    if not pluma: return w
    b=cv2.warpAffine(mk,M,(720,1280))
    # la pluma sólo hace falta donde el borde del cuadro entra en la foto
    e=min(1,max(0,(abs(M[0,2]))/18)); b=(b*b*(3-2*b))[...,None]; b=1-(1-b)*e
    return w*b+base*(1-b)
def mat(i): a,b,tx,ty=[p(i) for p in pol]; return np.float32([[a,b,tx],[-b,a,ty]])
A=pon(acu,Mac,R,False); fr=[]
for k in range(10): fr.append(A)
for i in range(i0,i1):
    r=sm((i/24-2.3)/1.7); q=sm((i/24-1.5)/.8); v=pon(f[i],mat(i),A*(1-q)+R*q); e=sm((i-i0)/12); v=A*(1-e)+v*e; fr.append(v*(1-r)+R*r)
for k in range(6): fr.append(R.astype(float))
fr=[cv2.resize(np.clip(x[Y0+2:Y0+722],0,255).astype(np.uint8),(720,720)) for x in fr]
esc('foto.mp4',fr,720,720,23,fps=20)
Image.fromarray(fr[0]).save('foto-acuarela.webp',quality=84,method=6); Image.fromarray(fr[-1]).save('foto-real.webp',quality=84,method=6)
q=[fr[int(j)] for j in np.linspace(0,len(fr)-1,14)]; o=np.vstack([np.hstack([cv2.resize(x,(250,250)) for x in q[a:a+7]]) for a in(0,7)]); Image.fromarray(o).save(S+'/foto2.jpg'); print(len(fr)/24,'s')
