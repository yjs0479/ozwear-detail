import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fcrop(i,n,t=0.12,b=0.88): m.life(i,n,t,b)
def fsq(i,n,t=0.12,b=0.88):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n,quality=92)
if code=='EA7010':
    m.sq(0,'o_white.jpg'); m.sq(10,'x_pair.jpg'); m.sq(6,'x_side.jpg'); m.sq(14,'x_top.jpg'); m.sq(5,'x_angle.jpg'); m.sq(8,'x_sole.jpg'); m.sq(13,'x_pair2.jpg')
    fcrop(0,'x_life_1.jpg'); fcrop(3,'x_life_2.jpg'); fcrop(2,'x_life_3.jpg')
    for i,n in [(0,'d_white'),(6,'d_side'),(2,'d_back'),(14,'d_top'),(8,'d_sole'),(3,'d_chain'),(4,'d_inner'),(11,'d_back2')]: m.det(i,n+'.jpg')
    for i,n,t,b in [(5,'d_insole',0.12,0.88),(7,'d_toe',0.12,0.80),(6,'d_heel',0.12,0.80),(4,'d_sole2',0.12,0.88)]: fsq(i,n+'.jpg',t,b)
    m.dall(10)
print('ok',code)
