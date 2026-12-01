# 사용: python3 slice.py <FULL.jpg> <출력폴더> <접두어>  — 2000px 이하 같은 높이로 자름
import sys,math; from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; n=math.ceil(H/2000); s=math.ceil(H/n)
for i in range(n): im.crop((0,i*s,W,min(H,(i+1)*s))).save(f'{sys.argv[2]}/{sys.argv[3]}_{i+1:02d}.jpg',quality=90)
print(sys.argv[3],n,s)
