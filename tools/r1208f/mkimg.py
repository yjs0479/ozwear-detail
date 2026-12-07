import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fsq(i,n,t=0.12,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n,quality=92)
def fdet(i,n,t=0.12,b=0.90,width=1200):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); im.thumbnail((width,2000),Image.LANCZOS); im.save(m.O+n,quality=92)
if code=='EA7086':
    m.sq(8,'o_sand.jpg'); m.sq(14,'x_all.jpg'); m.sq(2,'x_chestnut.jpg'); m.sq(7,'x_side.jpg'); m.sq(11,'x_top.jpg'); m.sq(9,'x_back.jpg'); m.sq(12,'x_sole.jpg')
    fsq(9,'x_life_1.jpg'); fsq(38,'x_life_2.jpg',0,1); fsq(5,'x_life_3.jpg')
    for i,n in [(8,'d_sand'),(2,'d_chestnut'),(3,'d_back'),(9,'d_back2'),(5,'d_top'),(6,'d_sole'),(12,'d_sole2'),(7,'d_side')]: m.det(i,n+'.jpg')
    for i,n in [(18,'d_insole'),(24,'d_insole2')]: m.det(i,n+'.jpg')
    fdet(10,'d_life1.jpg'); fdet(14,'d_life2.jpg')
    m.dall(14)
print('ok',code)
