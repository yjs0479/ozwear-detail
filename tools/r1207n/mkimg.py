import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA2022':
    for i,c in [(12,'grey'),(4,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    m.sq(9,'x_all.jpg'); m.sq(10,'x_pair_grey.jpg'); m.sq(2,'x_pair_black.jpg'); m.sq(15,'x_top.jpg'); m.sq(16,'x_sole.jpg'); m.sq(13,'x_side.jpg')
    for i,c in [(18,'1'),(19,'2'),(34,'3'),(22,'4'),(33,'5'),(20,'6')]: m.life(i,f'x_life_{c}.jpg',t=0.08,b=0.92)
    for i,n in [(11,'d_side'),(13,'d_side2'),(15,'d_top'),(16,'d_sole'),(14,'d_back'),(10,'d_pair')]: m.det(i,n+'.jpg')
    m.dall(9)
print('ok',code)
