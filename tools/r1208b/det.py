import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA4024'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA4024'
P=dict(code=CODE,en='LEWIS',title=['스웨이드 웨스턴 미들부츠','뾰족 앞코 · 뒷지퍼','4.7cm 고무 굽'],
 mat=['소가죽 스웨이드 갑피 · 패브릭 안감','고무 밑창 · 굽 4.7cm'],chips=['여성 EU 35 – 40','2가지 컬러'],
 tag_eb='COW SUEDE · WESTERN BOOTS',tag_h=['가을 겨울 데일리','스웨이드 웨스턴부츠'],
 tag_p=['뒤쪽 지퍼로 쉽게 신고 벗는,','뾰족 앞코의 스웨이드 웨스턴 미들부츠예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','보송한 결이 살아 있는 웨스턴 스티치 디자인이에요.'],
   cards=[('웨스턴 스티치','은은한<br>포인트'),('뒷지퍼','신고 벗기<br>간편'),('뾰족 앞코','다리 라인<br>길어 보이게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='포근한 패브릭 안감',p=['안감은 부드러운 <b>패브릭</b>.','발목과 종아리에 포근하게 닿아요.'],photos=[I+'d_inner.jpg',I+'d_zip.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='4.7cm 고무 굽',p=['바닥은 <b>고무</b> 밑창.','4.7cm 블록 굽이라 키높이 효과도 있어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='옆면<br>EVERAU 로고',
 dark_h='가을 겨울 매일<br><em>스웨이드</em> 웨스턴부츠',dark_p=['겉은 <b>소가죽 스웨이드</b>, 안은 <b>패브릭</b>.','청바지·롱스커트·원피스 어디에나 잘 어울려요.'],
 points=[('웨스턴 미들부츠','뾰족 앞코 디자인.'),('뒷지퍼','신고 벗기 편해요.'),('4.7cm 고무굽','키높이 + 안정감.'),('2가지 컬러','카키 · 블랙.')],
 colors=[('카키','KHAKI',I+'d_khaki.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_logo.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Lewis (루이스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','패브릭'),('밑창','고무 (굽 높이 4.7cm)'),('색상','카키 / 블랙'),('사이즈','여성 EU 35 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뾰족 앞코라 발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','두꺼운 양말을 신을 예정이라면 한 사이즈 업도 좋아요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','카키는 EU 35~37·39, 블랙은 EU 36·40만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>스웨이드 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
