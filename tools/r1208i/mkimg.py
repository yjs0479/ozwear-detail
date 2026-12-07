import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fsq(i,n,t=0.12,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n,quality=92)
def fdet(i,n,t=0.12,b=0.90,width=1200):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); im.thumbnail((width,2000),Image.LANCZOS); im.save(m.O+n,quality=92)
if code=='EA7062':
    m.sq(1,'o_chestnut.jpg'); m.sq(0,'x_pair.jpg'); m.sq(5,'x_top.jpg'); m.sq(3,'x_angle.jpg'); m.sq(2,'x_side.jpg'); m.sq(6,'x_sole.jpg')
    fsq(12,'x_life_1.jpg'); fsq(36,'x_life_2.jpg'); fsq(14,'x_life_3.jpg'); fsq(39,'x_buckle.jpg')
    for i,n in [(1,'d_chestnut'),(3,'d_angle'),(5,'d_top'),(6,'d_sole'),(2,'d_side')]: m.det(i,n+'.jpg')
    m.dall(0)
    fdet(16,'d_buckle.jpg'); fdet(18,'d_cork.jpg'); fdet(41,'d_insole.jpg'); fdet(35,'d_life1.jpg'); fdet(13,'d_life2.jpg')
print('ok',code)
