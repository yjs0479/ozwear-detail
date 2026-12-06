import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
m=M('EA2053N')
for i,c in [(69,'sand'),(54,'chestnut'),(61,'chocolate')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(74,'sand'),(60,'chestnut'),(67,'chocolate')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(53,'x_all.jpg'); m.sq(59,'x_sole.jpg'); m.sq(58,'x_top.jpg'); m.sq(11,'x_back.jpg'); m.sq(3,'x_box.jpg',logo=False)
m.life(0,'x_life_all.jpg',t=0.22,b=1.0)
for i,c in [(45,'sand'),(13,'chestnut'),(27,'chocolate'),(12,'detail')]: m.sq(i,f'x_life_{c}.jpg')
for i,n in [(55,'d_side'),(58,'d_top'),(59,'d_sole'),(11,'d_back'),(14,'d_pair'),(56,'d_side2')]: m.det(i,n+'.jpg')
m.dall(53); print('ok')
