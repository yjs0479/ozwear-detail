import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7096'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7096'
P=dict(code=CODE,en='NIKO',title=['소가죽 토링 슬라이드 샌들','소가죽 스트랩','1.5cm 고무 밑창'],
 mat=['소가죽(스플릿) 스트랩 · PU 안감','고무 밑창 1.5cm'],chips=['여성 EU 37 – 40','2가지 컬러'],
 tag_eb='COW LEATHER · TOE-RING SLIDES',tag_h=['툭 신고 나가는','소가죽 토링 슬라이드'],
 tag_p=['엄지 링이 발을 잡아줘서 잘 벗겨지지 않고,','폭신한 풋베드라 오래 걸어도 편해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW LEATHER',h='소가죽 스트랩',p=['겉은 <b>소가죽(스플릿)</b> 와이드 스트랩.','발등을 넓게 감싸 안정적이에요.'],
   cards=[('토링','엄지 링으로<br>잡아줌'),('와이드 스트랩','발등을<br>넓게'),('스퀘어 토','발가락이<br>편안하게')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · FOOTBED',h='쿠션 풋베드',p=['안감은 <b>PU</b>, 도톰한 풋베드.','발바닥이 편안해요.'],photos=[I+'d_top.jpg',I+'d_pair.jpg']),
  dict(pill='MATERIAL 03 · RUBBER SOLE',h='1.5cm 고무 밑창',p=['바닥은 패턴이 있는 <b>고무</b> 밑창.','미끄럼을 줄여줘요.'],photos=[I+'d_sole.jpg',I+'d_back.jpg'])],
 logo_where='스트랩 · 풋베드<br>EVERAU 로고',
 dark_h='여름 내내<br><em>소가죽</em> 슬라이드',dark_p=['겉은 <b>소가죽</b>, 밑창은 <b>1.5cm 고무</b>.','휴양지·데일리 어디에나.'],
 points=[('토링 디자인','잘 벗겨지지 않게.'),('쿠션 풋베드','편안한 착화감.'),('소가죽 스트랩','부드러운 가죽.'),('2가지 컬러','블랙 · 샌드.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('샌드','SAND',I+'d_sand.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_pair.jpg',I+'d_back.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Niko (니코)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 (스플릿)'),('안감','PU'),('밑창','고무 (밑창 높이 1.5cm)'),('색상','블랙 / 샌드'),('사이즈','여성 EU 37 ~ 40')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(37,41)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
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
