import sys,numpy as np
from PIL import Image,ImageFilter
S=sys.argv[1]
orig=Image.open('generations/E1_juri-arkada-sef-anne_r2_nbpro.jpg').convert('RGB')
W,H=orig.size
o=np.asarray(orig).astype(np.float32)
def load(n):
    im=Image.open(f'{S}/p/{n}.png').convert('RGB')
    if im.size!=(W,H): im=im.resize((W,H),Image.LANCZOS)
    return np.asarray(im).astype(np.float32)
def raw(a,x0,x1,y0,thr):
    d=np.abs(a-o).max(axis=2); m=(d>thr).astype(np.uint8)*255
    m[:, :int(W*x0)]=0; m[:, int(W*x1):]=0; m[:int(H*y0),:]=0
    return Image.fromarray(m)
def soft(mi,grow=31,shrink=15,blur=10):
    return mi.filter(ImageFilter.MaxFilter(grow)).filter(ImageFilter.MinFilter(shrink)).filter(ImageFilter.GaussianBlur(blur))
A,B,Hh,T=load('A1'),load('B1'),load('H1'),load('T1')
out=o.copy()
def paste(a,mi):
    global out
    mm=(np.asarray(mi).astype(np.float32)/255)[...,None]; out=out*(1-mm)+a*mm
paste(A,soft(raw(A,0,0.27,0.18,22)))
mH=raw(Hh,0.19,0.485,0.20,22); paste(Hh,soft(mH))
mT=raw(T,0.725,1.0,0.22,22); paste(T,soft(mT))
coreH=np.asarray(raw(Hh,0.19,0.485,0.20,40).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)))
coreT=np.asarray(raw(T,0.725,1.0,0.22,40).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)))
mB=np.asarray(raw(B,0.405,0.79,0.18,10).filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.MinFilter(25))).copy()
mB[coreH>0]=0; mB[coreT>0]=0
paste(B,Image.fromarray(mB).filter(ImageFilter.GaussianBlur(6)))
res=Image.fromarray(np.clip(out,0,255).astype(np.uint8))
res.save('generations/E1_juri_r6_composite.jpg',quality=95,subsampling=0)
t=res.copy(); t.thumbnail((1600,900)); t.save(f'{S}/comp.jpg',quality=90)
res.crop((int(W*.38),int(H*.5),int(W*.82),H)).save(f'{S}/compz.jpg',quality=90)
