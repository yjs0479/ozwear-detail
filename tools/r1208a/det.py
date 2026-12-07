import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE='EA5046N'; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
P=dict(code=CODE,en='MARY JANE SCHOOL SHOES',title=['소가죽 메리제인 스쿨슈즈','벨크로 스트랩 블랙 단화','3.1cm 고무 밑창'],
 mat=['소가죽 갑피 · 돈피 안감','고무 밑창 3.1cm'],chips=['EU 35 – 38','블랙'],
 tag_eb='COW LEATHER · MARY JANE',tag_h=['한 번에 붙이는','블랙 메리제인 구두'],
 tag_p=['벨크로 스트랩으로 쉽게 신고 벗는,','단정한 블랙 소가죽 단화예요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매끈한 소가죽 갑피',p=['겉은 <b>소가죽(스플릿 레더)</b>.','닦아서 관리하기 쉬운 매끈한 블랙이에요.'],
   cards=[('벨크로','한 번에<br>착 붙여요'),('둥근 앞코','편안한<br>발가락 공간'),('블랙','교복 · 정장<br>어디든')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING · INSOLE',h='돈피 안감 · 쿠션 깔창',p=['안감은 <b>돈피(돼지가죽)</b>.','분리되는 쿠션 깔창이 들어 있어요.'],photos=[I+'d_inner.jpg',I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='미끄럼 줄인 고무 밑창',p=['바닥은 무늬가 있는 <b>고무</b> 밑창.','3.1cm 두께로 오래 걸어도 편안해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='깔창<br>EVERAU 로고',
 dark_h='학교 · 출근 · 데일리<br><em>블랙</em> 메리제인',dark_p=['겉은 <b>소가죽</b>, 안은 <b>돈피</b>.','교복·원피스·슬랙스에 단정하게 어울려요.'],
 points=[('벨크로 스트랩','쉽게 신고 벗기.'),('쿠션 깔창','분리형 깔창.'),('3.1cm 고무창','미끄럼 방지.'),('블랙','EU 35 ~ 38.')],
 colors=[('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_top.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Chris School Shoes II (크리스 스쿨슈즈 II)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 (스플릿 레더)'),('안감','돈피(돼지가죽)'),('밑창','고무 (두께 3.1cm)'),('색상','블랙'),('사이즈','EU 35 ~ 38')],
 size=dict(opts=['x'],note=['x']),
 sz=([35,36,37,38],'사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','가죽 구두는 신을수록 발에 맞게 길들여져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 35 ~ 38 (225 ~ 240mm)만 판매해요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
RPL='<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>'
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림 관리</div><div class="d">가끔 가죽 전용 크림으로<br>닦아 주세요.</div>')
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',RPL)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
