import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fcrop(i,n,t=0.12,b=0.90): m.life(i,n,t,b)
if code=='EA5053':
    m.sq(1,'o_silver.jpg'); m.sq(7,'x_pair.jpg'); m.sq(5,'x_top.jpg'); m.sq(2,'x_side.jpg'); m.sq(3,'x_back.jpg'); m.sq(6,'x_sole.jpg'); m.sq(25,'x_pair2.jpg')
    fcrop(12,'x_life_1.jpg'); fcrop(9,'x_life_2.jpg'); fcrop(20,'x_life_3.jpg')
    for i,n in [(1,'d_silver'),(2,'d_side'),(3,'d_back'),(5,'d_top'),(6,'d_sole'),(7,'d_pair'),(26,'d_front')]: m.det(i,n+'.jpg')
    for i,n in [(21,'d_inner'),(19,'d_logo'),(23,'d_sole2'),(17,'d_toe')]:
        im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*.12),w,int(h*.90))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n+'.jpg',quality=92)
    m.dall(7)
print('ok',code)
