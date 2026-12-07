import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
code=sys.argv[1]; m=M(code)
def lifex(i,out,x0=0.0,x1=1.0,t=0.11,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((int(w*x0),int(h*t),int(w*x1),int(h*b)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+out,quality=92)
def full(i,out,width=1200):
    im=Image.open(m.D+code+'_W/'+m.W[i]).convert('RGB'); im.thumbnail((width,width)); im.save(m.O+out,quality=92)
if code=='EAA044':
    m.sq(13,'o_black.jpg'); m.det(13,'d_black.jpg'); m.sq(9,'x_black2.jpg'); m.sq(19,'x_black3.jpg'); m.sq(0,'x_black4.jpg'); m.sq(8,'x_black5.jpg')
    m.dall(8,'d_all.jpg'); lifex(9,'x_life_black.jpg')
    for i,n in [(22,'d_fur'),(21,'d_knit'),(20,'d_worn'),(17,'d_hand'),(1,'d_box'),(11,'d_side')]: full(i,n+'.jpg')
if code=='EAA008':
    m.sq(0,'o_beige.jpg'); m.sq(21,'x_grey.jpg'); m.det(0,'d_beige.jpg'); m.det(21,'d_grey.jpg')
    combo(m,[0,21],'d_all.jpg',dall=True)
    lifex(0,'x_life_beige.jpg',t=0.30,b=0.92); lifex(4,'x_life_grey.jpg',t=0.30,b=0.92)
    m.sq(3,'x_beige2.jpg'); m.sq(24,'x_grey2.jpg'); m.sq(5,'x_beige3.jpg')
    for i,n in [(34,'d_stretch'),(39,'d_knit'),(6,'d_roll'),(90,'d_knit2'),(4,'d_flat')]: full(i,n+'.jpg')
print('ok',code)
if code=='EAA007':
    m.sq(7,'o_brown.jpg'); m.det(7,'d_brown.jpg'); m.sq(10,'x_brown2.jpg'); m.sq(11,'x_brown3.jpg'); m.sq(9,'x_brown4.jpg'); m.sq(12,'x_brown5.jpg'); m.sq(30,'x_brown6.jpg')
    m.dall(12,'d_all.jpg')
    for i,n in [(33,'d_fleece'),(11,'d_hood'),(13,'d_side'),(36,'d_open'),(32,'d_flat')]: full(i,n+'.jpg')
    print('ok2')
