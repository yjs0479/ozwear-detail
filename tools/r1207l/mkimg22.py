import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA5061':
    m.sq(45,'o_white.jpg'); m.sq(38,'o_black.jpg'); m.sq(44,'x_all.jpg'); m.sq(34,'x_pair_white.jpg'); m.sq(12,'x_pair_black.jpg')
    m.sq(49,'x_top.jpg'); m.sq(50,'x_sole.jpg'); m.sq(36,'x_box.jpg'); m.sq(18,'x_both.jpg')
    for i,c in [(14,'1'),(20,'2'),(6,'3'),(0,'4'),(12,'5'),(3,'6')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(46,'d_side'),(40,'d_side2'),(49,'d_top'),(50,'d_sole'),(48,'d_back'),(34,'d_pair'),(45,'d_white'),(38,'d_black'),(20,'d_insole'),(42,'d_inner')]: m.det(i,n+'.jpg')
    m.dall(44)
if code=='EA7037':
    m.sq(44,'o_white.jpg'); m.sq(38,'o_black.jpg'); m.sq(36,'x_all.jpg'); m.sq(31,'x_pair_white.jpg'); m.sq(12,'x_pair_black.jpg')
    m.sq(48,'x_top.jpg'); m.sq(43,'x_sole.jpg'); m.sq(35,'x_box.jpg'); m.sq(4,'x_both.jpg')
    for i,c in [(14,'1'),(16,'2'),(6,'3'),(15,'4'),(12,'5'),(4,'6')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(45,'d_side'),(41,'d_side2'),(48,'d_top'),(49,'d_sole'),(27,'d_back'),(31,'d_pair'),(44,'d_white'),(38,'d_black'),(22,'d_insole'),(10,'d_inner')]: m.det(i,n+'.jpg')
    m.dall(36)
print('ok',code)
