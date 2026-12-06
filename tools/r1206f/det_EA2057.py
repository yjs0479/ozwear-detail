import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA2057'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA2057'
P=dict(code=CODE,en='GRETA',title=['테디 퍼 클로그 슬리퍼','포근한 뽀글이 갑피','소가죽 스웨이드 풋베드'],
 mat=['테디 퍼(패브릭) 갑피 · 마이크로파이버 안감','스웨이드 풋베드 · EVA+고무 밑창'],chips=['여성 EU 35 – 41','2가지 컬러'],
 tag_eb='TEDDY FLEECE · CLOG SLIPPERS',tag_h=['쌀쌀한 날 쓱 신는','뽀글이 클로그 슬리퍼'],
 tag_p=['앞이 막힌 클로그 모양에 버클 스트랩,','포근한 테디 퍼로 감싼 슬리퍼예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · TEDDY FLEECE',h='포근한 테디 퍼',p=['겉은 곱슬곱슬한 <b>테디 퍼(패브릭)</b>.','보기만 해도 따뜻한 뽀글이 질감이에요.'],
   cards=[('클로그','앞이 막혀<br>발등까지 포근'),('버클 스트랩','발등 높이에<br>맞게 조절'),('뒤트임','쓱 신고<br>바로 외출')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='소가죽 스웨이드 풋베드',p=['발이 닿는 면은 <b>소가죽 스웨이드</b>.','풋베드 2cm가 발 모양을 받쳐 줘요.'],photos=[I+'d_insole.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='가벼운 EVA+고무 밑창',p=['바닥은 무늬가 있는 <b>EVA+고무</b> 밑창 1cm.','가볍고 미끄럼을 줄여 줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='쓱 신는<br><em>뽀글이</em> 클로그',dark_p=['겉은 <b>테디 퍼</b>, 발바닥은 <b>스웨이드</b>.','집 앞 산책부터 카페까지 가볍게.'],
 points=[('테디 퍼','포근한 뽀글이.'),('버클 스트랩','발등에 맞게 조절.'),('스웨이드 풋베드','부드러운 착화감.'),('2가지 컬러','체스트넛 · 블랙.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Greta (그레타)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','테디 퍼 (패브릭 · 인조)'),('안감','마이크로파이버'),('풋베드','소가죽 스웨이드 (높이 2cm)'),('밑창','EVA+고무 (밑창 높이 1cm)'),('색상','체스트넛 / 블랙'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','버클 스트랩으로 발등 높이를 맞출 수 있어요.','발볼이 넓다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>인조 퍼 특성상 처음에 잔털이 묻어날 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
