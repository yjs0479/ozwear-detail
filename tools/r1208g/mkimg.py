import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fsq(i,n,t=0.12,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n,quality=92)
def fdet(i,n,t=0.12,b=0.90,width=1200):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); im.thumbnail((width,2000),Image.LANCZOS); im.save(m.O+n,quality=92)
if code=='EA2051':
    m.sq(0,'o_chestnut.jpg'); m.sq(21,'x_sand.jpg'); m.sq(1,'x_side.jpg'); m.sq(5,'x_top.jpg'); m.sq(3,'x_angle.jpg'); m.sq(6,'x_sole.jpg')
    combo(m,[0,21],'x_pair_all.jpg')
    fsq(18,'x_life_1.jpg'); fsq(24,'x_life_2.jpg'); fsq(2,'x_life_3.jpg')
    for i,n in [(1,'d_chestnut'),(15,'d_sand'),(3,'d_back'),(5,'d_top'),(6,'d_sole'),(17,'d_back2'),(19,'d_top2'),(20,'d_sole2'),(2,'d_side'),(16,'d_side2')]: m.det(i,n+'.jpg')
    fdet(18,'d_life1.jpg'); fdet(26,'d_life2.jpg'); fdet(29,'d_insole.jpg'); fdet(4,'d_insole2.jpg') if False else None
    combo(m,[0,21],'d_all.jpg',dall=True)
print('ok',code)
