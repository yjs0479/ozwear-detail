# 12/02 12시 오즈웨어 버킷백 OZB071·072·074 + CS030 이미지 (공급사 2026 가격표 내장 PNG 흰배경, CS030 드롭박스)
import numpy as np
from PIL import Image
S='/home/claude/woz/src/'; O='/home/claude/woz/img/'
LOGO=Image.open('/mnt/user-data/uploads/Documents/클로드/coupang_api/work/reg1114/ozwear_logo_black.png'); LOGO.thumbnail((250,110))
def trim(im,th=240):
    a=np.asarray(im.convert('RGB')).astype(int); m=a.min(axis=2)<th; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(src,out,box=(80,150,920,930),logo=True):
    im=trim(Image.open(S+src).convert('RGB')); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
    if logo: c.paste(LOGO,(1000-LOGO.width-36,36),LOGO)
    c.save(O+out,quality=92)
def crop(src,out,fx0,fy0,fx1,fy1,size=1000):
    im=trim(Image.open(S+src).convert('RGB')); w,h=im.size
    c=im.crop((int(w*fx0),int(h*fy0),int(w*fx1),int(h*fy1))); c.thumbnail((size,size),Image.LANCZOS)
    s=max(c.size); b=Image.new('RGB',(s,s),'white'); b.paste(c,((s-c.width)//2,(s-c.height)//2)); b.resize((1000,1000),Image.LANCZOS).save(O+out,quality=92)
def det(src,out):
    im=trim(Image.open(S+src).convert('RGB')); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save(O+out,quality=92)
def pair(a,b,out):
    A=trim(Image.open(S+a).convert('RGB')); B=trim(Image.open(S+b).convert('RGB'))
    for im in (A,B): im.thumbnail((440,760),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(A,(40+(440-A.width)//2,180+(760-A.height)//2)); c.paste(B,(520+(440-B.width)//2,180+(760-B.height)//2)); c.paste(LOGO,(1000-LOGO.width-36,36),LOGO); c.save(O+out,quality=92)
for code,ch,cc in [('OZB071','w_r3_28.png','w_r3_30.png'),('OZB072','w_r6_27.png','w_r6_29.png')]:
    sq(ch,f'{code}_o_chestnut.jpg'); sq(cc,f'{code}_o_chocolate.jpg'); pair(ch,cc,f'{code}_x_all.jpg')
    for src,en in [(ch,'chestnut'),(cc,'chocolate')]:
        crop(src,f'{code}_x_logo_{en}.jpg',0.25,0.30,0.75,0.75); crop(src,f'{code}_x_top_{en}.jpg',0.15,0.0,0.85,0.55)
        det(src,f'{code}_d_{en}.jpg')
sq('w_r8_32.png','OZB074_o_black.jpg'); crop('w_r8_32.png','OZB074_x_logo_black.jpg',0.2,0.3,0.7,0.8); crop('w_r8_32.png','OZB074_x_top_black.jpg',0.1,0.0,0.75,0.55); crop('w_r8_32.png','OZB074_x_pouch_black.jpg',0.5,0.45,1.0,0.95); det('w_r8_32.png','OZB074_d_black.jpg')
# CS030: 00 흰배경, 01·02·05~08 화보, 09~12 디테일
sq('00.jpg','CS030_o_brown.jpg')
def life(src,out):
    im=Image.open(S+src).convert('RGB'); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,0,(w-s)//2+s,s)).resize((1000,1000),Image.LANCZOS); im.save(O+out,quality=92)
for s,n in [('02.jpg','x_life1'),('07.jpg','x_life2'),('08.jpg','x_life3'),('01.jpg','x_life4'),('05.jpg','x_life5')]: life(s,'CS030_'+n+'.jpg')
for s,n in [('10.jpg','x_det1'),('11.jpg','x_det2'),('12.jpg','x_det3'),('09.jpg','x_det4')]:
    im=Image.open(S+s).convert('RGB'); w,h=im.size; t=min(w,h); im.crop(((w-t)//2,(h-t)//2,(w-t)//2+t,(h-t)//2+t)).resize((1000,1000),Image.LANCZOS).save(O+'CS030_'+n+'.jpg',quality=92)
for s,n in [('00.jpg','d_front'),('10.jpg','d_btn'),('11.jpg','d_leather'),('12.jpg','d_side'),('09.jpg','d_top')]: Image.open(S+s).convert('RGB').save(O+'CS030_'+n+'.jpg',quality=92)
for s,n in [('02.jpg','d_life1'),('08.jpg','d_life2'),('06.jpg','d_life3')]: Image.open(S+s).convert('RGB').save(O+'CS030_'+n+'.jpg',quality=92)
