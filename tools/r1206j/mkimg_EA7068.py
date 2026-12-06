import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
m=M('EA7068')
for i,c in [(14,'white'),(8,'black'),(2,'chestnut')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(18,'white'),(12,'black'),(6,'chestnut')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(20,'x_all.jpg'); m.sq(19,'x_sole.jpg'); m.sq(55,'x_top.jpg'); m.sq(60,'x_back.jpg'); m.sq(66,'x_box.jpg',logo=False)
for i,c in [(17,'all'),(6,'white'),(10,'black'),(20,'chestnut'),(13,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(15,'d_side'),(55,'d_top'),(19,'d_sole'),(60,'d_back'),(64,'d_pair'),(67,'d_side2')]: m.det(i,n+'.jpg')
m.dall(20); print('ok')
