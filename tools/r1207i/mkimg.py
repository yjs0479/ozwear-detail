import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
code=sys.argv[1]; m=M(code)
def lifex(i,out,x0=0.0,x1=1.0,t=0.11,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((int(w*x0),int(h*t),int(w*x1),int(h*b)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+out,quality=92)
def full(i,out,width=1200):
    im=Image.open(m.D+code+'_W/'+m.W[i]).convert('RGB'); im.thumbnail((width,width)); im.save(m.O+out,quality=92)
if code=='EAA001':
    m.sq(3,'o_natural.jpg'); m.det(3,'d_natural.jpg'); m.sq(8,'x_nat2.jpg'); m.sq(11,'x_nat3.jpg'); m.sq(10,'x_nat4.jpg'); m.sq(13,'x_nat5.jpg'); m.sq(9,'x_nat6.jpg')
    m.dall(10,'d_all.jpg')
    for i,n in [(14,'d_fur'),(13,'d_sole'),(16,'d_edge'),(17,'d_roll'),(4,'d_box'),(18,'d_sole2')]: full(i,n+'.jpg')
if code=='EAA045':
    m.sq(21,'o_black.jpg'); m.det(21,'d_black.jpg'); m.sq(0,'x_black2.jpg'); m.sq(13,'x_black3.jpg'); m.sq(10,'x_black4.jpg'); m.sq(25,'x_black5.jpg'); m.sq(18,'x_black6.jpg')
    m.dall(0,'d_all.jpg'); lifex(8,'x_life_black.jpg'); lifex(12,'x_life_black2.jpg')
    for i,n in [(29,'d_fur'),(30,'d_edge'),(18,'d_inner'),(15,'d_remove'),(26,'d_hand'),(7,'d_box'),(16,'d_pad')]: full(i,n+'.jpg')
print('ok',code)
