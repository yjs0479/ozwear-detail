import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(60,190,940,950)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out,sqr=True):  # 화보: 위쪽 NO.코드 잘라냄
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.115),w,h))
    if sqr:
        w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,h-s,(w-s)//2+s,h)); im=im.resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)

# AS3043 Natalia: 재고는 체스트넛만(화이트 없음) → 체스트넛 사진만. 화보는 글자 없음(코드 띠 없음) → 위 자르지 않고 정사각
def lsq(i,out,dy=0.5):
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; s=min(w,h); y=int((h-s)*dy); im=im.crop(((w-s)//2,y,(w-s)//2+s,y+s)).resize((1000,1000),Image.LANCZOS); im.save('img/'+out,quality=92)
def lfull(i,out): im=Image.open(S[i]).convert('RGB'); im.save('img/'+out,quality=92)
sq(40,'x_all.jpg'); sq(34,'o_chestnut.jpg'); sq(38,'x_chestnut2.jpg'); sq(45,'x_back.jpg'); sq(48,'x_top.jpg'); sq(46,'x_box.jpg'); sq(43,'x_front.jpg')
lsq(4,'x_life1.jpg',0.7); lsq(5,'x_life2.jpg',0.7)
for i,n in [(0,'d_life0'),(8,'d_collar'),(7,'d_lace'),(6,'d_toe'),(9,'d_lining'),(3,'d_life3'),(10,'d_heel'),(2,'d_life2')]: lfull(i,n+'.jpg')
for i,n in [(40,'d_pair'),(35,'d_c1'),(47,'d_pair2'),(48,'d_top'),(45,'d_back')]: det(i,n+'.jpg')
