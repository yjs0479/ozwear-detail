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
sq(77,'o_chestnut.jpg'); sq(70,'o_caribou.jpg'); sq(84,'o_chocolate.jpg')
sq(73,'x_pair_chestnut.jpg'); sq(66,'x_pair_caribou.jpg'); sq(80,'x_pair_chocolate.jpg')
sq(76,'x_back_chestnut.jpg'); sq(69,'x_back_caribou.jpg'); sq(83,'x_back_chocolate.jpg')
sq(78,'x_top_chestnut.jpg'); sq(71,'x_top_caribou.jpg'); sq(85,'x_top_chocolate.jpg')
sq(79,'x_sole.jpg'); sq(87,'x_all.jpg'); sq(46,'x_box.jpg')
life(2,'x_life_all.jpg'); life(10,'x_life_chestnut.jpg'); life(12,'x_life_caribou.jpg'); life(7,'x_life_chocolate.jpg')
for i,n in [(74,'d_side'),(67,'d_side2'),(36,'d_lining'),(78,'d_top'),(79,'d_sole'),(76,'d_back'),(46,'d_box'),(77,'d_chestnut'),(70,'d_caribou'),(84,'d_chocolate'),(73,'d_pair'),(47,'d_strap')]: det(i,n+'.jpg')
c2=Image.new('RGB',(1500,600),'white')
for k,i in enumerate([77,70,84]):
    im=trim(S[i]); im.thumbnail((460,460),Image.LANCZOS); x=20+k*490; c2.paste(im,(x+(460-im.width)//2,70+(460-im.height)//2))
c2.save('img/d_all.jpg',quality=92)
