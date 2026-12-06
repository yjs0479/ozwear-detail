import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA7061':
    for i,c in [(18,'chestnut'),(3,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(24,'chestnut'),(9,'black')]: m.sq(i,f'x_pair_{c}.jpg')
    combo(m,[18,3],'x_all.jpg'); combo(m,[18,3],'d_all.jpg',dall=True)
    m.sq(20,'x_sole.jpg'); m.sq(29,'x_top.jpg'); m.sq(26,'x_back.jpg'); m.sq(31,'x_box.jpg',logo=False)
    for i,c in [(6,'all'),(7,'chestnut'),(19,'black'),(13,'detail')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(22,'d_side'),(29,'d_top'),(20,'d_sole'),(26,'d_back'),(25,'d_pair'),(21,'d_side2')]: m.det(i,n+'.jpg')
if code=='EA7100':
    m.sq(34,'o_chocolate.jpg'); m.det(34,'d_chocolate.jpg')
    m.sq(40,'x_pair_chocolate.jpg'); m.sq(41,'x_all.jpg'); m.dall(41,'d_all.jpg')
    m.sq(36,'x_sole.jpg'); m.sq(46,'x_top.jpg'); m.sq(42,'x_back.jpg'); m.sq(48,'x_box.jpg',logo=False)
    for i,c in [(2,'all'),(1,'chocolate'),(3,'detail'),(28,'extra')]: m.life(i,f'x_life_{c}.jpg',t=0.11,b=0.90)
    for i,n in [(38,'d_side'),(46,'d_top'),(44,'d_sole'),(42,'d_back'),(40,'d_pair'),(37,'d_side2')]: m.det(i,n+'.jpg')
print('ok',code)
