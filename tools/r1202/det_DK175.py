import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk175/img/'; G.OUT='/home/claude/wdk175/out'; CODE='DK175'
P=dict(code=CODE,en='QUILTED LOGO LOAFER',title=['양털 로고 밴드','어그 퀼팅 모카신 로퍼','스웨이드 털로퍼'],
 mat=['스웨이드 갑피 · 양털 안감·밴드','도톰한 트레드 밑창'],chips=['여성 EU 35 – 41','체스트넛'],
 tag_eb='SUEDE · SHEARLING · QUILTED',tag_h=['발등을 감싸는 양털 로고 밴드','퀼팅 포인트 털로퍼'],
 tag_p=['발등에 UGG 레터링이 들어간 풍성한 양털 밴드.','옆면 다이아몬드 퀼팅으로 포인트를 줬어요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEARLING BAND',h='양털 로고 밴드',p=['발등을 가로지르는 <b>양털 밴드</b>에','UGG 레터링이 들어가 있어요.'],
   cards=[('로고 밴드','UGG 레터링<br>양털 밴드'),('퀼팅','옆면 다이아몬드<br>스티치'),('로퍼','신고 벗기<br>편한 슬립온')],photos=[I+'d_logo.jpg']),
  dict(pill='MATERIAL 02 · SUEDE',h='부드러운 스웨이드',p=['겉은 결이 고운 <b>스웨이드</b>,','안쪽은 포근한 <b>양털 안감</b>이에요.'],photos=[I+'d_quilt.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='도톰한 트레드 밑창',p=['<b>트레드 밑창</b>으로','실내외 모두 편하게 신어요.'],photos=[I+'d_sole.jpg'])],
 logo_where='발등 밴드<br>UGG 레터링',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>스웨이드</b>, 속은 <b>양털</b>.','양털 로고 밴드와 퀼팅으로 포인트를 줬어요.'],
 points=[('로고 밴드','UGG 레터링 양털.'),('퀼팅','옆면 다이아몬드 스티치.'),('털로퍼','신고 벗기 편해요.'),('체스트넛','가장 많이 찾는 컬러.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c1.jpg')],
 details=[[I+'d_hb.jpg'],[I+'d_life1.jpg',I+'d_life2.jpg'],[I+'d_side.jpg',I+'d_front.jpg'],[I+'d_life3.jpg',I+'d_life4.jpg'],[I+'d_heel.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Argyle Erin Loafer'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('안감','양털'),('색상','체스트넛'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','양털 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 35 ~ 41까지 있어요.']))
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
