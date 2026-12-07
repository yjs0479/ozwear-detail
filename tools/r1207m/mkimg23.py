import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA5056':
    m.sq(2,'o_chestnut.jpg'); m.sq(9,'o_chocolate.jpg'); m.sq(17,'o_sand.jpg'); m.sq(14,'x_all.jpg'); m.sq(38,'x_pair_chestnut.jpg')
    m.sq(5,'x_top.jpg'); m.sq(6,'x_sole.jpg'); m.sq(40,'x_box.jpg'); m.sq(26,'x_both.jpg')
    for i,c in [(36,'1'),(45,'2'),(51,'3'),(69,'4'),(23,'5'),(17,'6')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(4,'d_side'),(1,'d_side2'),(5,'d_top'),(6,'d_sole'),(3,'d_back'),(38,'d_pair'),(2,'d_chestnut'),(9,'d_chocolate'),(17,'d_sand'),(64,'d_insole'),(43,'d_inner')]: m.det(i,n+'.jpg')
    m.dall(14)
if code=='EA7087':
    m.sq(16,'o_silver.jpg'); m.sq(23,'o_sunshine.jpg'); m.sq(8,'o_cream.jpg'); m.sq(2,'o_black.jpg'); m.sq(14,'x_all.jpg'); m.sq(77,'x_pair_silver.jpg')
    m.sq(19,'x_top.jpg'); m.sq(20,'x_sole.jpg'); m.sq(80,'x_box.jpg'); m.sq(64,'x_both.jpg')
    for i,c in [(45,'1'),(1,'2'),(52,'3'),(11,'4'),(59,'5'),(15,'6')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(15,'d_side'),(17,'d_side2'),(19,'d_top'),(20,'d_sole'),(70,'d_back'),(77,'d_pair'),(16,'d_silver'),(23,'d_sunshine'),(8,'d_cream'),(2,'d_black'),(69,'d_insole'),(49,'d_inner')]: m.det(i,n+'.jpg')
    m.dall(14)
print('ok',code)
