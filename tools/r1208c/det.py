import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA5053'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA5053'
P=dict(code=CODE,en='EDIE',title=['실버 메탈릭 스니커즈','소가죽 · 양가죽 안감','3cm 고무 밑창'],
 mat=['소가죽 갑피 · 양가죽 안감·깔창','고무 밑창 · 밑창 두께 3cm'],chips=['여성 EU 35 – 38','실버 1컬러'],
 tag_eb='COW LEATHER · TRAINER SNEAKERS',tag_h=['사계절 데일리','실버 독일군 스니커즈'],
 tag_p=['반짝이는 실버 소가죽에 아이보리 밴드,','어떤 옷에도 포인트가 되는 로우탑 스니커즈예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='메탈릭 소가죽 갑피',p=['겉은 은은하게 빛나는 <b>실버 소가죽</b>.','아이보리 밴드와 스티치로 깔끔하게 마무리했어요.'],
   cards=[('메탈릭 실버','룩에<br>포인트'),('로우탑','가볍고<br>편안하게'),('끈 조절','발에<br>맞춰 핏 조절')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · SHEEP LEATHER',h='부드러운 양가죽 안감',p=['안감과 깔창은 <b>양가죽</b>.','맨발에 닿아도 부드럽고 통기성이 좋아요.'],photos=[I+'d_inner.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='3cm 고무 밑창',p=['바닥은 미끄럼을 줄인 <b>고무</b> 밑창.','두께 3cm라 걷기 편하고 살짝 키높이 효과도 있어요.'],photos=[I+'d_sole.jpg',I+'d_sole2.jpg'])],
 logo_where='옆면 밴드<br>EVERAU 로고',
 dark_h='사계절 매일<br><em>실버</em> 스니커즈',dark_p=['겉은 <b>소가죽</b>, 안은 <b>양가죽</b>.','청바지·슬랙스·스커트 어디에나 잘 어울려요.'],
 points=[('로우탑 스니커즈','클래식 트레이너 디자인.'),('양가죽 안감','부드럽고 쾌적해요.'),('3cm 고무 밑창','쿠션감 + 미끄럼 방지.'),('메탈릭 실버','데일리룩 포인트.')],
 colors=[('실버','SILVER',I+'d_silver.jpg')],
 details=[[I+'d_toe.jpg'],[I+'d_pair.jpg',I+'d_logo.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Edie (에디)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 (메탈릭 실버)'),('안감 · 깔창','양가죽'),('밑창','고무 (두께 3cm)'),('색상','실버'),('사이즈','여성 EU 35 ~ 38')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,39)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','두꺼운 양말을 신을 예정이라면 한 사이즈 업도 좋아요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','실버 EU 35~38만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">부드럽게 닦기</div><div class="d">마른 천으로 가볍게<br>먼지를 닦아 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>메탈릭 가죽 특성상 접히는 부분에 주름이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
