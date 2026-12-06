import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7058'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7058'
P=dict(code=CODE,en='BROOKLYN',title=['소가죽 코르크 클로그 뮬','크레이지호스 소가죽','2.5cm 코르크 풋베드'],
 mat=['크레이지호스 소가죽 · 스웨이드 깔창','EVA+코르크 밑창 1cm · 풋베드 2.5cm'],chips=['여성 EU 35 – 40','3가지 컬러'],
 tag_eb='COW LEATHER · CORK CLOG',tag_h=['사계절 데일리','소가죽 코르크 클로그'],
 tag_p=['발 모양을 따라 잡아주는 코르크 풋베드,','앞이 막혀 양말과도 잘 어울려요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · CRAZY HORSE LEATHER',h='크레이지호스 소가죽',p=['겉은 오일감 있는 <b>크레이지호스 소가죽</b>.','신을수록 자연스럽게 길들여져요.'],
   cards=[('소가죽','은은한<br>광택'),('버클 스트랩','발등<br>조절'),('앞막힘','양말과<br>매치')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='코르크 풋베드',p=['깔창은 <b>소가죽 스웨이드</b>, 아치를 받쳐주는 코르크 풋베드.','오래 신어도 편해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='EVA + 코르크 밑창',p=['가벼운 <b>EVA</b> 밑창 1cm, 풋베드 2.5cm.','쿠션감 있게 받쳐줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='사계절 내내<br><em>코르크</em> 클로그',dark_p=['겉은 <b>소가죽</b>, 속은 <b>코르크 풋베드</b>.','출근·여행·데일리 어디에나.'],
 points=[('앞막힘 클로그','양말과 잘 어울려요.'),('코르크 풋베드','편안한 착화감.'),('크레이지호스 소가죽','자연스러운 광택.'),('3가지 컬러','체스트넛 · 블랙 · 초콜릿.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Brooklyn (브루클린)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','크레이지호스 소가죽'),('깔창','소가죽 스웨이드'),('밑창','EVA+코르크 1cm · 풋베드 2.5cm'),('색상','체스트넛 / 블랙 / 초콜릿'),('사이즈','여성 EU 35 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
