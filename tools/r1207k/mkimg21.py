import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA4032':
    m.sq(47,'o_white.jpg'); m.sq(40,'o_black.jpg'); m.sq(46,'x_all.jpg'); m.sq(53,'x_pair_white.jpg'); m.sq(49,'x_back.jpg')
    m.sq(51,'x_top.jpg'); m.sq(52,'x_sole.jpg'); m.sq(22,'x_insole.jpg')
    for i,c in [(25,'1'),(41,'2'),(28,'3'),(38,'4'),(12,'5')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(48,'d_side'),(50,'d_side2'),(51,'d_top'),(52,'d_sole'),(49,'d_back'),(53,'d_pair'),(47,'d_white'),(40,'d_black'),(22,'d_insole'),(36,'d_inner')]: m.det(i,n+'.jpg')
    m.dall(46)
if code=='EA5036':
    m.sq(43,'o_chestnut.jpg'); m.sq(36,'o_black.jpg'); m.sq(49,'x_all.jpg'); m.sq(24,'x_pair.jpg'); m.sq(47,'x_top.jpg'); m.sq(44,'x_side.jpg')
    m.sq(26,'x_angle.jpg'); m.sq(32,'x_both.jpg'); m.sq(25,'x_back.jpg'); m.sq(48,'x_sole.jpg'); m.sq(40,'x_top_black.jpg')
    for i,n in [(45,'d_side'),(46,'d_side2'),(47,'d_top'),(48,'d_sole'),(25,'d_back'),(29,'d_pair'),(43,'d_chestnut'),(36,'d_black'),(30,'d_inner'),(40,'d_top_black')]: m.det(i,n+'.jpg')
    m.dall(49)
print('ok',code)
