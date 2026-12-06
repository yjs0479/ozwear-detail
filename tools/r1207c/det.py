import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA7061':
  P=dict(code=CODE,en='BROOKLYN MEN',title=['남성 소가죽 코르크 클로그','크레이지호스 소가죽','2.2cm 코르크 풋베드'],
   mat=['크레이지호스 소가죽 · 스웨이드 깔창','EVA 밑창 1cm · 코르크 풋베드 2.2cm'],chips=['남성 EU 41 – 45','2가지 컬러'],
   tag_eb='MEN · COW LEATHER · CORK CLOG',tag_h=['사계절 데일리','남성 소가죽 코르크 클로그'],
   tag_p=['발 모양을 따라 잡아주는 코르크 풋베드,','앞이 막혀 양말과도 잘 어울려요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · CRAZY HORSE LEATHER',h='크레이지호스 소가죽',p=['겉은 오일감 있는 <b>크레이지호스 소가죽</b>.','신을수록 자연스럽게 길들여져요.'],
     cards=[('소가죽','은은한<br>광택'),('버클 스트랩','발등<br>조절'),('앞막힘','양말과<br>매치')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · FOOTBED',h='코르크 풋베드',p=['깔창은 <b>소가죽 스웨이드</b>, 아치를 받쳐주는 코르크 풋베드.','오래 신어도 편해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='가벼운 EVA 밑창',p=['가벼운 <b>EVA</b> 밑창 1cm, 풋베드 2.2cm.','쿠션감 있게 받쳐줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='풋베드<br>EVERAU 로고',
   dark_h='출근부터 주말까지<br><em>코르크</em> 클로그',dark_p=['겉은 <b>소가죽</b>, 속은 <b>코르크 풋베드</b>.','슬랙스·데님·반바지 어디에나.'],
   points=[('앞막힘 클로그','양말과 잘 어울려요.'),('코르크 풋베드','편안한 착화감.'),('크레이지호스 소가죽','자연스러운 광택.'),('2가지 컬러','체스트넛 · 블랙.')],
   colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Brooklyn Men (브루클린 남성)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','크레이지호스 소가죽'),('깔창','소가죽 스웨이드'),('밑창','EVA 1cm · 코르크 풋베드 2.2cm'),('색상','체스트넛 / 블랙'),('사이즈','남성 EU 41 ~ 45')],
   size=dict(opts=['x'],note=['x']),
   sz=([41,42,43,44,45],'남성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛은 EU 41~45, 블랙은 EU 41·43·44만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
if CODE=='EA7100':
  P=dict(code=CODE,en='ISOLA',title=['스웨이드 투스트랩 슬라이드','남녀공용 버클 샌들','3cm 코르크 풋베드'],
   mat=['소가죽 스웨이드 스트랩 · 극세사 안감','EVA+고무 밑창 1cm · 풋베드 2cm'],chips=['남녀공용 EU 40 – 44','초콜릿'],
   tag_eb='COW SUEDE · TWO STRAP SLIDES',tag_h=['발이 편한 데일리','스웨이드 투스트랩 슬라이드'],
   tag_p=['발 모양을 따라 잡아주는 코르크 풋베드,','버클 스트랩으로 발등에 맞게 조절해요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['스트랩은 결이 고운 <b>소가죽 스웨이드</b>.','두 줄 스트랩으로 안정감 있게.'],
     cards=[('투 스트랩','발등을<br>안정감 있게'),('버클 조절','발등에<br>맞게'),('남녀공용','EU 40<br>~ 44')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · FOOTBED',h='코르크 풋베드',p=['아치를 받쳐주는 <b>코르크 풋베드</b>, 높이 2cm.','오래 서 있어도 편해요.'],photos=[I+'d_top.jpg',I+'d_side2.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='EVA + 고무 밑창',p=['가벼운 <b>EVA</b>에 미끄럼을 줄이는 <b>고무</b> 밑창 1cm.','쿠션감 있게 받쳐줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='풋베드<br>EVERAU 로고',
   dark_h='봄부터 가을까지<br><em>스웨이드</em> 슬라이드',dark_p=['스트랩은 <b>소가죽 스웨이드</b>, 밑창은 <b>EVA+고무</b>.','휴양지·데일리 어디에나.'],
   points=[('투 스트랩 버클','발등 조절.'),('코르크 풋베드','편안한 착화감.'),('남녀공용 큰 사이즈','EU 40 ~ 44.'),('초콜릿 컬러','깊은 브라운 스웨이드.')],
   colors=[('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
   details=[[I+'d_pair.jpg'],[I+'d_top.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Isola (이솔라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','극세사 원단'),('밑창','EVA+고무 1cm · 풋베드 2cm'),('색상','초콜릿'),('사이즈','남녀공용 EU 40 ~ 44')],
   size=dict(opts=['x'],note=['x']),
   sz=([40,41,42,43,44],'남녀공용 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 40~44 (250~295mm)만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
if CODE=='EA7061': B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림으로 관리</div><div class="d">가죽 전용 크림으로<br>가끔 영양을 주세요.</div>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
