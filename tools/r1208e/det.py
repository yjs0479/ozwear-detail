import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7010'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7010'
P=dict(code=CODE,en='PATTY',title=['체인 장식 통굽 로퍼','소가죽 · 4.5cm 키높이','가벼운 EVA 트랙 밑창'],
 mat=['소가죽 갑피 · 돈피 안감','EVA 트랙 밑창 · 굽 4.5cm'],chips=['여성 EU 36 – 40','화이트 1컬러'],
 tag_eb='COW LEATHER · CHAIN LOAFER',tag_h=['골드 체인 포인트','통굽 로퍼'],
 tag_p=['클래식한 로퍼에 골드 체인 장식을 더하고,','가벼운 EVA 통굽으로 4.5cm 키높이 효과까지 주는 데일리 로퍼예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매끈한 소가죽 갑피',p=['겉은 부드러운 <b>소가죽</b>으로 만들었어요.','앞코의 스티치 라인과 <b>골드 체인</b>이 포인트예요.'],
   cards=[('4.5cm 키높이','자연스럽게<br>다리 길어 보이게'),('골드 체인','룩에<br>포인트'),('EVA 밑창','두툼해도<br>가볍게')],photos=[I+'d_chain.jpg',I+'d_toe.jpg']),
  dict(pill='MATERIAL 02 · LINING & INSOLE',h='돈피 안감 · 쿠션 깔창',p=['안감은 발에 닿는 느낌이 부드러운 <b>돈피</b>.','통기 구멍이 있는 깔창이라 편안해요.'],photos=[I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · EVA SOLE',h='4.5cm 트랙 밑창',p=['바닥은 가벼운 <b>EVA</b> 트랙 밑창.','굽 높이 4.5cm, 깊은 홈 패턴으로 미끄럼을 줄였어요.'],photos=[I+'d_sole.jpg',I+'d_sole2.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='매일 신는<br><em>체인 로퍼</em>',dark_p=['겉은 <b>소가죽</b>, 바닥은 <b>4.5cm EVA 통굽</b>.','슬랙스·청바지·스커트·교복 어디에나 잘 어울려요.'],
 points=[('4.5cm 키높이','가벼운 EVA 통굽.'),('골드 체인','고급스러운 포인트.'),('소가죽 갑피','부드럽고 매끈해요.'),('돈피 안감','발에 편안해요.')],
 colors=[('화이트','WHITE',I+'d_white.jpg')],
 details=[[I+'d_inner.jpg'],[I+'d_back.jpg',I+'d_heel.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Patty (패티)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','돈피'),('밑창','EVA (굽 높이 4.5cm)'),('색상','화이트'),('사이즈','여성 EU 36 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','로퍼는 끈이 없어 너무 크면 벗겨질 수 있어요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 36(230mm) ~ 40(250-255mm)까지 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">부드럽게 닦기</div><div class="d">마른 천으로 가볍게<br>먼지를 닦아 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 전용 크림으로 가끔 관리하면 오래 신을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
