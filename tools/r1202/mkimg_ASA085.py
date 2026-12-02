exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASA085 Nomi 퍼 반달 숄더백 (브라운) — small 00~19 (OMS 드롭박스 White BG 12/03, 00 태그컷 안 씀)
sq(1,'o_brown.jpg'); sq(2,'x_back.jpg'); sq(7,'x_lie.jpg'); sq(8,'x_lie2.jpg'); sq(9,'x_strap.jpg'); sq(10,'x_top.jpg'); sq(11,'x_open.jpg'); sq(12,'x_open2.jpg'); sq(6,'x_side.jpg'); sq(19,'x_box.jpg')
for i,n in [(1,'d_front'),(7,'d_lie'),(9,'d_strap'),(13,'d_inside'),(11,'d_open'),(5,'d_clasp'),(17,'d_buckle'),(14,'d_zip'),(10,'d_top'),(19,'d_box')]: det(i,n+'.jpg')
