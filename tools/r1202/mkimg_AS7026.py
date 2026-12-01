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

# AS7026 Eive: 5.9cm 통굽 스트랩 샌들. 0~2 모델컷(글자)·3 색카드 제외 → 흰배경만
sq(36,'x_all.jpg'); sq(5,'o_beige.jpg'); sq(4,'o_chestnut.jpg'); sq(40,'x_beige2.jpg'); sq(47,'x_chestnut2.jpg')
sq(12,'x_pair_beige.jpg'); sq(28,'x_pair_chestnut.jpg'); sq(17,'x_top_beige.jpg'); sq(32,'x_top_chestnut.jpg')
sq(14,'x_back_beige.jpg'); sq(29,'x_back_chestnut.jpg'); sq(37,'x_all2.jpg'); sq(19,'x_box_beige.jpg'); sq(34,'x_box_chestnut.jpg')
for i,n in [(36,'d_all'),(5,'d_side'),(4,'d_side2'),(20,'d_strap'),(9,'d_insole'),(46,'d_sole'),(45,'d_top'),(14,'d_back'),(19,'d_box'),(40,'d_beige'),(47,'d_chestnut'),(38,'d_pair'),(43,'d_heel')]: det(i,n+'.jpg')
