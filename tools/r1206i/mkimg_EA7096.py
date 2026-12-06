import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206i'); from common import *
m=M('EA7096')
for i,c in [(1,'black'),(8,'sand')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(25,'black'),(41,'sand')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(7,'x_all.jpg'); m.sq(6,'x_sole.jpg'); m.sq(5,'x_top.jpg'); m.sq(23,'x_back.jpg'); m.sq(29,'x_box.jpg',logo=False)
for i,c in [(12,'all'),(11,'black'),(3,'sand'),(7,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(4,'d_side'),(5,'d_top'),(6,'d_sole'),(23,'d_back'),(25,'d_pair'),(11,'d_side2')]: m.det(i,n+'.jpg')
m.dall(7); print('ok')
