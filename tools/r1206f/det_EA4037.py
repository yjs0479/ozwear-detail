import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA4037'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA4037'
P=dict(code=CODE,en='STEPHANIE',title=['레이스업 워커 부츠','소가죽 갑피','4.5cm 통굽 고무 밑창'],
 mat=['소가죽(스플릿) 갑피 · PU 안감','돈피 인솔 · 고무 밑창 4.5cm'],chips=['여성 EU 35 – 44','4가지 컬러'],
 tag_eb='COW LEATHER · LACE-UP BOOTS',tag_h=['데일리로 신기 좋은','통굽 워커 부츠'],
 tag_p=['도톰한 발목 패딩과 끈 묶는 디자인,','4.5cm 통굽으로 키도 살짝 커 보여요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='튼튼한 소가죽 갑피',p=['겉은 코팅 마감한 <b>소가죽(스플릿)</b>.','관리가 쉽고 형태가 잘 잡혀요.'],
   cards=[('레이스업','발등에 맞게<br>끈 조절'),('발목 패딩','발목을<br>부드럽게'),('통굽','4.5cm<br>키높이')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='PU 안감 · 돈피 인솔',p=['안감은 <b>PU</b>, 인솔은 <b>돈피(돼지가죽)</b>.','발에 닿는 면이 매끄러워요.'],photos=[I+'d_inside.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='4.5cm 고무 통굽',p=['바닥은 홈이 깊은 <b>고무</b> 밑창.','미끄럼을 줄이고 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>통굽</em> 워커 부츠',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>4.5cm 고무</b>.','청바지·스커트 어디에나 잘 어울려요.'],
 points=[('레이스업','발등에 맞게 조절.'),('4.5cm 통굽','키높이 효과.'),('소가죽 갑피','튼튼한 가죽.'),('4가지 컬러','블랙 · 위트 · 크림 · 그레이.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('위트','WHEAT',I+'d_wheat.jpg'),('크림','CREAM',I+'d_cream.jpg'),('그레이','GREY',I+'d_grey.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Stephanie (스테파니)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 (스플릿 · 코팅 마감)'),('안감','PU'),('인솔','돈피(돼지가죽)'),('밑창','고무 (굽 높이 4.5cm)'),('색상','블랙 / 위트 / 크림 / 그레이'),('사이즈','여성 EU 35 ~ 44')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,45)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','끈으로 발등 높이를 맞출 수 있어요.','발볼이 넓거나 두꺼운 양말을 신는다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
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
