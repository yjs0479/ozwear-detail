import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(90,190,910,940)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out):  # 화보: 위 NO.코드·아래 @EVERAU 잘라냄
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.12),w,int(h*0.88)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
# EAA049 Marnie Gloves 터치 니트 장갑: 0~33 화보(@EVERAU), 34~ 흰배경 (블랙 34-47 초콜릿 48-61 단체 62 다크블루 63-76 다크그레이 77-90 누드 92-105 핑크 106-119)
C={'black':(45,46),'chocolate':(59,60),'navy':(74,75),'grey':(89,88),'nude':(103,104),'pink':(117,118)}
for n,(p,x) in C.items(): sq(p,'o_'+n+'.jpg'); sq(x,'x_'+n+'2.jpg'); det(p,'d_'+n+'.jpg')
sq(62,'x_all.jpg'); sq(43,'x_touch.jpg'); sq(42,'x_stretch.jpg')
for i,n in [(24,'x_life_all'),(1,'x_life_black'),(3,'x_life_chocolate'),(16,'x_life_grey'),(20,'x_life_pink'),(25,'x_life2')]: life(i,n+'.jpg')
for i,n in [(62,'d_all'),(43,'d_touch'),(44,'d_touch2'),(42,'d_stretch'),(36,'d_hands'),(46,'d_cross')]: det(i,n+'.jpg')
for i,n in [(13,'d_life1'),(24,'d_life2'),(26,'d_life3'),(12,'d_life4')]:
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im.crop((0,int(h*0.12),w,int(h*0.88))).save('img/'+n+'.jpg',quality=92)
