# Milka sin fondo: video "empacado" (color arriba, alfa abajo) para pintarlo en WebGL sobre el pie de página
import subprocess,cv2,numpy as np
from PIL import Image
c=cv2.VideoCapture('_src/milka-flow.mp4'); F=[]
while True:
    ok,x=c.read()
    if not ok: break
    F.append(x)
def mascara(a):
    h,w=a.shape[:2]; f=a.astype(np.float32)
    bg=np.median(np.concatenate([f[:6].reshape(-1,3),f[-6:].reshape(-1,3),f[:,:6].reshape(-1,3),f[:,-6:].reshape(-1,3)]),axis=0)
    d=np.abs(f-bg).max(2); cerca=(d<18).astype(np.uint8); fondo=np.zeros((h,w),bool)
    for (x,y) in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,0),(w//2,h-1),(0,h//2),(w-1,h//2)]:
        if cerca[y,x]:
            mm=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(cerca.copy(),mm,(x,y),2,flags=4|(255<<8)); fondo|=mm[1:-1,1:-1]>0
    fondo=cv2.morphologyEx(fondo.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    al=cv2.GaussianBlur(1-fondo.astype(np.float32),(0,0),1.2); al=cv2.erode(al,np.ones((2,2),np.uint8))
    col=np.where(al[...,None]>.02,(f-bg*(1-al[...,None]))/np.maximum(al[...,None],.02),f)
    return np.clip(col,0,255),np.clip(al,0,1)
# la cola sale del cuadro en el video de Flow: la punta se toma de la acuarela fija de Gemini, alineada por SIFT
st=cv2.imread('_src/milka-gemini.jpg'); sift=cv2.SIFT_create(3000); g=lambda a:cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
k1,d1=sift.detectAndCompute(g(st),None); k2,d2=sift.detectAndCompute(g(F[0]),None)
mm_=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.7*b.distance]
M,_=cv2.estimateAffinePartial2D(np.float32([k1[a.queryIdx].pt for a in mm_]),np.float32([k2[a.trainIdx].pt for a in mm_]),method=cv2.RANSAC,ransacReprojThreshold=3)
L0=60; M[0,2]+=L0; fondo_=cv2.warpAffine(st,M,(720,960),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
pl=np.ones(540,np.float32); pl[-26:]=np.linspace(1,0,26); pl[:12]=np.linspace(0,1,12)
def ancho(v):
    o=fondo_.copy(); seg=o[:,L0:L0+540]; o[:,L0:L0+540]=v.astype(np.float32)*pl[None,:,None]+seg*(1-pl[None,:,None]); return o[...,::-1]
F=[ancho(v) for v in F]
W,H=540,720
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H*2}','-r','24','-i','-','-an','-c:v','libx264','-preset','slow','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart','milka-a.mp4'],stdin=subprocess.PIPE)
for k,a in enumerate(F):
    col,al=mascara(a); col=cv2.resize(col,(W,H),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA)
    q.stdin.write(np.vstack([col,np.repeat(al[...,None]*255,3,2)]).astype(np.uint8).tobytes())
    if k==0: Image.fromarray(np.dstack([col,al*255]).astype(np.uint8),'RGBA').save('assets/milka.webp',quality=88,method=6)
q.stdin.close(); q.wait()
