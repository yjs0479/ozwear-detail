import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
if CODE=='EA7074':
  P=dict(code=CODE,en='FELICIA',title=['반짝이는 글리터 젤리','피셔맨 샌들','1.8cm 바닥'],
   mat=['PVC 글리터 젤리 갑피','PVC 밑창 · 바닥 1.8cm'],chips=['EU 37 – 40','2가지 컬러'],
   tag_eb='GLITTER JELLY · FISHERMAN SANDALS',tag_h=['물에 강한 여름 샌들','반짝이 젤리 피셔맨 샌들'],
   tag_p=['투명한 젤리 소재에 반짝이 글리터,','버클 스트랩으로 발목을 잡아줘요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · JELLY PVC',h='투명 글리터 젤리',p=['갑피는 말랑한 <b>PVC 젤리</b> 소재.','안에 반짝이 글리터가 들어 있어요.'],
     cards=[('물에 강함','비 오는 날<br>물놀이도'),('반짝이','은은한<br>글리터'),('버클','발목<br>스트랩')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · WOVEN',h='엮은 듯한 피셔맨 디자인',p=['앞코를 감싸는 <b>피셔맨</b> 디자인.','발가락이 보호되고 통풍도 잘 돼요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='1.8cm PVC 밑창',p=['도트 패턴 <b>PVC 밑창</b>, 바닥 높이 1.8cm.','미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='정품 박스<br>EVERAU',
   dark_h='바닷가에서도 도심에서도<br><em>젤리</em> 샌들',dark_p=['갑피·밑창 모두 <b>PVC 젤리</b>, 물에 젖어도 OK.','원피스·데님·쇼츠 어디에나.'],
   points=[('글리터 젤리','은은하게 반짝여요.'),('피셔맨 디자인','앞코를 감싸요.'),('버클 스트랩','발목 고정.'),('2가지 컬러','스파클 블랙 · 스파클 골드.')],
   colors=[('스파클 블랙','SPARKLING BLACK',I+'d_black.jpg'),('스파클 골드','SPARKLING GOLD',I+'d_gold.jpg')],
   details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Felicia (펠리시아)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','PVC (글리터 젤리)'),('밑창','PVC · 바닥 높이 1.8cm'),('색상','스파클 블랙 / 스파클 골드'),('사이즈','EU 37 ~ 40')],
   size=dict(opts=['x'],note=['x']),
   sz=([37,38,39,40],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','젤리 소재는 늘어나지 않아요. 발볼이 넓다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','EU 37~40 (235~255mm)만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
  care='<li>젤리(PVC) 소재는 뜨거운 차 안·직사광선에 두면 변형될 수 있어요.</li>'
if CODE=='EA7071':
  P=dict(code=CODE,en='WAFAA',title=['스퀘어토 가죽 뮬','블로퍼 플랫 슬리퍼','퀼팅 깔창'],
   mat=['소가죽 스플릿 갑피 (양가죽 결 마감)','퀼팅 깔창 · PVC 밑창 1cm'],chips=['EU 35 – 40','2가지 컬러'],
   tag_eb='SQUARE TOE · LEATHER MULES',tag_h=['쓱 신고 나가는','스퀘어토 플랫 뮬'],
   tag_p=['뒤꿈치 없는 블로퍼 디자인,','폭신한 퀼팅 깔창으로 편안해요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · LEATHER',h='매끈한 가죽 갑피',p=['갑피는 <b>소가죽 스플릿</b>에 양가죽 결 마감.','은은한 광택이 고급스러워요.'],
     cards=[('스퀘어토','발가락<br>여유 있게'),('블로퍼','뒤꿈치 없이<br>쓱 신기'),('플랫','1cm<br>낮은 굽')],photos=[I+'d_side.jpg']),
    dict(pill='MATERIAL 02 · INSOLE',h='폭신한 퀼팅 깔창',p=['깔창은 <b>양가죽·극세사</b> 퀼팅.','맨발로 신어도 부드러워요.'],photos=[I+'d_side2.jpg',I+'d_top.jpg']),
    dict(pill='MATERIAL 03 · SOLE',h='1cm PVC 밑창',p=['미끄럼 방지 패턴 <b>PVC 밑창</b>, 높이 1cm.','가볍고 편안해요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
   logo_where='갑피·깔창<br>EVERAU 로고',
   dark_h='출근룩부터 주말까지<br><em>스퀘어토</em> 뮬',dark_p=['갑피는 <b>소가죽 스플릿</b>, 깔창은 <b>퀼팅</b>.','슬랙스·원피스·데님 어디에나.'],
   points=[('스퀘어토','세련된 앞코 라인.'),('블로퍼 디자인','쓱 신고 벗기 편해요.'),('퀼팅 깔창','폭신한 착화감.'),('2가지 컬러','밀키 화이트 · 블랙.')],
   colors=[('밀키 화이트','MILKY WHITE',I+'d_white.jpg'),('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'d_pair.jpg'],[I+'d_top.jpg',I+'d_back.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Wafaa (와파)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스플릿 (양가죽 결 마감)'),('안감','극세사 원단'),('깔창','양가죽 · 극세사'),('밑창','PVC · 높이 1cm'),('색상','밀키 화이트 / 블랙'),('사이즈','EU 35 ~ 40')],
   size=dict(opts=['x'],note=['x']),
   sz=([35,36,37,38,39,40],'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
       ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','밀키 화이트는 EU 35~40, 블랙은 EU 36·37만 있어요.','일부 사이즈·컬러는 재고에 따라 품절일 수 있어요.']))
  care='<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>'
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',care)
if CODE=='EA7071': B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가죽 크림으로 관리</div><div class="d">가죽 전용 크림으로<br>가끔 영양을 주세요.</div>')
if CODE=='EA7074': B.BOT_HTML=B.BOT_HTML.replace('<li>방수 제품이 아니므로 비나 눈이 많은 날에는 착용을 피해주세요.</li>','<li>젤리 소재라 젖은 바닥에서는 미끄러울 수 있으니 조심해 주세요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>글리터 특성상 제품마다 반짝이 분포가 조금씩 달라요.</li>').replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">물로 헹궈 관리</div><div class="d">미지근한 물로 헹구고<br>그늘에서 말려요.</div>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
