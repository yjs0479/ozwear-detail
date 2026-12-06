import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7034'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7034'
P=dict(code=CODE,en='BERA',title=['소가죽 빅버클 슬라이드 샌들','소가죽 와이드 스트랩','2.3cm 밑창'],
 mat=['소가죽 스트랩 · 마이크로파이버 안감','PVC 밑창 2.3cm'],chips=['여성 EU 35 – 41','3가지 컬러'],
 tag_eb='COW LEATHER · BUCKLE SLIDES',tag_h=['포인트 하나로 끝나는','소가죽 빅버클 슬라이드'],
 tag_p=['큼직한 골드 버클이 포인트,','쿠션 풋베드라 오래 걸어도 편해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='소가죽 와이드 스트랩',p=['겉은 부드러운 <b>소가죽</b> 와이드 스트랩.','발등을 넓게 감싸 안정적이에요.'],
   cards=[('빅 버클','골드 버클<br>포인트'),('와이드 스트랩','발등을<br>넓게'),('라운드 토','발가락이<br>편안하게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='쿠션 풋베드',p=['안감은 <b>마이크로파이버</b>, 도톰한 풋베드.','발바닥이 편안해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='2.3cm 밑창',p=['바닥은 패턴이 있는 <b>PVC</b> 밑창 2.3cm.','미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='여름 내내<br><em>소가죽</em> 슬라이드',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>2.3cm</b>.','휴양지·데일리 어디에나.'],
 points=[('빅 버클','심플한 골드 포인트.'),('쿠션 풋베드','편안한 착화감.'),('소가죽 스트랩','부드러운 가죽.'),('3가지 컬러','화이트 · 블랙 · 베이지.')],
 colors=[('화이트','WHITE',I+'d_white.jpg'),('블랙','BLACK',I+'d_black.jpg'),('베이지','BEIGE',I+'d_beige.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Bera (베라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','마이크로파이버'),('밑창','PVC (밑창 높이 2.3cm)'),('색상','화이트 / 블랙 / 베이지'),('사이즈','여성 EU 35 ~ 41')],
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
