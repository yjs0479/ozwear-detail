# 상세 3종 8조각 + 썸네일 복사 → r1206ev/CODE
import sys, os, glob, shutil, math
from PIL import Image
c = sys.argv[1]; W = '/home/claude/w' + c; O = f'/home/claude/ozwear-detail/r1206ev/{c}'; os.makedirs(O, exist_ok=True)
for pre, f in [('cp', 'FULLBIG.jpg'), ('nd', 'ND_FULL.jpg'), ('hj', 'HJ_FULL.jpg')]:
    im = Image.open(f'{W}/out/{c}/{f}').convert('RGB'); n = 8; h = math.ceil(im.height / n)
    for i in range(n): im.crop((0, i * h, im.width, min(im.height, (i + 1) * h))).save(f'{O}/{pre}_{i+1:02d}.jpg', quality=88)
for f in glob.glob(W + '/img/[ox]_*.jpg'): shutil.copy(f, O)
print(c, len(os.listdir(O)))
