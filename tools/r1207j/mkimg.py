import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA4041':
    m.sq(18,'o_brown.jpg'); m.sq(2,'o_black.jpg'); m.sq(24,'x_pair_brown.jpg'); m.sq(5,'x_pair_black.jpg')
    m.sq(34,'x_all.jpg'); m.sq(19,'x_zip_brown.jpg'); m.sq(20,'x_sole.jpg'); m.sq(31,'x_top_brown.jpg'); m.sq(25,'x_back_brown.jpg')
    for i,c in [(12,'brown'),(11,'brown2'),(5,'black'),(4,'black2')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(18,'d_side'),(19,'d_side2'),(31,'d_top'),(20,'d_sole'),(25,'d_back'),(32,'d_inner'),(2,'d_black'),(18,'d_brown'),(24,'d_pair'),(16,'d_top2')]: m.det(i,n+'.jpg')
    m.dall(34)

if code=='EA2021':
    for i,c in [(50,'pink'),(24,'green'),(40,'grey'),(5,'black'),(67,'white')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    m.sq(21,'x_all.jpg'); m.sq(55,'x_pair_pink.jpg'); m.sq(29,'x_pair_green.jpg'); m.sq(64,'x_top_pink.jpg'); m.sq(52,'x_sole.jpg'); m.sq(58,'x_side_pink.jpg')
    for i,c in [(12,'pink'),(29,'green'),(21,'grey'),(41,'white'),(1,'black'),(49,'all')]: m.life(i,f'x_life_{c}.jpg',t=0.08,b=0.92)
    for i,n in [(53,'d_side'),(58,'d_side2'),(64,'d_top'),(52,'d_sole'),(59,'d_back'),(55,'d_pair')]: m.det(i,n+'.jpg')
    m.dall(21)
print('ok',code)
