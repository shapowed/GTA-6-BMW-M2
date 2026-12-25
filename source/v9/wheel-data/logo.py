from dg import *;from pool import P as POOL
from PIL import Image,ImageDraw,ImageFont
import sys,math
A=np.load('atlasA.npy');S=2048;im=Image.new('RGBA',(S,S),(14,14,15,0));d=ImageDraw.Draw(im);c=S/2
def disc(r,f):d.ellipse([c-r,c-r,c+r,c+r],fill=f)
R=c-24;disc(R,(196,198,202,255));disc(R*.965,(12,12,13,255));disc(R*.60,(196,198,202,255))
r=R*.572;b=[c-r,c-r,c+r,c+r]
for a,f in((270,(240,241,243,255)),(180,(0,102,177,255)),(90,(240,241,243,255)),(0,(0,102,177,255))):d.pieslice(b,a,a+90,fill=f)
f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',330)
for ch,ang in(('B',-44),('M',0),('W',45)):
    t=Image.new('RGBA',(S,S),(240,241,243,0));q=ImageDraw.Draw(t);q.text((c,c-R*.782),ch,font=f,fill=(240,241,243,255),anchor='mm');im.alpha_composite(t.rotate(-ang,resample=Image.BICUBIC,center=(c,c)))
im=im.resize((256,256),Image.LANCZOS);im.save('shots/logo.png')
col=np.array(im);n=np.zeros((256,256,4),'u1');n[...]=(128,128,255,255)
ck,nk=0x340708ce501e3413,0x4cf9c6ea93e40e9c
from pathlib import Path
Path('caps').mkdir(exist_ok=True)
for k,kind,g in((ck,'color',col),(nk,'normal',n)):
    f=[f for f,(m,a,cnt) in POOL.items() if m.find(struct.pack('<Q',k))>0];print(hex(k),f)
    raw=enc(g,k,kind,'data\\ttdb\\vehicles\\'+f[0],1);Path('caps/%016x.dgtex'%k).write_bytes(raw)
