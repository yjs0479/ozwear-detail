import numpy as np, glob
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(80,170,920,950)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2)); c.paste(LOGO,(660,28),LOGO); c.save('img/'+out,quality=92)
def life(i,out):  # 화보: 위 NO.코드·아래 UGG 로고 잘라냄 → 가운데 정사각
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.115),w,int(h*0.85)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,h-s,(w-s)//2+s,h)).resize((1000,1000),Image.LANCZOS)
    im.save('img/'+out,quality=92)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
# ASA048 Slouch Socks(레그워머): 0~7 착용 화보, 8~27 실물 화보, 141~176 흰배경
for i,n in [(144,'black'),(151,'chocolate'),(158,'grey'),(165,'rosy'),(171,'white')]: sq(i,'o_'+n+'.jpg')
for i,n in [(142,'black'),(149,'chocolate'),(156,'grey'),(163,'rosy'),(170,'white')]: sq(i,'x_'+n+'2.jpg')
sq(141,'x_all.jpg'); sq(148,'x_roll.jpg')
life(0,'x_life_black.jpg'); life(2,'x_life_white.jpg'); life(4,'x_life_grey.jpg'); life(6,'x_life_chocolate.jpg'); life(15,'x_flat.jpg'); life(12,'x_life_rosy.jpg')
for i,n in [(144,'d_black'),(151,'d_chocolate'),(158,'d_grey'),(165,'d_rosy'),(171,'d_white'),(141,'d_all'),(145,'d_side'),(146,'d_fold'),(148,'d_roll')]: det(i,n+'.jpg')
for i,n in [(1,'d_life1'),(3,'d_life2'),(5,'d_life3'),(7,'d_life4'),(15,'d_flat'),(17,'d_stack')]:
    im=Image.open(S[i]).convert('RGB'); w,h=im.size; im.crop((0,int(h*0.115),w,int(h*0.85))).save('img/'+n+'.jpg',quality=92)
