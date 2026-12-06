import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA7074':
    for i,c in [(2,'black'),(10,'gold')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(28,'black'),(44,'gold')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(17,'x_all.jpg'); combo(m,[4,12],'d_all.jpg',dall=True)
    m.sq(22,'x_sole.jpg'); m.sq(5,'x_top.jpg'); m.sq(31,'x_back.jpg'); m.sq(34,'x_box.jpg',logo=False)
    for i,c in [(0,'all'),(5,'black'),(13,'gold'),(7,'detail')]: m.life(i,f'x_life_{c}.jpg',t=0.08,b=0.94)
    for i,n in [(4,'d_side'),(5,'d_top'),(22,'d_sole'),(31,'d_back'),(47,'d_pair'),(19,'d_side2')]: m.det(i,n+'.jpg')
if code=='EA7072':
    for i,c in [(16,'blue'),(2,'beige'),(9,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(73,'blue'),(38,'beige'),(54,'black')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(57,'x_all.jpg'); combo(m,[17,1,8],'d_all.jpg',dall=True)
    m.sq(6,'x_sole.jpg'); m.sq(5,'x_top.jpg'); m.sq(48,'x_back.jpg'); m.sq(40,'x_box.jpg',logo=False)
    m.sq(58,'x_life_all.jpg'); m.sq(59,'x_life_detail.jpg')
    for i,c in [(13,'blue'),(10,'beige'),(16,'black')]: m.life(i,f'x_life_{c}.jpg',t=0.0,b=1.0)
    for i,n in [(1,'d_side'),(5,'d_top'),(6,'d_sole'),(48,'d_back'),(38,'d_pair'),(59,'d_side2')]: m.det(i,n+'.jpg')
print('ok')
