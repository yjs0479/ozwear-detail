import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206i'); from common import *
m=M('EA7094')
for i,c in [(1,'black'),(8,'camel')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(24,'black'),(43,'camel')]: m.sq(i,f'x_pair_{c}.jpg')
combo(m,[1,8],'x_all.jpg'); combo(m,[1,8],'d_all.jpg',dall=True)
m.sq(6,'x_sole.jpg'); m.sq(5,'x_top.jpg'); m.sq(26,'x_back.jpg'); m.sq(29,'x_box.jpg',logo=False)
for i,c in [(14,'all'),(21,'black'),(15,'camel'),(20,'detail')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(2,'d_side'),(5,'d_top'),(6,'d_sole'),(26,'d_back'),(24,'d_pair'),(10,'d_side2'),(19,'d_inside')]: m.det(i,n+'.jpg')
print('ok')
