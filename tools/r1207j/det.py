import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA4041'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA4041'
P=dict(code=CODE,en='GABRIELA',title=['소가죽 레이스업 워커부츠','부드러운 양가죽 안감','안쪽 지퍼 · 4.2cm 고무창'],
 mat=['천연 소가죽 갑피 · 양가죽 안감','돈피 인솔 · 고무 밑창 4.2cm'],chips=['여성 EU 36 – 41','2가지 컬러'],
 tag_eb='COW LEATHER · LACE-UP BOOTS',tag_h=['가을 겨울 데일리','소가죽 워커부츠'],
 tag_p=['끈은 묶어 두고 안쪽 지퍼로 신고 벗는,','통통한 앞코의 소가죽 워커부츠예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매끈한 천연 소가죽',p=['겉은 <b>천연 소가죽</b>.','은은한 광택의 매끈한 가죽이에요.'],
   cards=[('레이스업','발목을<br>단단하게'),('안쪽 지퍼','신고 벗기<br>간편'),('ev 엠보 로고','은은한<br>포인트')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='부드러운 양가죽 안감',p=['안감은 <b>양가죽</b>, 인솔은 <b>돈피(돼지가죽)</b>.','발목에 부드럽게 닿아요.'],photos=[I+'d_inner.jpg',I+'d_side2.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='미끄럼 방지 고무 밑창',p=['바닥은 무늬가 있는 <b>고무</b> 밑창.','4.2cm 두툼한 굽이라 키높이 효과도 있어요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='가을 겨울 매일<br><em>소가죽</em> 워커부츠',dark_p=['겉은 <b>천연 소가죽</b>, 안은 <b>양가죽</b>.','청바지·슬랙스·원피스 어디에나 잘 어울려요.'],
 points=[('발목 워커부츠','통 높이 약 12cm.'),('안쪽 지퍼','신고 벗기 편해요.'),('4.2cm 고무창','키높이 + 미끄럼 방지.'),('2가지 컬러','브라운 · 블랙.')],
 colors=[('브라운','BROWN',I+'d_brown.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_top2.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Gabriela (가브리엘라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','천연 소가죽'),('안감','양가죽'),('인솔','돈피(돼지가죽)'),('밑창','고무 (굽 높이 4.2cm)'),('통 높이 · 둘레','약 12cm · 약 29.5cm'),('색상','브라운 / 블랙'),('사이즈','여성 EU 36 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(36,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','가죽 부츠는 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','브라운은 EU 37~41, 블랙은 EU 36·38·41만 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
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
