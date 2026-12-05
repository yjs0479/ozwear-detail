import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA5048'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA5048'
P=dict(code=CODE,en='MASON',title=['스웨이드 클로그 뮬','버클 스트랩 슬리퍼','발이 편한 풋베드'],
 mat=['소가죽 스웨이드 갑피 · 패브릭 안감','스웨이드 풋베드 · EVA+고무 밑창'],chips=['여성 EU 35 – 42','7가지 컬러'],
 tag_eb='COW SUEDE · BUCKLE CLOG',tag_h=['매일 손이 가는','스웨이드 클로그'],
 tag_p=['앞이 막힌 뮬 모양에 버클 스트랩으로,','쉽게 신고 벗는 데일리 클로그예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='보송한 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','부드러운 결의 매트한 질감이에요.'],
   cards=[('버클 스트랩','발등 둘레<br>조절'),('뮬 디자인','쉽게<br>신고 벗기'),('라운드 토','편안한<br>발가락 공간')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='발 모양 풋베드',p=['발이 닿는 곳은 <b>스웨이드 풋베드</b>,','안감은 <b>패브릭(마이크로파이버)</b>이에요.'],photos=[I+'d_inner.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · EVA + RUBBER',h='가벼운 EVA+고무 밑창',p=['바닥은 <b>EVA+고무</b> 밑창.','밑창 1cm · 풋베드 2cm로 가볍고 편해요.'],photos=[I+'d_sole.jpg',I+'d_side2.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='매일 신는<br><em>스웨이드</em> 클로그',dark_p=['겉은 <b>소가죽 스웨이드</b>, 발밑은 <b>풋베드</b>.','집 앞 산책부터 카페까지 가볍게.'],
 points=[('버클 스트랩','둘레 조절.'),('뮬 클로그','쉽게 신고 벗기.'),('스웨이드','소가죽 스웨이드.'),('7가지 컬러','재고 있는 색만 판매.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('카리부','CARIBOU',I+'d_caribou.jpg'),('샌드','SAND',I+'d_sand.jpg'),('그레이블루','GRAYISH BLUE',I+'d_grayishblue.jpg'),('셸핑크','SHELL PINK',I+'d_shellpink.jpg')],
 details=[[I+'d_pair.jpg'],[I+'d_top2.jpg',I+'d_inner.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Mason (메이슨)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드(스플릿)'),('안감','패브릭(마이크로파이버)'),('풋베드','소가죽 스웨이드'),('밑창','EVA + 고무 (밑창 1cm · 풋베드 2cm)'),('색상','체스트넛 / 블랙 / 초콜릿 / 카리부 / 샌드 / 그레이블루 / 셸핑크'),('사이즈','여성 EU 35 ~ 42')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,43)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','버클 스트랩으로 발등 둘레를 맞출 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','색상·사이즈별 재고가 달라 일부는 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드 특성상 물에 젖으면 얼룩이 생길 수 있고, 새 제품은 인솔 색이 약간 묻어날 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
