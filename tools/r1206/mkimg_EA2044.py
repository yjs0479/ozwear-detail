import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(60,190,940,950)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out):  # 화보: 위 NO.코드·아래 @EVERAU 잘라냄
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.12),w,int(h*0.90)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
sq(63,'o_black.jpg'); sq(70,'o_chestnut.jpg'); sq(61,'x_pair_black.jpg'); sq(68,'x_pair_chestnut.jpg')
sq(64,'x_back_black.jpg'); sq(71,'x_back_chestnut.jpg'); sq(66,'x_top_black.jpg'); sq(73,'x_top_chestnut.jpg'); sq(74,'x_sole.jpg'); sq(75,'x_all.jpg'); sq(55,'x_box.jpg')
sq(72,'o_chestnut.jpg'); sq(65,'o_black.jpg'); sq(71,'x_pair_chestnut.jpg'); sq(64,'x_pair_black.jpg')
sq(58,'x_back_chestnut.jpg'); sq(42,'x_back_black.jpg'); sq(76,'x_top_chestnut.jpg'); sq(69,'x_top_black.jpg'); sq(77,'x_sole.jpg'); sq(78,'x_all.jpg'); sq(55,'x_box.jpg')
life(15,'x_life_all.jpg'); life(17,'x_life_chestnut.jpg'); life(4,'x_life_black.jpg')
for i,n in [(73,'d_side'),(66,'d_side2'),(76,'d_top'),(77,'d_sole'),(60,'d_strap'),(58,'d_back'),(55,'d_box'),(74,'d_chestnut'),(67,'d_black'),(71,'d_pair'),(70,'d_sole2')]: det(i,n+'.jpg')
c2=Image.new('RGB',(1400,700),'white')
for k,i in enumerate([72,65]):
    im=trim(S[i]); im.thumbnail((640,560),Image.LANCZOS); x=40+k*680; c2.paste(im,(x+(640-im.width)//2,70+(560-im.height)//2))
c2.save('img/d_all.jpg',quality=92)
