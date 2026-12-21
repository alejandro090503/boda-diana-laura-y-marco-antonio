# Quita "R&F" del sello heredado (provisional hasta el sobre en acuarela) y rehace la og-image
from PIL import Image
import numpy as np,cv2
im=cv2.cvtColor(np.asarray(Image.open('sobre.webp').convert('RGB')),cv2.COLOR_RGB2BGR)
h,w=im.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(361,634),(76,76),0,0,360,255,-1)
f=im.astype(np.float32); out=f.copy()
yy,xx=np.mgrid[0:h,0:w]; sel=m>0
# superficie de cera: plano suave ajustado a los tonos del disco + grano fino
A=np.c_[np.ones(sel.sum()),(xx[sel]-361)/76,(yy[sel]-634)/76,((xx[sel]-361)/76)**2,((yy[sel]-634)/76)**2]
rng=np.random.default_rng(2); g=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),1.4); g/=g.std()
for c in range(3):
    v=f[...,c][sel]; ok=np.abs(v-np.median(v))<14; k,*_=np.linalg.lstsq(A[ok],v[ok],rcond=None); out[...,c][sel]=A@k+g[sel]*1.3
a=cv2.GaussianBlur(m,(0,0),4).astype(np.float32)[...,None]/255
r=np.clip(f*(1-a)+out*a,0,255).astype(np.uint8); R=Image.fromarray(cv2.cvtColor(r,cv2.COLOR_BGR2RGB))
R.save('sobre.webp',quality=92)
s=R.resize((1200,round(h*1200/w)),Image.LANCZOS); y=round(640*1200/w)-315; s.crop((0,y,1200,y+630)).save('og-image.jpg',quality=86)
o=Image.new('RGB',(1000,400)); o.paste(R.crop((180,480,540,840)).resize((400,400)),(0,0)); o.paste(Image.open('og-image.jpg').resize((590,310)),(405,0)); o.save('C:/Users/aleja/AppData/Local/Temp/claude/s/077548696246/scratchpad/sello.png')
