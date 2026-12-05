import numpy as np, json, os, sys
from PIL import Image
D='/home/claude/dl/EA1024/'; L=json.load(open(D+'lists.json')); W=L['W']; F=L['F']
LOGO=Image.open('/home/claude/ozwear-detail/tools/r1206c/logo.png').convert('RGBA'); LOGO.thumbnail((300,120))
O=D+'img/'; os.makedirs(O,exist_ok=True)
def trim(p):
    im=Image.open(D+p).convert('RGB'); a=np.asarray(im).astype(int); m=a.min(axis=2)<235; ys,xs=np.where(m)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sq(i,out,box=(60,190,940,950),logo=True):
    im=trim(W[i]); x0,y0,x1,y1=box; im.thumbnail((x1-x0,y1-y0),Image.LANCZOS)
    c=Image.new('RGB',(1000,1000),'white'); c.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2))
    if logo: c.paste(LOGO,(1000-LOGO.width-40,36),LOGO)
    c.save(O+out,quality=92)
def life(i,out):
    im=Image.open(D+F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*0.12),w,int(h*0.90)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(O+out,quality=92)
def det(i,out,width=1200):
    im=trim(W[i]); im.thumbnail((width-80,900),Image.LANCZOS); c=Image.new('RGB',(width,im.height+80),'white'); c.paste(im,((width-im.width)//2,40)); c.save(O+out,quality=92)
# W: 0-6 black(0 pair,1 side,2 3/4,3 back,4 side2,5 top,6 sole) 7-13 chestnut(7 pair,8 side,9 back,10 side2,11 top,12 sole,13 3/4) 14 all 15-21 sand(15 side,16 3/4,17 back,18 side2,19 top,20 sole,21 pair)
sq(13,'o_chestnut.jpg'); sq(16,'o_sand.jpg'); sq(2,'o_black.jpg')
sq(7,'x_pair_chestnut.jpg'); sq(21,'x_pair_sand.jpg'); sq(0,'x_pair_black.jpg')
sq(9,'x_back_chestnut.jpg'); sq(11,'x_top_chestnut.jpg'); sq(12,'x_sole.jpg'); sq(14,'x_all.jpg')
life(39,'x_life_all.jpg'); life(7,'x_life_chestnut.jpg'); life(15,'x_life_sand.jpg'); life(12,'x_life_black.jpg'); life(13,'x_life_all2.jpg')
for i,n in [(8,'d_side'),(10,'d_side2'),(11,'d_top'),(12,'d_sole'),(9,'d_back'),(13,'d_chestnut'),(16,'d_sand'),(2,'d_black'),(7,'d_pair'),(19,'d_top2')]: det(i,n+'.jpg')
c2=Image.new('RGB',(1400,700),'white'); im=trim(W[14]); im.thumbnail((1300,620),Image.LANCZOS); c2.paste(im,((1400-im.width)//2,(700-im.height)//2)); c2.save(O+'d_all.jpg',quality=92)
print('ok')
