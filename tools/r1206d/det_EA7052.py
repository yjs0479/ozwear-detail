import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7052'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7052'
P=dict(code=CODE,en='LINDA',title=['스퀘어토 플랫슈즈','부드러운 양가죽','데일리 발레리나 플랫'],
 mat=['양가죽 갑피 · 돈피 안감','돈피 인솔 · 밑창 1.7cm'],chips=['여성 EU 35 – 41','4가지 컬러'],
 tag_eb='LAMB LEATHER · SQUARE FLATS',tag_h=['매일 손이 가는','양가죽 플랫슈즈'],
 tag_p=['네모난 앞코와 낮은 굽으로 가볍게,','발을 부드럽게 감싸는 양가죽 플랫슈즈예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · LAMB LEATHER',h='부드러운 양가죽',p=['겉은 <b>양가죽</b>.','얇고 부드러워 발에 편하게 맞아요.'],
   cards=[('스퀘어토','깔끔한<br>네모 앞코'),('V 라인','발등이<br>날씬해 보이게'),('플랫','밑창 1.7cm<br>가벼운 착화')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='돈피 안감 · 퀼팅 인솔',p=['안감과 인솔은 <b>돈피(돼지가죽)</b>.','퀼팅 쿠션 인솔이라 폭신해요.'],photos=[I+'d_top.jpg',I+'d_side2.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='미끄럼 방지 밑창',p=['바닥은 홈 무늬가 있는 <b>PVC</b> 밑창.','1.7cm 낮은 굽이라 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_pair.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>양가죽</em> 플랫슈즈',dark_p=['겉은 <b>양가죽</b>, 안은 <b>돈피</b>.','출근룩부터 원피스까지 가볍게.'],
 points=[('스퀘어토','깔끔한 앞코.'),('퀼팅 인솔','폭신한 착화감.'),('양가죽','부드러운 가죽.'),('4가지 컬러','그레이 · 세이지그린 · 블랙 · 라이트핑크.')],
 colors=[('그레이','GREY',I+'d_grey.jpg'),('세이지그린','SAGE GREEN',I+'d_green.jpg'),('블랙','BLACK',I+'d_black.jpg'),('라이트핑크','LIGHT PINK',I+'d_lightpink.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Linda (린다)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','양가죽'),('안감 · 인솔','돈피(돼지가죽)'),('밑창','PVC (밑창 높이 1.7cm)'),('색상','그레이 / 세이지그린 / 블랙 / 라이트핑크'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','양가죽은 부드러워 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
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
