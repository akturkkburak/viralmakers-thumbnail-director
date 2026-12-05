from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
def load(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; nh=round(w*9/16)
    if nh<h: im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
    else:
        nw=round(h*16/9); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    return im.resize((1920,1080),Image.LANCZOS)
def brighten(im,faces,g_face=0.74,g_all=0.93):
    a=np.asarray(im).astype(np.float32)/255
    allb=a**g_all
    faceb=np.clip((a**g_face)*1.03,0,1)
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for cx,cy,rx,ry in faces: d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(70)); mm=(np.asarray(m).astype(np.float32)/255)[...,None]
    out=allb*(1-mm)+faceb*mm
    return Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8))

def grade(im,sat=1.13,con=1.05,vib=0.16):
    # vivid grade: S-curve contrast + saturation; "vibrance" boosts dull colours more than already-saturated ones (protects skin)
    a=np.asarray(im).astype(np.float32)/255
    a=np.clip(0.5+(a-0.5)*con,0,1)
    a=np.where(a<0.5,0.5*(2*a)**1.03,1-0.5*(2*(1-a))**1.03)
    l=(a*np.array([0.299,0.587,0.114])).sum(-1,keepdims=True)
    s=a.max(-1,keepdims=True)-a.min(-1,keepdims=True)
    k=sat+vib*(1-s)-vib*0.5
    a=np.clip(l+(a-l)*k,0,1)
    return Image.fromarray((a*255).astype(np.uint8))
def text(im,s,xy,size,fill=(255,255,255),anchor='la',shadow=True,box=None,track=0):
    f=ImageFont.truetype(F,size)
    if box:
        d=ImageDraw.Draw(im); b=d.textbbox(xy,s,font=f,anchor=anchor); px,py=int(size*.28),int(size*.16)
        d.rounded_rectangle((b[0]-px,b[1]-py,b[2]+px,b[3]+py),radius=int(size*.14),fill=box)
    elif shadow:
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); ds.text((xy[0],xy[1]+int(size*.05)),s,font=f,fill=(0,0,0,170),anchor=anchor)
        sh=sh.filter(ImageFilter.GaussianBlur(size*.09)); im.paste(sh,(0,0),sh)
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor=anchor)
    return im
def save(im,p): im.save(p,quality=93,optimize=True,subsampling=0)
G='generations/'; O='final/tur10/'
RED=(214,40,34); DARK=(20,20,22); W=(255,255,255)
# image 1
b1=grade(brighten(load(G+'D1_solo_r3_nbpro_yt-ref.jpg'),[(390,400,250,270),(960,420,230,290),(1560,440,250,270)]))
save(b1,O+'1A_solo_yazisiz.jpg')
im=b1.copy(); text(im,'ŞEF',(70,985),118,W,'ls',box=DARK); text(im,'ANNE',(1850,925),118,W,'rs',box=DARK); save(im,O+'1B_solo_etiket_SEF-ANNE.jpg')
im=b1.copy(); text(im,'HANGİSİ',(960,905),128,W,'ms'); text(im,'DAHA İYİ?',(960,1040),128,(255,214,64),'ms'); save(im,O+'1C_solo_HANGISI-DAHA-IYI.jpg')
im=b1.copy(); text(im,'ŞEF Mİ?',(960,905),128,W,'ms'); text(im,'ANNE Mİ?',(960,1040),128,W,'ms'); save(im,O+'1D_solo_SEF-MI-ANNE-MI.jpg')
# image 2
b2=grade(brighten(load(G+'E1_juri_r7_composite.jpg'),[(790,150,120,130),(1220,150,120,130),(370,520,150,180),(710,560,150,170),(1160,540,150,170),(1630,560,140,170)]))
save(b2,O+'2A_juri_yazisiz.jpg')
im=b2.copy(); text(im,'ŞEF',(560,170),120,W,'rs',box=DARK); text(im,'ANNE',(1500,170),120,W,'ls',box=DARK); save(im,O+'2B_juri_etiket_SEF-ANNE.jpg')
im=b2.copy(); text(im,'HANGİSİ',(60,140),104,DARK,'ls',shadow=False); text(im,'DAHA İYİ?',(60,250),104,RED,'ls',shadow=False); save(im,O+'2C_juri_HANGISI-DAHA-IYI.jpg')
im=b2.copy(); text(im,'ŞEF Mİ?',(60,150),120,DARK,'ls',shadow=False); text(im,'ANNE Mİ?',(60,275),120,RED,'ls',shadow=False); save(im,O+'2D_juri_SEF-MI-ANNE-MI.jpg')
im=b1.copy(); text(im,'KAZANAN',(960,905),128,W,'ms'); text(im,'KİM?',(960,1040),128,(255,214,64),'ms'); save(im,O+'1E_solo_KAZANAN-KIM.jpg')
im=b2.copy(); text(im,'KAZANAN',(60,150),120,DARK,'ls',shadow=False); text(im,'KİM?',(60,275),120,RED,'ls',shadow=False); save(im,O+'2E_juri_KAZANAN-KIM.jpg')
