import numpy as np, glob, sys
from PIL import Image
S=sorted(glob.glob('small/*.jpg')); LOGO=Image.open('logo.png')
def trim(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,logo=True,box=(60,190,940,950)):
    im=trim(S[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
    if logo: c.paste(LOGO,(660,28),LOGO)
    c.save('img/'+out,quality=92)
sq(36,'o_ivory.jpg'); sq(44,'o_natural.jpg'); sq(35,'x_all.jpg'); sq(3,'x_all2.jpg')
sq(42,'x_ivory2.jpg'); sq(49,'x_natural2.jpg'); sq(38,'x_back.jpg'); sq(45,'x_back2.jpg'); sq(40,'x_top.jpg'); sq(47,'x_top2.jpg')
# detail assets (no logo, trimmed with pad)
def det(i,out):
    im=trim(S[i]); w,h=im.size; e=int(max(w,h)*0.05); c=Image.new('RGB',(w+2*e,h+2*e),'white'); c.paste(im,(e,e)); c.thumbnail((1400,1400)); c.save('img/'+out,quality=92)
for i,n in [(35,'d_all'),(3,'d_all2'),(36,'d_iv1'),(37,'d_iv2'),(38,'d_iv3'),(42,'d_iv4'),(40,'d_ivtop'),(44,'d_na1'),(45,'d_na2'),(46,'d_na3'),(49,'d_na4'),(47,'d_natop'),(17,'d_lining'),(16,'d_close'),(33,'d_nclose'),(1,'d_nside'),(0,'d_iside')]: det(i,n+'.jpg')
