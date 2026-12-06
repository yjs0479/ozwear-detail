import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206f'); from common import *
m=M('EA2057')
for i,c in [(21,'chestnut'),(5,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(23,'chestnut'),(9,'black')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(32,'x_all.jpg'); m.sq(20,'x_sole.jpg'); m.sq(18,'x_insole.jpg',logo=False); m.sq(30,'x_box.jpg')
for i,c in [(8,'all'),(11,'chestnut'),(2,'black'),(14,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(22,'d_side'),(29,'d_top'),(18,'d_insole'),(20,'d_sole'),(27,'d_pair'),(25,'d_back')]: m.det(i,n+'.jpg')
m.dall(32); print('ok')
