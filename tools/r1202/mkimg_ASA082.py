exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASA082 Orven 쉽스킨 반달 숄더백 (초콜릿) — small 00~18 (OMS 드롭박스 White BG 12/03 03:5x)
sq(6,'o_chocolate.jpg'); sq(3,'x_front.jpg'); sq(0,'x_hang.jpg'); sq(2,'x_angle.jpg'); sq(4,'x_side.jpg'); sq(1,'x_top.jpg'); sq(9,'x_back.jpg'); sq(10,'x_strap.jpg'); sq(11,'x_open.jpg'); sq(18,'x_box.jpg')
for i,n in [(6,'d_front'),(8,'d_logo'),(13,'d_open'),(15,'d_inside'),(16,'d_pocket'),(14,'d_zip'),(17,'d_strap'),(7,'d_side'),(0,'d_hang'),(18,'d_box'),(10,'d_strap2')]: det(i,n+'.jpg')
