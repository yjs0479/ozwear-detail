import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA7075':
  P=dict(code=CODE,en='YANCY',title=['스웨이드 모카신 뮬','소가죽 스웨이드 · 리본 끈','뒤트임 풋베드 슬리퍼'],
   mat=['소가죽 스웨이드 갑피 · 극세사 안감','스웨이드 깔창 · EVA+고무 밑창'],chips=['남녀공용 EU 35 – 43','3가지 컬러'],
   tag_eb='COW SUEDE · MOCCASIN MULE',tag_h=['쓱 신고 나가는','스웨이드 모카신 뮬'],
   tag_p=['앞은 모카신 스티치와 리본 끈,','뒤는 트여 있어 신고 벗기 편해요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['갑피는 결이 고운 <b>소가죽 스웨이드</b>.','앞코를 따라 손바느질 느낌 스티치.'],
     cards=[('리본 끈','멋으로<br>묶는 끈'),('뒤트임','신고 벗기<br>편하게'),('스티치','모카신<br>디테일')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · FOOTBED',h='발 모양 풋베드 2.2cm',p=['깔창은 <b>소가죽 스웨이드</b>, 발 모양 풋베드 2.2cm.','오래 걸어도 편해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='가벼운 EVA + 고무 밑창',p=['가벼운 <b>EVA</b>에 <b>고무</b>를 더한 밑창 0.8cm.','쿠션감 있고 미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='깔창<br>EVERAU 로고',
   dark_h='동네 산책부터 카페까지<br><em>스웨이드</em> 모카신 뮬',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>발 모양 풋베드</b>.','데님·슬랙스·원피스 어디에나.'],
   points=[('모카신 스티치','앞코 디테일.'),('뒤트임 뮬','쓱 신고 벗어요.'),('남녀공용','EU 35 ~ 43.'),('3가지 컬러','체스트넛 · 샌드 · 초콜릿.')],
   colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('샌드','SAND',I+'d_sand.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
   details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Yancy (얀시)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','극세사 원단'),('깔창','소가죽 스웨이드 · 풋베드 2.2cm'),('밑창','EVA+고무 0.8cm'),('색상','체스트넛 / 샌드 / 초콜릿'),('사이즈','남녀공용 EU 35 ~ 43')],
   size=dict(opts=['x'],note=['x']),
   sz=([35,36,37,38,39,40,41,42,43],'남녀공용 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','컬러마다 있는 사이즈가 달라요 — 옵션에서 확인해 주세요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
if CODE=='EAA043':
  P=dict(code=CODE,en='CONIRA HAT',title=['꽈배기 니트 방울 비니','도톰한 케이블 니트','풍성한 퍼 방울 털모자'],
   mat=['폴리에스터 90% · 울 10% 니트','접어 쓰는 골지 커프'],chips=['FREE 사이즈','3가지 컬러'],
   tag_eb='CABLE KNIT · POM POM BEANIE',tag_h=['겨울 내내 손이 가는','꽈배기 방울 비니'],
   tag_p=['도톰한 꽈배기 짜임에','풍성한 방울로 포근해요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · CABLE KNIT',h='도톰한 꽈배기 니트',p=['<b>폴리에스터 90% · 울 10%</b> 니트.','꽈배기 짜임이라 두툼하고 따뜻해요.'],
     cards=[('꽈배기 니트','도톰한<br>케이블 짜임'),('골지 커프','접어서<br>두 겹으로'),('퍼 방울','풍성한<br>포인트')],photos=[I+'d_knit.jpg',I+'d_cuff.jpg']),
    dict(pill='MATERIAL 02 · POM POM',h='풍성한 방울 포인트',p=['정수리의 <b>큰 방울</b>이','귀엽고 포근한 느낌을 더해요.'],photos=[I+'d_pom.jpg',I+'d_camel.jpg']),
    dict(pill='MATERIAL 03 · DAILY',h='어떤 아우터에도',p=['무지 꽈배기 디자인이라 <b>패딩·코트</b>','어디에나 잘 어울려요.'],photos=[I+'x_life_all2.jpg'])],
   logo_where='심플한<br>꽈배기 니트',
   dark_h='겨울 매일 쓰는<br><em>꽈배기</em> 방울 비니',dark_p=['<b>꽈배기 니트</b>에 <b>골지 커프</b>, 그리고 방울.','3가지 컬러로 골라요.'],
   points=[('꽈배기 니트','도톰하고 따뜻해요.'),('골지 커프','접어서 두 겹.'),('FREE 사이즈','신축성 니트.'),('3가지 컬러','카멜 · 초콜릿 · 블랙.')],
   colors=[('카멜','CAMEL',I+'d_camel.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'d_inside.jpg'],[I+'x_life_camel.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Conira Hat (코니라 햇)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터 90% · 울 10%'),('색상','카멜 / 초콜릿 / 블랙'),('사이즈','FREE (성인)')],
   size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k)
if P['sz']: h=h[:i]+size_html(*P['sz'])+'</body></html>'
else:
  SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
   +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['<b>FREE 사이즈</b> 한 가지예요. 성인 기준이에요.','니트라 <b>신축성</b>이 있어 머리에 맞게 늘어나요.','커프를 접거나 펴서 <b>깊이</b>를 조절해요.'])
   +'<div class="pin">📌 공급사에서 cm 둘레 표기를 주지 않아 사진을 참고해 주세요.</div></div>')
  h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
if CODE=='EA7075':
  B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
else:
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">세탁망 손세탁</div><div class="d">찬물·중성세제로<br>비틀지 말고 눌러 빨아요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>니트 특성상 마찰이 많으면 보풀이 생길 수 있어요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
