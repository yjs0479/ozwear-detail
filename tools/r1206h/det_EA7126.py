import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7126'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7126'
P=dict(code=CODE,en='SOMAYA',title=['소가죽 벨크로 로퍼','부드러운 소가죽 갑피','3.2cm 통굽'],
 mat=['소가죽 갑피 · 돈피/패브릭 안감','PVC 밑창 3.2cm'],chips=['여성 EU 36 – 41','2가지 컬러'],
 tag_eb='COW LEATHER · STRAP LOAFERS',tag_h=['신고 벗기 편한','벨크로 스트랩 로퍼'],
 tag_p=['찍찍이 스트랩으로 발등 높이를 맞추고,','도톰한 통굽이라 오래 걸어도 편해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='소가죽 갑피',p=['겉은 매끈한 <b>소가죽</b>.','모카신 스티치로 단정한 느낌이에요.'],
   cards=[('벨크로 스트랩','발등 높이<br>조절'),('라운드 토','발가락이<br>편안하게'),('통굽','3.2cm<br>키높이')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='돈피 · 패브릭 안감',p=['안감은 <b>돈피(돼지가죽)와 패브릭</b>.','발에 닿는 면이 부드러워요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='3.2cm 통굽 밑창',p=['바닥은 홈이 있는 <b>PVC</b> 통굽 밑창.','가볍고 쿠션감이 있어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='스트랩 · 인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>소가죽</em> 로퍼',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>3.2cm 통굽</b>.','슬랙스·스커트·데님 어디에나.'],
 points=[('벨크로 스트랩','신고 벗기 쉽게.'),('3.2cm 통굽','키높이 효과.'),('소가죽 갑피','매끈한 가죽.'),('2가지 컬러','블랙 · 베이지.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('베이지','BEIGE',I+'d_beige.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Somaya (소마야)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','돈피(돼지가죽) · 패브릭'),('밑창','PVC (밑창 높이 3.2cm)'),('색상','블랙 / 베이지'),('사이즈','여성 EU 36 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','벨크로 스트랩으로 발등 높이를 맞출 수 있어요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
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
