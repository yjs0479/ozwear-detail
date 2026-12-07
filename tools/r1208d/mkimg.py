import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
def fcrop(i,n,t=0.12,b=0.90): m.life(i,n,t,b)
def fsq(i,n,t=0.12,b=0.90):
    im=Image.open(m.D+code+'_F/'+m.F[i]).convert('RGB'); w,h=im.size; im=im.crop((0,int(h*t),w,int(h*b))); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((1000,1000),Image.LANCZOS); im.save(m.O+n,quality=92)
if code=='EA5052':
    m.sq(9,'o_black.jpg'); m.sq(2,'o_beige.jpg'); m.sq(16,'x_pair_all.jpg'); m.sq(10,'x_side.jpg'); m.sq(14,'x_top.jpg'); m.sq(12,'x_back.jpg'); m.sq(15,'x_sole.jpg')
    fcrop(10,'x_life_1.jpg'); fcrop(44,'x_life_2.jpg'); fcrop(22,'x_life_3.jpg')
    for i,n in [(9,'d_black'),(2,'d_beige'),(10,'d_side'),(12,'d_back'),(14,'d_top'),(15,'d_sole'),(5,'d_back2')]: m.det(i,n+'.jpg')
    for i,n in [(30,'d_inner'),(31,'d_logo'),(45,'d_sole2'),(40,'d_toe')]: fsq(i,n+'.jpg')
    m.dall(16)
print('ok',code)
