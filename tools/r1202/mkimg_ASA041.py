exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
# ASA041 Wooly 양털 손목 파우치 (크림): small 02~19 → 0~17 (00·01은 다른 가방과 같이 찍힌 사진이라 안 씀)
sq(9,'o_cream.jpg'); sq(12,'x_hand.jpg'); sq(13,'x_wrist.jpg'); sq(10,'x_open.jpg'); sq(15,'x_tag.jpg'); sq(6,'x_top.jpg'); sq(4,'x_side.jpg'); sq(8,'x_front2.jpg'); sq(16,'x_angle.jpg'); sq(17,'x_box.jpg')
for i,n in [(8,'d_front'),(10,'d_open'),(15,'d_tag'),(12,'d_hand'),(13,'d_wrist'),(6,'d_top'),(4,'d_side'),(1,'d_close'),(17,'d_box'),(14,'d_hand2')]: det(i,n+'.jpg')
