import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206e'); from common import *
m=M('EA7099')
for i,c in [(39,'white'),(4,'black'),(23,'nude')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(48,'white'),(14,'black'),(33,'nude')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(21,'x_all.jpg'); m.sq(5,'x_sole.jpg'); m.sq(2,'x_side_white.jpg')
for i,c in [(24,'all'),(26,'white'),(4,'black'),(13,'nude'),(17,'detail')]: m.life(i,f'x_life_{c}.jpg',t=(0.17 if c=='all' else 0.12))
for i,n in [(2,'d_side'),(0,'d_side2'),(48,'d_top'),(5,'d_sole'),(17,'d_pair'),(51,'d_top2')]: m.det(i,n+'.jpg')
m.dall(19); print('ok')
