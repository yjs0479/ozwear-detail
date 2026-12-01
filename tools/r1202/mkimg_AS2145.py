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

# AS2145 Alden: 화보 없음(media 링크 HTML) → 흰배경만
sq(17,'x_all.jpg'); sq(49,'o_sand.jpg'); sq(42,'o_chestnut.jpg'); sq(26,'x_sand2.jpg'); sq(6,'x_chestnut2.jpg'); sq(19,'x_top.jpg'); sq(28,'x_back.jpg'); sq(18,'x_all2.jpg'); sq(33,'x_box.jpg')
for i,n in [(17,'d_all'),(0,'d_side'),(23,'d_inside'),(34,'d_insole'),(49,'d_sand'),(42,'d_chestnut'),(19,'d_top'),(28,'d_back'),(33,'d_box'),(31,'d_stop'),(10,'d_c3')]: det(i,n+'.jpg')
