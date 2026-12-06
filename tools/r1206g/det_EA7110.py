import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7110'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7110'
P=dict(code=CODE,en='ALTON',title=['소가죽 페니 로퍼','광택 소가죽 갑피','3.2cm 고무 통굽'],
 mat=['소가죽 갑피 · 돈피 안감','돈피 인솔 · 고무 밑창 3.2cm'],chips=['여성 EU 35 – 41','2가지 컬러'],
 tag_eb='COW LEATHER · PENNY LOAFERS',tag_h=['어디에나 잘 어울리는','클래식 페니 로퍼'],
 tag_p=['은은한 광택 소가죽에 도톰한 통굽,','단정하면서도 키가 살짝 커 보여요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='광택 소가죽 갑피',p=['겉은 은은한 광택의 <b>소가죽</b>.','형태가 잘 잡히고 관리가 쉬워요.'],
   cards=[('페니 스트랩','클래식한<br>디자인'),('라운드 토','발가락이<br>편안하게'),('통굽','3.2cm<br>키높이')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · LINING',h='돈피 안감 · 인솔',p=['안감과 인솔은 <b>돈피(돼지가죽)</b>.','통기가 잘 되고 발에 닿는 면이 부드러워요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='3.2cm 고무 통굽',p=['바닥은 홈이 깊은 <b>고무</b> 밑창.','미끄럼을 줄이고 오래 걸어도 편해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='인솔<br>EVERAU 로고',
 dark_h='매일 신는<br><em>소가죽</em> 로퍼',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>3.2cm 고무</b>.','청바지·슬랙스·스커트 어디에나.'],
 points=[('페니 로퍼','클래식 디자인.'),('3.2cm 통굽','키높이 효과.'),('소가죽 갑피','은은한 광택.'),('2가지 컬러','초콜릿 · 블랙.')],
 colors=[('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Alton (알톤)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','돈피(돼지가죽)'),('인솔','돈피(돼지가죽)'),('밑창','고무 (밑창 높이 3.2cm)'),('색상','초콜릿 / 블랙'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.','가죽 로퍼라 처음엔 조금 단단하고 신을수록 발에 맞아요.'],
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
