import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206d'); from common import *
m=M('EA5048')
for i,c in [(15,'chestnut'),(1,'black'),(22,'chocolate'),(8,'caribou'),(29,'sand'),(108,'grayishblue'),(148,'shellpink')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
m.sq(14,'x_pair_chestnut.jpg'); m.sq(21,'x_pair_chocolate.jpg'); m.sq(28,'x_all.jpg'); m.sq(19,'x_top_chestnut.jpg'); m.sq(20,'x_sole.jpg'); m.sq(111,'x_inner.jpg'); m.sq(36,'x_side_chestnut.jpg')
for i,c in [(49,'all'),(9,'chestnut'),(15,'chocolate'),(4,'sand'),(23,'grayishblue'),(29,'caribou'),(36,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(15,'d_side'),(36,'d_side2'),(19,'d_top'),(20,'d_sole'),(111,'d_inner'),(14,'d_pair'),(5,'d_top2')]: m.det(i,n+'.jpg')
m.dall(28); print('ok')
