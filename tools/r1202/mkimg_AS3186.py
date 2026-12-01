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
sq(46,'x_all.jpg'); sq(13,'o_black.jpg'); sq(12,'o_darkchestnut.jpg'); sq(26,'x_black2.jpg'); sq(42,'x_darkchestnut2.jpg'); sq(47,'x_all2.jpg')
life(9,'x_life1.jpg'); life(0,'x_life2.jpg')
for i in (0,3,5,6,10,2): life(i,f'd_life{i}.jpg',sqr=False)
for i,n in [(46,'d_all'),(48,'d_top'),(13,'d_bk1'),(12,'d_dc1'),(21,'d_bk2'),(38,'d_dc2'),(17,'d_lining'),(43,'d_dctop'),(39,'d_dc3')]: det(i,n+'.jpg')
