import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/wdk193/img/'; G.OUT='/home/claude/wdk193/out'; CODE='DK193'
P=dict(code=CODE,en='FLUFFY CUFF MINI',title=['풍성한 양털 퍼 칼라','어그 플랫폼 울트라 미니','스웨이드 양털부츠'],
 mat=['스웨이드 갑피 · 양털 안감 · 퍼 칼라','도톰한 플랫폼 밑창'],chips=['여성 EU 35 – 41','체스트넛 · 샌드'],
 tag_eb='SUEDE · SHEARLING · PLATFORM',tag_h=['발목을 감싸는 풍성한 퍼 칼라','플랫폼 울트라 미니 부츠'],
 tag_p=['입구를 넉넉하게 덮는 풍성한 퍼 칼라.','도톰한 플랫폼 밑창으로 키도 살짝 높여 줘요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · FUR CUFF',h='풍성한 퍼 칼라',p=['발목 입구를 <b>풍성한 퍼</b>가 감싸서','보기에도, 신어도 포근해요.'],
   cards=[('퍼 칼라','발목을 감싸는<br>풍성한 퍼'),('플랫폼','도톰한<br>플랫폼 밑창'),('울트라 미니','신고 벗기 편한<br>짧은 기장')],photos=[I+'d_fur.jpg']),
  dict(pill='MATERIAL 02 · SUEDE',h='부드러운 스웨이드',p=['겉은 결이 고운 <b>스웨이드</b>.','뒤꿈치에 UGG 로고 라벨이 있어요.'],photos=[I+'d_suede.jpg',I+'d_label.jpg']),
  dict(pill='MATERIAL 03 · OUTSOLE',h='도톰한 플랫폼 밑창',p=['<b>플랫폼 밑창</b>과 트레드 패턴으로','미끄럼을 줄이고 편하게 걸어요.'],photos=[I+'d_sole.jpg'])],
 logo_where='뒤꿈치 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>스웨이드</b>, 속은 <b>양털</b>.','풍성한 퍼 칼라로 한겨울에도 따뜻해요.'],
 points=[('퍼 칼라','풍성하고 포근하게.'),('플랫폼','키 높이 효과.'),('울트라 미니','신고 벗기 편해요.'),('2가지 컬러','체스트넛 · 샌드.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c1.jpg'),('샌드','SAND',I+'d_c2.jpg')],
 details=[[I+'d_duo.jpg'],[I+'d_life1.jpg',I+'d_life2.jpg'],[I+'d_side.jpg',I+'d_top.jpg'],[I+'d_life3.jpg',I+'d_life4.jpg'],[I+'d_duo2.jpg']],
 info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Raffia Ultra Mini Boot'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('안감','양털'),('색상','체스트넛 · 샌드'),('사이즈','여성 EU 35 ~ 41')],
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
