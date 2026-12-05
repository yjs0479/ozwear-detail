import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7099'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7099'
P=dict(code=CODE,en='HOLIA',title=['스트랩 플랫 샌들', '부드러운 소가죽', '발목 벨크로 스트랩'],
 mat=['소가죽 갑피 · PU 안감', '쿠션 풋베드 · 밑창 2cm'],chips=['여성 EU 35 – 41', '3가지 컬러'],
 tag_eb='COW LEATHER · STRAP SANDALS',tag_h=['걸음이 가벼운', '소가죽 스트랩 샌들'],
 tag_p=['발목 스트랩을 벨크로로 조절해', '벗겨지지 않고 편하게 걷는 샌들이에요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='부드러운 소가죽',p=['겉은 <b>소가죽</b>.','발등을 편하게 감싸 줘요.'],
   cards=[('컷아웃 앞코','시원한<br>오픈 디자인'),('발목 벨크로','벗겨지지 않게<br>길이 조절'),('플랫','밑창 2cm<br>가벼운 착화')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='폭신한 풋베드',p=['발이 닿는 면은 <b>부드러운 쿠션 인솔</b>.','안감은 PU라 맨발로 신기 좋아요.'],photos=[I+'d_top.jpg',I+'d_side2.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='2cm 낮은 밑창',p=['바닥은 홈 무늬가 있는 <b>PVC</b> 밑창.','2cm 낮은 굽이라 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_pair.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='오래 걸어도 편한<br><em>소가죽</em> 샌들',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>2cm</b>.', '원피스·데님 어디에나 가볍게.'],
 points=[('발목 스트랩', '벨크로로 조절.'), ('쿠션 풋베드', '폭신한 착화감.'), ('소가죽', '부드러운 가죽.'), ('3가지 컬러', '화이트 · 블랙 · 누드.')],
 colors=[('화이트','WHITE',I+'d_white.jpg'),('블랙','BLACK',I+'d_black.jpg'),('누드','NUDE',I+'d_nude.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드', 'EVERAU® (에버어그 · 호주)'), ('모델', 'Holia (홀리아)'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('갑피', '소가죽'), ('안감', 'PU'), ('밑창', 'PVC (밑창 높이 2cm)'), ('색상', '화이트 / 블랙 / 누드'), ('사이즈', '여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.', '발목 벨크로 스트랩으로 둘레를 맞출 수 있어요.', '발볼이 넓다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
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
