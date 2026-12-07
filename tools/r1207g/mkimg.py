import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def lifex(i,out,x0=0.0,x1=1.0,t=0.11,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((int(w*x0),int(h*t),int(w*x1),int(h*b)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+out,quality=92)
def full(i,out,width=1200):
    im=Image.open(m.D+code+'_W/'+m.W[i]).convert('RGB'); im.thumbnail((width,width)); im.save(m.O+out,quality=92)
if code=='EAA027':
    m.sq(12,'o_beige.jpg'); m.det(12,'d_beige.jpg'); m.sq(2,'x_beige2.jpg'); m.sq(1,'x_beige3.jpg'); m.sq(13,'x_beige4.jpg')
    m.dall(2,'d_all.jpg'); lifex(0,'x_life_beige.jpg',t=0.12,b=0.88)
    for i,n in [(4,'d_grip'),(5,'d_open'),(9,'d_side'),(7,'d_knit'),(11,'d_toe')]: full(i,n+'.jpg')
if code=='EAA031':
    m.sq(15,'o_chestnut.jpg'); m.det(15,'d_chestnut.jpg'); m.sq(19,'x_chestnut2.jpg'); m.sq(17,'x_chestnut3.jpg'); m.sq(20,'x_chestnut4.jpg'); m.sq(48,'x_chestnut5.jpg')
    m.dall(14,'d_all.jpg'); lifex(8,'x_life_chestnut.jpg',x0=0.22,t=0.20,b=0.98)
    for i,n in [(14,'d_fur'),(20,'d_inside'),(52,'d_side'),(18,'d_back')]: full(i,n+'.jpg')
print('ok',code)
