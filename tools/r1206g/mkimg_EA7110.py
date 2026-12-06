import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206g'); from common import *
m=M('EA7110')
for i,c in [(0,'chocolate'),(14,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(6,'chocolate'),(20,'black')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(28,'x_all.jpg'); m.sq(2,'x_sole.jpg'); m.sq(11,'x_top.jpg'); m.sq(31,'x_back.jpg'); m.sq(12,'x_box.jpg',logo=False)
for i,c in [(21,'all'),(24,'chocolate'),(22,'black'),(29,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(1,'d_side'),(11,'d_top'),(2,'d_sole'),(31,'d_back'),(8,'d_pair'),(18,'d_side2')]: m.det(i,n+'.jpg')
m.dall(28); print('ok')
