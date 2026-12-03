# 12/04 등록: ASZ037 스퀘어·ASZ038 라운드 양털 방석 — OMS 드롭박스 White BG(网站白底) 색별 _1~_6
import sys, os, glob
c = sys.argv[1]; W = '/home/claude/w' + c; os.makedirs(W + '/img', exist_ok=True); os.chdir(W)
import shutil; shutil.copy('/home/claude/ozwear-detail/tools/r1202/logo.png', 'logo.png')
exec(open('/home/claude/ozwear-detail/tools/r1202/mkimg_hdr.py').read())
base = '/tmp/claude-0/dl/' + c + '/w/#U7f51#U7ad9#U767d#U5e95/'
COL = {'ASZ037': {'koala': 'Koala', 'kangaroo': 'Kangaroo', 'whitesheep': 'White sheep', 'greysheep': 'Grey sheep'},
       'ASZ038': {'koala': 'Koala', 'panda': 'Panda', 'polarbear': 'Polar bear', 'bearpaw': 'Bear paw'}}[c]
def grid(idx, out):
    c = Image.new('RGB', (1000, 1000), 'white')
    for k, i in enumerate(idx):
        im = trim(S[i]); im.thumbnail((380, 360), Image.LANCZOS); cx = 290 + (k % 2) * 420; cy = 365 + (k // 2) * 400
        c.paste(im, (cx - im.width // 2, cy - im.height // 2))
    c.paste(LOGO, (660, 28), LOGO); c.save('img/' + out, quality=92)
S = []
for en, d in COL.items():
    fs = sorted(glob.glob(base + d + '/*_[1-6].jpg')); assert len(fs) == 6, (d, fs)
    for k, f in enumerate(fs): S.append(f)
    i0 = len(S) - 6
    sq(i0, f'o_{en}.jpg'); sq(i0 + 2, f'x_{en}_angle.jpg'); sq(i0 + 1, f'x_{en}_back.jpg'); sq(i0 + 3, f'x_{en}_close.jpg', box=(110, 190, 890, 960))
    det(i0, f'd_{en}.jpg'); det(i0 + 2, f'd_{en}_angle.jpg'); det(i0 + 1, f'd_{en}_back.jpg'); det(i0 + 3, f'd_{en}_close.jpg'); det(i0 + 4, f'd_{en}_label.jpg'); det(i0 + 5, f'd_{en}_care.jpg')
grid([0, 6, 12, 18], 'x_all.jpg'); rowd([0, 6, 12, 18], 'd_all.jpg')
print(c, sorted(os.listdir('img')))
