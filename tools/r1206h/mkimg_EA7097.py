import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206h'); from common import *
m=M('EA7097')
for i,c in [(15,'sand'),(0,'chestnut')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(21,'sand'),(6,'chestnut')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(30,'x_all.jpg'); m.sq(17,'x_sole.jpg'); m.sq(26,'x_top.jpg'); m.sq(23,'x_back.jpg'); m.sq(29,'x_box.jpg',logo=False)
for i,c in [(8,'all'),(3,'sand'),(14,'chestnut'),(5,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(19,'d_side'),(13,'d_top'),(17,'d_sole'),(23,'d_back'),(21,'d_pair'),(4,'d_side2')]: m.det(i,n+'.jpg')
m.dall(30); print('ok')
