# 4K (3840x2160) export: upscale the clean base, then brighten/grade and render text natively at 4K so type stays crisp.
import re,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src=open(__file__.replace('export_4k_example.py','text_variants_example.py')).read().split("G='generations/'")[0]
exec(src)
K=2
def load4k(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; nh=round(w*9/16)
    if nh<h: im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
    else:
        nw=round(h*16/9); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    return im.resize((1920*K,1080*K),Image.LANCZOS)
def brighten4k(im,faces):
    # same look as the 1080p pipeline: compute the soft mask at 1080p, upscale it
    a=np.asarray(im).astype(np.float32)/255
    m=Image.new('L',(1920,1080),0); d=ImageDraw.Draw(m)
    for cx,cy,rx,ry in faces: d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(70)).resize(im.size,Image.BICUBIC); mm=(np.asarray(m).astype(np.float32)/255)[...,None]
    out=(a**0.93)*(1-mm)+np.clip((a**0.74)*1.03,0,1)*mm
    return Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8))
def t(im,s,xy,size,fill,anchor,shadow=True): return text(im,s,(xy[0]*K,xy[1]*K),size*K,fill,anchor,shadow=shadow)
G='generations/'; O='final/4K/'; RED=(214,40,34); DARK=(20,20,22); W=(255,255,255)
im=grade(brighten4k(load4k(G+'D1_solo_r3_nbpro_yt-ref.jpg'),[(390,400,250,270),(960,420,230,290),(1560,440,250,270)]))
t(im,'ŞEF Mİ?',(960,905),128,W,'ms'); t(im,'ANNE Mİ?',(960,1040),128,W,'ms'); im.save(O+'solo_SEF-MI-ANNE-MI_4K.jpg',quality=90,subsampling=0,optimize=True)
im=grade(brighten4k(load4k(G+'E1_juri_r7_composite.jpg'),[(790,150,120,130),(1220,150,120,130),(370,520,150,180),(710,560,150,170),(1160,540,150,170),(1630,560,140,170)]))
t(im,'ŞEF Mİ?',(60,150),120,DARK,'ls',shadow=False); t(im,'ANNE Mİ?',(60,275),120,RED,'ls',shadow=False); im.save(O+'juri_SEF-MI-ANNE-MI_4K.jpg',quality=90,subsampling=0,optimize=True)
