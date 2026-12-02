exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASA084 Nori 뽀글이 반달 숄더백 (체스트넛) — small 00~14 (OMS 드롭박스 White BG 12/03)
sq(0,'o_chestnut.jpg'); sq(1,'x_back.jpg'); sq(2,'x_angle.jpg'); sq(3,'x_side.jpg'); sq(4,'x_angle2.jpg'); sq(5,'x_top.jpg'); sq(6,'x_lie.jpg'); sq(12,'x_open.jpg'); sq(13,'x_bottom.jpg'); sq(14,'x_box.jpg')
for i,n in [(0,'d_front'),(5,'d_top'),(6,'d_lie'),(8,'d_zip'),(9,'d_inside'),(10,'d_open'),(11,'d_lining'),(7,'d_knot'),(3,'d_side'),(14,'d_box')]: det(i,n+'.jpg')
