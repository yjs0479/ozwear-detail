import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA7038':
    m.sq(13,'o_umber.jpg'); m.sq(0,'o_black.jpg'); m.sq(30,'x_all.jpg'); m.sq(20,'x_pair_umber.jpg'); m.sq(6,'x_pair_black.jpg')
    m.sq(27,'x_top_umber.jpg'); m.sq(2,'x_sole.jpg'); m.sq(41,'x_side_umber.jpg')
    for i,c in [(11,'umber'),(13,'umber2'),(0,'mix'),(3,'black'),(9,'mix2')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(43,'d_side'),(41,'d_side2'),(27,'d_top'),(2,'d_sole'),(21,'d_back'),(20,'d_pair'),(13,'d_umber'),(0,'d_black'),(26,'d_top2'),(14,'d_inner')]: m.det(i,n+'.jpg')
    m.dall(30)
if code=='EA7042N':
    m.sq(2,'o_black.jpg'); m.sq(12,'x_all.jpg'); m.sq(17,'x_pair.jpg'); m.sq(18,'x_top.jpg'); m.sq(6,'x_sole.jpg'); m.sq(16,'x_back.jpg'); m.sq(4,'x_side.jpg'); m.sq(23,'x_insole.jpg')
    for i,c in [(4,'1'),(0,'2'),(5,'3'),(3,'4'),(9,'5')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(4,'d_side'),(10,'d_side2'),(18,'d_top'),(6,'d_sole'),(16,'d_back'),(17,'d_pair'),(9,'d_inner'),(23,'d_insole'),(12,'d_front'),(2,'d_black')]: m.det(i,n+'.jpg')
    m.dall(12)
print('ok',code)
