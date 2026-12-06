import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
m=M('EA7058')
for i,c in [(1,'chestnut'),(13,'black'),(7,'chocolate')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(21,'chestnut'),(0,'black'),(20,'chocolate')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(19,'x_all.jpg'); m.sq(6,'x_sole.jpg'); m.sq(5,'x_top.jpg'); m.sq(56,'x_back.jpg'); m.sq(64,'x_box.jpg',logo=False)
for i,c in [(34,'all'),(15,'chestnut'),(23,'black'),(19,'chocolate'),(16,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(52,'d_side'),(59,'d_top'),(6,'d_sole'),(56,'d_back'),(61,'d_pair'),(3,'d_side2')]: m.det(i,n+'.jpg')
m.dall(61); print('ok')
