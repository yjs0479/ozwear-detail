import sys; sys.path.insert(0,'/home/claude/ozwear-detail/tools/r1206j'); from common import *
code=sys.argv[1]; m=M(code)
if code=='EA7051':
    for i,c in [(44,'beige'),(51,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(9,'beige'),(28,'black')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(41,'x_all.jpg'); combo(m,[44,51],'d_all.jpg',dall=True)
    m.sq(8,'x_sole.jpg'); m.sq(14,'x_top.jpg'); m.sq(17,'x_back.jpg'); m.sq(20,'x_box.jpg',logo=False)
    for i,c in [(13,'all'),(16,'beige'),(2,'black'),(10,'detail')]: m.life(i,f'x_life_{c}.jpg')
    for i,n in [(3,'d_side'),(14,'d_top'),(8,'d_sole'),(17,'d_back'),(10,'d_pair'),(12,'d_side2')]: m.det(i,n+'.jpg')
if code=='EA7084':
    for i,c in [(22,'brown'),(6,'black')]: m.sq(i,f'o_{c}.jpg'); m.det(i,f'd_{c}.jpg')
    for i,c in [(24,'brown'),(8,'black')]: m.sq(i,f'x_pair_{c}.jpg')
    m.sq(34,'x_all.jpg'); combo(m,[22,6],'d_all.jpg',dall=True)
    m.sq(20,'x_sole.jpg'); m.sq(28,'x_top.jpg'); m.sq(29,'x_back.jpg'); m.sq(32,'x_box.jpg',logo=False)
    for i,c in [(36,'all'),(27,'brown'),(14,'black'),(21,'detail')]: m.sq(i,f'x_life_{c}.jpg')
    for i,n in [(21,'d_side'),(28,'d_top'),(20,'d_sole'),(29,'d_back'),(26,'d_pair'),(35,'d_side2')]: m.det(i,n+'.jpg')
print('ok')
