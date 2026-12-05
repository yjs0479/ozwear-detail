import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA1015'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA1015'
P=dict(code=CODE,en='FRIDA',title=['리본 끈 드라이빙 모카신','매끈한 소가죽','데일리 플랫 로퍼'],
 mat=['소가죽 갑피 · 돈피 안감','돈피 인솔 · 고무 밑창 0.5cm'],chips=['여성 EU 35 – 41','6가지 컬러'],
 tag_eb='LEATHER · DRIVING MOCCASIN',tag_h=['가볍게 신는','리본 끈 모카신'],
 tag_p=['옆선을 따라 두른 가죽 끈과 앞코 리본,','발을 부드럽게 감싸는 소가죽 모카신이에요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매끈한 소가죽 갑피',p=['겉은 <b>소가죽</b>.','은은한 광의 매끈한 질감이에요.'],
   cards=[('모카신','발을 감싸는<br>스티치'),('리본 끈','앞코<br>포인트'),('플랫','밑창 0.5cm<br>가벼운 착화')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='돈피 안감 · 인솔',p=['안감과 인솔은 <b>돈피(돼지가죽)</b>.','맨발에도 부드럽게 닿아요.'],photos=[I+'d_top.jpg',I+'d_back.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='미끄럼 방지 고무 밑창',p=['바닥은 무늬가 있는 <b>고무</b> 밑창.','운전할 때도 걸을 때도 편해요.'],photos=[I+'d_sole.jpg',I+'d_side2.jpg'])],
 logo_where='뒤꿈치<br>EVERAU 로고',
 dark_h='매일 신는<br><em>소가죽</em> 모카신',dark_p=['겉은 <b>소가죽</b>, 안은 <b>돈피</b>.','출근길부터 주말 나들이까지 가볍게.'],
 points=[('드라이빙 모카신','발을 감싸는 모양.'),('리본 끈','앞코 포인트.'),('소가죽','매끈한 질감.'),('6가지 컬러','고르기 쉬운 데일리 컬러.')],
 colors=[('베이지브라운','BROWN',I+'d_brown.jpg'),('화이트','WHITE',I+'d_white.jpg'),('그레이','GREY',I+'d_grey.jpg'),('핑크','PINK',I+'d_pink.jpg'),('블랙','BLACK',I+'d_black.jpg'),('머스타드','MUSTARD',I+'d_goldenrod.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Frida (프리다)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감 · 인솔','돈피(돼지가죽)'),('밑창','고무 (밑창 높이 0.5cm)'),('색상','베이지브라운 / 화이트 / 그레이 / 핑크 / 블랙 / 머스타드'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','가죽 모카신은 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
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
