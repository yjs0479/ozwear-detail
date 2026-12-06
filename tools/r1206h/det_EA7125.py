import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7125'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7125'
P=dict(code=CODE,en='ROVINA',title=['소가죽 리본 플랫슈즈','부드러운 소가죽 갑피','2.5cm 고무 밑창'],
 mat=['소가죽 갑피 · 패브릭 안감','고무 밑창 2.5cm'],chips=['여성 EU 36 – 41','2가지 컬러'],
 tag_eb='COW LEATHER · RIBBON FLATS',tag_h=['사랑스러운 리본','소가죽 발레 플랫'],
 tag_p=['앞코의 가죽 리본 포인트에','쿠션 있는 2.5cm 밑창이라 오래 걸어도 편해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='소가죽 갑피',p=['겉은 부드러운 <b>소가죽</b>.','발등 라인이 깔끔하게 떨어져요.'],
   cards=[('리본 포인트','가죽 리본<br>장식'),('라운드 토','발가락이<br>편안하게'),('밑창','2.5cm<br>쿠션')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='패브릭 안감',p=['안감은 부드러운 <b>패브릭</b>.','뒤꿈치 쪽 밴딩으로 잘 벗겨지지 않아요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='2.5cm 고무 밑창',p=['바닥은 패턴이 있는 <b>고무</b> 밑창.','미끄럼을 줄이고 발이 편해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>소가죽</em> 플랫',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>2.5cm 고무</b>.','원피스·슬랙스·데님 어디에나.'],
 points=[('리본 포인트','사랑스러운 디자인.'),('2.5cm 밑창','편안한 쿠션.'),('소가죽 갑피','부드러운 가죽.'),('2가지 컬러','브라운 · 베이지.')],
 colors=[('브라운','BROWN',I+'d_brown.jpg'),('베이지','BEIGE',I+'d_beige.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Rovina (로비나)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','패브릭'),('밑창','고무 (밑창 높이 2.5cm)'),('색상','브라운 / 베이지'),('사이즈','여성 EU 36 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','가죽 플랫이라 처음엔 조금 단단하고 신을수록 발에 맞아요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림 관리</div><div class="d">가죽 전용 크림으로<br>가끔 닦아 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
