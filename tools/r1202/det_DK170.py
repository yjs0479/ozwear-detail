import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk170/img/'; G.OUT='/home/claude/wdk170/out'; CODE='DK170'
P=dict(code=CODE,en='QUILTED ULTRA MINI',title=['다이아몬드 퀼팅 포인트','어그 울트라 미니 부츠','스웨이드 양털부츠'],
 mat=['스웨이드 갑피 · 양털 안감','가벼운 트레드 밑창'],chips=['여성 EU 35 – 41','체스트넛 · 샌드'],
 tag_eb='SUEDE · SHEARLING · QUILTED',tag_h=['옆면 다이아몬드 퀼팅으로','포인트 준 울트라 미니'],
 tag_p=['기본 울트라 미니에 옆면 다이아몬드 퀼팅 스티치.','짧은 기장이라 신고 벗기 편하고 어디에나 잘 어울려요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · SUEDE',h='부드러운 스웨이드',p=['겉은 결이 고운 <b>스웨이드</b>.','옆면 <b>다이아몬드 퀼팅</b>이 포인트예요.'],
   cards=[('퀼팅 포인트','옆면 다이아몬드<br>스티치'),('울트라 미니','신고 벗기 편한<br>짧은 기장'),('뒤꿈치 로고','UGG 로고<br>라벨')],photos=[I+'d_quilt.jpg']),
  dict(pill='MATERIAL 02 · SHEARLING',h='포근한 양털 안감',p=['안쪽 전체가 <b>양털 안감</b>이라','맨발로 신어도 따뜻해요.'],photos=[I+'d_lining.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='트레드 밑창',p=['<b>별 무늬 트레드 밑창</b>으로','미끄럼을 줄이고 편하게 걸어요.'],photos=[I+'d_sole.jpg'])],
 logo_where='뒤꿈치 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>스웨이드</b>, 속은 <b>양털</b>.','다이아몬드 퀼팅으로 기본템에 포인트를 줬어요.'],
 points=[('퀼팅 포인트','옆면 다이아몬드 스티치.'),('울트라 미니','신고 벗기 편해요.'),('양털 안감','맨발로도 따뜻하게.'),('2가지 컬러','체스트넛 · 샌드.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c1.jpg'),('샌드','SAND',I+'d_c2.jpg')],
 details=[[I+'d_life1.jpg',I+'d_life2.jpg'],[I+'d_side.jpg',I+'d_top.jpg'],[I+'d_life3.jpg',I+'d_life4.jpg'],[I+'d_sandpair.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Argyle Ultra Mini Boot'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('안감','양털'),('색상','체스트넛 · 샌드'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','양털 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 · 샌드 모두 EU 35 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
open('full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=os.path.abspath('full.html')); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
