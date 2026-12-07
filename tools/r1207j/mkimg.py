import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA4041':
    m.sq(18,'o_brown.jpg'); m.sq(2,'o_black.jpg'); m.sq(24,'x_pair_brown.jpg'); m.sq(5,'x_pair_black.jpg')
    m.sq(34,'x_all.jpg'); m.sq(19,'x_zip_brown.jpg'); m.sq(20,'x_sole.jpg'); m.sq(31,'x_top_brown.jpg'); m.sq(25,'x_back_brown.jpg')
    for i,c in [(12,'brown'),(11,'brown2'),(5,'black'),(4,'black2')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(18,'d_side'),(19,'d_side2'),(31,'d_top'),(20,'d_sole'),(25,'d_back'),(32,'d_inner'),(2,'d_black'),(18,'d_brown'),(24,'d_pair'),(16,'d_top2')]: m.det(i,n+'.jpg')
    m.dall(34)
print('ok',code)
