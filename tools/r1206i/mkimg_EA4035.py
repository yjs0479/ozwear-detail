import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206i'); from common import *
m=M('EA4035')
for i,c in [(1,'black'),(8,'ivory')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(25,'black'),(49,'ivory')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(7,'x_all.jpg'); m.sq(6,'x_sole.jpg'); m.sq(5,'x_top.jpg'); m.sq(18,'x_back.jpg'); m.sq(31,'x_box.jpg',logo=False)
for i,c in [(16,'all'),(0,'black'),(5,'ivory'),(13,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(3,'d_side'),(5,'d_top'),(6,'d_sole'),(18,'d_back'),(25,'d_pair'),(10,'d_side2'),(37,'d_insole')]: m.det(i,n+'.jpg')
m.dall(7); print('ok')
