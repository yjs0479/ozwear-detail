import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
m=M('EA7050')
for i,c in [(1,'black'),(7,'ivory')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(5,'black'),(11,'ivory')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(68,'x_all.jpg'); m.sq(6,'x_sole.jpg'); m.sq(55,'x_top.jpg'); m.sq(49,'x_back.jpg'); m.sq(70,'x_box.jpg',logo=False)
for i,c in [(31,'all'),(5,'black'),(13,'ivory'),(19,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(3,'d_side'),(44,'d_top'),(50,'d_sole'),(63,'d_back'),(74,'d_pair'),(59,'d_side2')]: m.det(i,n+'.jpg')
m.dall(68); print('ok')
