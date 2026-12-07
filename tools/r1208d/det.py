import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA5052'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA5052'
P=dict(code=CODE,en='COLTON',title=['5cm 키높이 어글리 스니커즈','소가죽 · 메쉬 투톤','폴리우레탄 청키 밑창'],
 mat=['소가죽(스플릿) · 메쉬 패브릭 갑피','패브릭 안감 · 돈피 깔창 · PU 밑창 5cm'],chips=['여성 EU 35 – 36','블랙 · 베이지화이트 2컬러'],
 tag_eb='COW LEATHER · CHUNKY SNEAKERS',tag_h=['가볍게 키높이','투톤 어글리 스니커즈'],
 tag_p=['볼륨감 있는 청키 밑창에 투톤 레이스,','자연스럽게 5cm 키높이가 되는 데일리 스니커즈예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · LEATHER & MESH',h='소가죽 + 메쉬 갑피',p=['겉은 <b>소가죽(스플릿)</b>과 <b>메쉬 패브릭</b>을 이어 붙였어요.','통기성이 좋고 투톤 라인이 포인트예요.'],
   cards=[('5cm 키높이','자연스럽게<br>다리 길어 보이게'),('투톤 레이스','룩에<br>포인트'),('메쉬 패브릭','가볍고<br>통기성 좋게')],photos=[I+'d_side.jpg',I+'d_inner.jpg']),
  dict(pill='MATERIAL 02 · LINING & INSOLE',h='패브릭 안감 · 돈피 깔창',p=['안감은 부드러운 <b>패브릭</b>, 깔창은 <b>돈피</b>.','발에 닿는 느낌이 편안해요.'],photos=[I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · PU SOLE',h='5cm 청키 밑창',p=['바닥은 가벼운 <b>폴리우레탄(PU)</b> 밑창.','높이 5cm, 홈 패턴으로 미끄럼을 줄였어요.'],photos=[I+'d_sole.jpg',I+'d_sole2.jpg'])],
 logo_where='뒤꿈치 밴드<br>EVERAU 로고',
 dark_h='매일 신는<br><em>키높이</em> 스니커즈',dark_p=['겉은 <b>소가죽 + 메쉬</b>, 바닥은 <b>5cm PU 밑창</b>.','청바지·와이드팬츠·스커트 어디에나 잘 어울려요.'],
 points=[('5cm 키높이','청키한 볼륨 밑창.'),('투톤 디자인','블랙·베이지화이트.'),('메쉬 갑피','가볍고 통기성 좋아요.'),('돈피 깔창','발에 편안해요.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('베이지화이트','BEIGE WHITE',I+'d_beige.jpg')],
 details=[[I+'d_logo.jpg'],[I+'d_back.jpg',I+'d_back2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Colton (콜튼)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽(스플릿) + 메쉬 패브릭'),('안감 · 깔창','패브릭 · 돈피'),('밑창','폴리우레탄 (높이 5cm)'),('색상','블랙 · 베이지화이트'),('사이즈','여성 EU 35 ~ 36')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,37)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','두꺼운 양말을 신을 예정이라면 한 사이즈 업도 좋아요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 35(225mm) · 36(230mm)만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">부드럽게 닦기</div><div class="d">마른 천으로 가볍게<br>먼지를 닦아 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>메쉬 부분은 솔로 가볍게 털고 물세탁은 피해 주세요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
