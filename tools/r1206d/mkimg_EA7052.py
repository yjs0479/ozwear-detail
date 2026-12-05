import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206d'); from common import *
m=M('EA7052')
for i,c in [(18,'grey'),(11,'green'),(3,'black'),(25,'lightpink')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
for i,c in [(15,'grey'),(8,'green'),(0,'black'),(22,'lightpink')]: m.sq(i,f'x_pair_{c}.jpg')
m.sq(7,'x_all.jpg'); m.sq(20,'x_top_grey.jpg'); m.sq(21,'x_sole.jpg')
for i,c in [(35,'all'),(15,'grey'),(24,'green'),(38,'black'),(4,'lightpink'),(18,'inner')]: m.life(i,f'x_life_{c}.jpg')
for i,n in [(18,'d_side'),(17,'d_side2'),(20,'d_top'),(21,'d_sole'),(15,'d_pair'),(27,'d_top2')]: m.det(i,n+'.jpg')
m.dall(7); print('ok')
