import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA7051':
  P=dict(code=CODE,en='MIA',title=['양가죽 골드 장식 로퍼','스퀘어토 미들힐','3.8cm 블록힐'],
   mat=['양가죽(스플릿) 갑피 · 돈피 안감','PVC 밑창 · 블록힐 3.8cm'],chips=['EU 37 – 41','2가지 컬러'],
   tag_eb='SHEEP LEATHER · SQUARE TOE LOAFER',tag_h=['출근룩부터 데일리까지','골드 장식 스퀘어토 로퍼'],
   tag_p=['부드러운 양가죽에 골드 메탈 장식,','3.8cm 블록힐로 편하게 키높이.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · SHEEP LEATHER',h='부드러운 양가죽',p=['갑피는 결이 고운 <b>양가죽(스플릿)</b>.','발에 부드럽게 감겨요.'],
     cards=[('골드 장식','심플하게<br>포인트'),('스퀘어토','발가락<br>여유 있게'),('블록힐','3.8cm<br>안정감')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · LINING',h='돈피 안감 · 깔창',p=['안감과 깔창은 <b>돈피</b>.','땀 흡수가 좋고 오래 신어도 편해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
    dict(pill='MATERIAL 03 · HEEL',h='3.8cm 블록힐',p=['넓은 <b>블록힐 3.8cm</b>, PVC 밑창.','하루 종일 걸어도 안정적이에요.'],photos=[I+'d_sole.jpg',I+'d_side2.jpg'])],
   logo_where='깔창<br>EVERAU 로고',
   dark_h='출근길에도 주말에도<br><em>미들힐</em> 로퍼',dark_p=['갑피는 <b>양가죽</b>, 굽은 <b>3.8cm</b> 블록힐.','슬랙스·원피스·데님 어디에나.'],
   points=[('골드 메탈 장식','심플한 포인트.'),('스퀘어토','발가락이 편안해요.'),('3.8cm 블록힐','적당한 키높이.'),('2가지 컬러','베이지 · 블랙.')],
   colors=[('베이지','BEIGE',I+'d_beige.jpg'),('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'d_back.jpg'],[I+'d_pair.jpg',I+'d_side2.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Mia (미아)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','양가죽(스플릿)'),('안감 · 깔창','돈피'),('밑창','PVC · 굽 높이 3.8cm'),('색상','베이지 / 블랙'),('사이즈','EU 37 ~ 41')],
   size=dict(opts=['x'],note=['x']),
   sz=(list(range(37,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','베이지는 EU 38~41, 블랙은 EU 37·40·41만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
  care='<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>'
if CODE=='EA7084':
  P=dict(code=CODE,en='PANSY',title=['소가죽 페니 로퍼','플랫폼 통굽','3.5cm 키높이'],
   mat=['소가죽 갑피 · 양가죽 안감','고무 밑창 · 통굽 3.5cm'],chips=['EU 35 – 41','2가지 컬러'],
   tag_eb='COW LEATHER · PENNY LOAFER',tag_h=['가볍게 키높이','소가죽 플랫폼 페니 로퍼'],
   tag_p=['매끈한 소가죽에 3.5cm 통굽 고무 밑창,','안감은 부드러운 양가죽이에요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='매끈한 소가죽',p=['갑피는 <b>소가죽</b>.','클래식한 페니 스트랩 디자인.'],
     cards=[('페니 스트랩','클래식<br>디자인'),('라운드토','발가락<br>여유 있게'),('통굽','3.5cm<br>키높이')],photos=[I+'d_brown.jpg']),
    dict(pill='MATERIAL 02 · LINING',h='양가죽 안감 · 돈피 깔창',p=['안감은 부드러운 <b>양가죽</b>, 깔창은 <b>돈피</b>.','맨발로 신어도 편안해요.'],photos=[I+'d_side.jpg',I+'d_top.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='3.5cm 고무 통굽',p=['미끄럼에 강한 <b>고무 밑창</b>, 높이 3.5cm.','폭신하고 안정적이에요.'],photos=[I+'d_sole.jpg',I+'d_pair.jpg'])],
   logo_where='깔창<br>EVERAU 로고',
   dark_h='학생부터 출근룩까지<br><em>플랫폼</em> 페니 로퍼',dark_p=['갑피는 <b>소가죽</b>, 밑창은 <b>고무 3.5cm</b>.','교복·슬랙스·데님 어디에나.'],
   points=[('소가죽 갑피','매끈하고 튼튼해요.'),('양가죽 안감','부드러운 착화감.'),('3.5cm 통굽','가볍게 키높이.'),('2가지 컬러','브라운 · 블랙.')],
   colors=[('브라운','BROWN',I+'d_brown.jpg'),('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'d_back.jpg'],[I+'d_side2.jpg',I+'d_pair.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Pansy (팬지)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽'),('안감','양가죽'),('깔창','돈피'),('밑창','고무 · 높이 3.5cm'),('색상','브라운 / 블랙'),('사이즈','EU 35 ~ 41')],
   size=dict(opts=['x'],note=['x']),
   sz=([35,37,38,39,40,41],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','브라운은 EU 35·37~41, 블랙은 EU 38·40만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
  care='<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>'
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',care).replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림으로 관리</div><div class="d">가죽 전용 크림으로<br>가끔 영양을 주세요.</div>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
