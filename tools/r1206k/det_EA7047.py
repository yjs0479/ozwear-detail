import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7047'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7047'
P=dict(code=CODE,en='BLAKE',title=['소가죽 골드링 발레 플랫','부드러운 소가죽','1.6cm 굽'],
 mat=['소가죽 갑피 · 돈피 깔창','PVC 밑창 1.6cm'],chips=['여성 EU 35 – 41','3가지 컬러'],
 tag_eb='COW LEATHER · BALLET FLATS',tag_h=['출근룩·데일리','소가죽 발레 플랫'],
 tag_p=['발을 감싸는 부드러운 소가죽,','골드 링 장식으로 단정하게 포인트.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='부드러운 소가죽',p=['겉은 <b>소가죽</b>, 뒤꿈치 밴딩으로 발에 착 감겨요.','골드 링 장식이 포인트.'],
   cards=[('소가죽','부드럽게<br>밀착'),('골드 링','단정한<br>포인트'),('밴딩','뒤꿈치<br>편안')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='돈피 깔창',p=['안감은 <b>마이크로파이버</b>, 깔창은 <b>돈피</b>.','땀을 잘 흡수해 쾌적해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='PVC 미끄럼 방지 밑창',p=['돌기 패턴 <b>PVC</b> 밑창, 굽 1.6cm.','가볍고 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='매일 신는<br><em>소가죽</em> 플랫',dark_p=['겉은 <b>소가죽</b>, 깔창은 <b>돈피</b>.','출근·모임·데일리 어디에나.'],
 points=[('골드 링 장식','단정한 포인트.'),('뒤꿈치 밴딩','발에 착 감겨요.'),('소가죽 · 돈피','부드러운 가죽.'),('3가지 컬러','베이지 · 블랙 · 크림.')],
 colors=[('베이지','BEIGE',I+'d_nude.jpg'),('블랙','BLACK',I+'d_black.jpg'),('크림','CREAM',I+'d_cream.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Blake (블레이크)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','마이크로파이버'),('깔창','돈피 (돼지가죽)'),('밑창','PVC · 굽 1.6cm'),('색상','베이지 / 블랙 / 크림'),('사이즈','여성 EU 35 ~ 41')],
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
