import numpy as np, json, os, sys
from PIL import Image
D='/home/claude/dl/EA1030/'; L=json.load(open(D+'lists.json')); W=L['W']; F=L['F']
LOGO=Image.open('/home/claude/ozwear-detail/tools/r1206b/logo.png').convert('RGBA'); LOGO.thumbnail((300,120))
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
# 3 choc,4 chestnut,5 sand,6 grey; chestnut 7-22, chocolate 23-38, grey 39-54, sand 55-70, 0 all
sq(23,'o_chocolate.jpg'); sq(55,'o_sand.jpg'); sq(39,'o_grey.jpg'); sq(7,'o_chestnut.jpg')
sq(29,'x_pair_chocolate.jpg'); sq(61,'x_pair_sand.jpg'); sq(45,'x_pair_grey.jpg'); sq(13,'x_pair_chestnut.jpg')
sq(31,'x_back_chocolate.jpg'); sq(34,'x_top_chocolate.jpg'); sq(26,'x_sole.jpg'); sq(0,'x_all.jpg'); sq(37,'x_box.jpg')
life(18,'x_life_all.jpg'); life(7,'x_life_chocolate.jpg'); life(12,'x_life_sand.jpg'); life(29,'x_life_grey.jpg'); life(22,'x_life_chestnut.jpg'); life(20,'x_life_all2.jpg')
for i,n in [(24,'d_side'),(28,'d_side2'),(34,'d_top'),(26,'d_sole'),(31,'d_back'),(25,'d_inside'),(23,'d_chocolate'),(55,'d_sand'),(39,'d_grey'),(7,'d_chestnut'),(29,'d_pair'),(37,'d_box')]: det(i,n+'.jpg')
c2=Image.new('RGB',(1400,700),'white'); im=trim(W[0]); im.thumbnail((1300,620),Image.LANCZOS); c2.paste(im,((1400-im.width)//2,(700-im.height)//2)); c2.save(O+'d_all.jpg',quality=92)
print('ok')
