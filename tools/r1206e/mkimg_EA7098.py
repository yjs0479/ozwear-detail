import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206e'); from common import *
m=M('EA7098')
for i,c in [(1,'black'),(8,'nude'),(14,'white')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(4,'black'),(11,'nude'),(17,'white')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(6,'x_all.jpg'); m.sq(5,'x_sole.jpg'); m.sq(3,'x_side_black.jpg')
for i,c in [(24,'all'),(3,'black'),(18,'nude'),(11,'white'),(29,'detail')]: m.life(i,f'x_life_{c}.jpg',t=(0.17 if c=='all' else 0.12))
for i,n in [(0,'d_side'),(2,'d_side2'),(4,'d_top'),(5,'d_sole'),(11,'d_pair'),(17,'d_top2')]: m.det(i,n+'.jpg')
m.dall(6); print('ok')
