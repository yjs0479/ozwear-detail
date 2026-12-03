# 12/04 등록: ASZ020 Knish 양모 카시트 커버 — OMS 드롭박스 White BG(Ivory 21장, small/NNN.jpg = 정렬 순서)
import os
os.chdir('/home/claude/wASZ020')
exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
from PIL import Image as _I
_I.open(S[17]).rotate(-90, expand=True).save('small/900.jpg', quality=92); S.append('small/900.jpg')
sq(20, 'o_ivory.jpg'); sq(len(S)-1, 'x_front.jpg'); sq(19, 'x_back.jpg'); sq(18, 'x_flat.jpg'); sq(16, 'x_strap.jpg'); sq(13, 'x_top.jpg'); sq(14, 'x_buckle.jpg', box=(60,190,940,900)); sq(11, 'x_pile.jpg', box=(60,190,940,900))
for i, n in [(len(S)-1, 'd_main'), (19, 'd_backfull'), (20, 'd_side'), (18, 'd_flat'), (16, 'd_strap'), (15, 'd_strap2'), (14, 'd_buckle'), (13, 'd_top'), (12, 'd_back'), (11, 'd_pile'), (10, 'd_edge'), (8, 'd_label'), (2, 'd_set'), (5, 'd_bag')]: det(i, n + '.jpg')
print(sorted(os.listdir('img')))
