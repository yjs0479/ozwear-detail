import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7094'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7094'
P=dict(code=CODE,en='SUVEL',title=['소가죽 리본 발레 플랫','부드러운 소가죽 갑피','1.5cm 낮은 굽'],
 mat=['소가죽 갑피 · 양가죽 인솔','마이크로파이버 안감 · PVC 밑창 1.5cm'],chips=['여성 EU 35 – 41','2가지 컬러'],
 tag_eb='COW LEATHER · BALLET FLATS',tag_h=['발을 감싸는','소가죽 리본 플랫'],
 tag_p=['뒤꿈치 밴딩이 발을 부드럽게 잡아주고,','양가죽 인솔이라 맨발로 신어도 편해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='소가죽 갑피',p=['겉은 부드러운 <b>소가죽</b>.','앞코 리본으로 단정하고 사랑스러워요.'],
   cards=[('리본 포인트','가죽 리본<br>장식'),('스퀘어 토','발가락이<br>편안하게'),('밴딩','뒤꿈치<br>잡아줌')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · INSOLE',h='양가죽 인솔',p=['발바닥에 닿는 인솔은 <b>양가죽</b>, 안감은 <b>마이크로파이버</b>.','부드럽고 땀이 차지 않게.'],photos=[I+'d_inside.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='1.5cm PVC 밑창',p=['바닥은 가볍고 잘 휘는 <b>PVC</b> 밑창.','낮은 굽이라 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>소가죽</em> 플랫',dark_p=['겉은 <b>소가죽</b>, 인솔은 <b>양가죽</b>.','원피스·슬랙스·데님 어디에나.'],
 points=[('리본 포인트','사랑스러운 디자인.'),('양가죽 인솔','맨발에도 부드럽게.'),('소가죽 갑피','부드러운 가죽.'),('2가지 컬러','블랙 · 카멜.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('카멜','CAMEL',I+'d_camel.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Suvel (수벨)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','마이크로파이버'),('인솔','양가죽'),('밑창','PVC (밑창 높이 1.5cm)'),('색상','블랙 / 카멜'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','가죽 플랫이라 처음엔 조금 단단하고 신을수록 발에 맞아요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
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
