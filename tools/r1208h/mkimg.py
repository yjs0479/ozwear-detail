import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fsq(i,n,t=0.12,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n,quality=92)
def fdet(i,n,t=0.12,b=0.90,width=1200):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); im.thumbnail((width,2000),Image.LANCZOS); im.save(m.O+n,quality=92)
if code=='EA1031':
    m.sq(4,'o_sand.jpg'); m.sq(3,'o_chestnut.jpg'); m.sq(5,'o_chocolate.jpg'); m.sq(0,'x_all.jpg'); m.sq(12,'x_pair.jpg'); m.sq(17,'x_top.jpg'); m.sq(14,'x_back.jpg'); m.sq(8,'x_sole.jpg')
    fsq(21,'x_life_1.jpg'); fsq(16,'x_life_2.jpg'); fsq(7,'x_life_3.jpg')
    for i,n in [(4,'d_sand'),(3,'d_chestnut'),(5,'d_chocolate'),(11,'d_back'),(17,'d_top'),(8,'d_sole'),(9,'d_inside'),(25,'d_inside2'),(20,'d_side'),(28,'d_pair2')]: m.det(i,n+'.jpg')
    m.dall(0)
    fdet(19,'d_life1.jpg'); fdet(28,'d_life2.jpg'); fdet(31,'d_tassel.jpg')
print('ok',code)
