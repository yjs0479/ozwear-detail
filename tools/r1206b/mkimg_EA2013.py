import numpy as np, json, os, sys
from PIL import Image
D='/home/claude/dl/EA2013/'; L=json.load(open(D+'lists.json')); W=L['W']; F=L['F']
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
# black 0-6, green 7-13, grey 14-20 (구 고무밑창); 화이트는 밑창 2종이라 제외
sq(8,'o_green.jpg'); sq(15,'o_grey.jpg'); sq(2,'o_black.jpg')
sq(13,'x_pair_green.jpg'); sq(20,'x_pair_grey.jpg'); sq(0,'x_pair_black.jpg')
sq(9,'x_back_green.jpg'); sq(11,'x_top_green.jpg'); sq(12,'x_sole.jpg')
life(47,'x_life_green.jpg'); life(39,'x_life_grey.jpg'); life(54,'x_life_black.jpg'); life(50,'x_life_green2.jpg')
for i,n in [(7,'d_side'),(10,'d_side2'),(11,'d_top'),(12,'d_sole'),(9,'d_back'),(8,'d_green'),(15,'d_grey'),(2,'d_black'),(13,'d_pair'),(18,'d_top2')]: det(i,n+'.jpg')
def allimg(size,pos,tw):
    c=Image.new('RGB',size,'white')
    for (x,y),i in zip(pos,[8,15,2]):
        im=trim(W[i]); im.thumbnail(tw,Image.LANCZOS); c.paste(im,(x-im.width//2,y-im.height//2))
    return c
c=allimg((1000,1000),[(270,420),(730,420),(500,760)],(470,360)); c.paste(LOGO,(1000-LOGO.width-40,36),LOGO); c.save(O+'x_all.jpg',quality=92)
allimg((1400,700),[(240,350),(700,350),(1160,350)],(430,520)).save(O+'d_all.jpg',quality=92)
print('ok')
