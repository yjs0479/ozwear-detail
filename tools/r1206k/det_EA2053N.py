import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA2053N'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA2053N'
P=dict(code=CODE,en='AURELIA II',title=['스웨이드 투스트랩 슬라이드','소가죽 스웨이드','3cm 코르크 풋베드'],
 mat=['소가죽 스웨이드 스트랩 · 마이크로파이버 안감','EVA+고무 밑창 1cm · 풋베드 2cm'],chips=['여성 EU 35 – 41','3가지 컬러'],
 tag_eb='COW SUEDE · TWO STRAP SLIDES',tag_h=['발이 편한 여름','스웨이드 투스트랩 슬라이드'],
 tag_p=['발 모양을 따라 잡아주는 풋베드,','버클 스트랩으로 발등에 맞게 조절해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='소가죽 스웨이드 스트랩',p=['겉은 부드러운 <b>소가죽 스웨이드</b>, 안감은 <b>마이크로파이버</b>.','두 줄 스트랩으로 안정감 있게.'],
   cards=[('투 스트랩','발등을<br>안정감 있게'),('버클 조절','발등에<br>맞게'),('스웨이드','부드러운<br>촉감')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='발 모양 풋베드',p=['깔창은 <b>소가죽 스웨이드</b>, 아치를 받쳐주는 풋베드.','오래 서 있어도 편해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='EVA + 고무 밑창',p=['가벼운 <b>EVA+고무</b> 밑창 1cm, 풋베드 2cm.','쿠션감 있고 미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='여름 내내<br><em>풋베드</em> 슬라이드',dark_p=['겉은 <b>소가죽 스웨이드</b>, 밑창은 <b>EVA+고무</b>.','휴양지·데일리 어디에나.'],
 points=[('투 스트랩 버클','발등 조절.'),('발 모양 풋베드','편안한 착화감.'),('소가죽 스웨이드','부드러운 가죽.'),('3가지 컬러','샌드 · 체스트넛 · 초콜릿.')],
 colors=[('샌드','SAND',I+'d_sand.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Aurelia II (아우렐리아 2)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드(스플릿)'),('안감','마이크로파이버'),('깔창','소가죽 스웨이드(스플릿)'),('밑창','EVA+고무 1cm · 풋베드 2cm'),('색상','샌드 / 체스트넛 / 초콜릿'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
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
