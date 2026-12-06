import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEA7117'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EA7117'
P=dict(code=CODE,en='ROVELLE',title=['양털 스트랩 슬라이드','소가죽 스웨이드 · 양털 안감','버클로 길이 조절'],
 mat=['소가죽 스웨이드 갑피 · 양털 안감','스웨이드 풋베드 · EVA 밑창 1cm'],chips=['여성 EU 35 – 41','3가지 컬러'],
 tag_eb='SHEEPSKIN · BUCKLE SLIDES',tag_h=['겨울에도 맨발로 포근한','양털 스트랩 슬라이드'],
 tag_p=['두 줄 스트랩 안쪽을 양털로 감싸','발등이 따뜻하고 부드러워요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','스터드 장식이 포인트예요.'],
   cards=[('투 스트랩','두 줄로<br>안정감 있게'),('버클','발등 높이에<br>맞게 조절'),('슬라이드','쓱 신고<br>바로 외출')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · SHEEPSKIN',h='스트랩 안쪽 양털',p=['스트랩 안감은 <b>양털(양모피 일체형)</b>.','발등에 닿는 면이 포근해요.'],photos=[I+'d_strap.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 03 · SOLE',h='1cm EVA 밑창',p=['바닥은 가벼운 <b>EVA 발포</b> 밑창.','코르크 느낌 테두리에 홈 무늬로 덜 미끄러워요.'],photos=[I+'d_sole.jpg',I+'d_front.jpg'])],
 logo_where='풋베드<br>EVERAU 로고',
 dark_h='겨울에 신는<br><em>양털</em> 슬라이드',dark_p=['겉은 <b>소가죽 스웨이드</b>, 안은 <b>양털</b>.','양말과 함께 신어도 예뻐요.'],
 points=[('버클 스트랩','발등에 맞게 조절.'),('양털 안감','포근한 착화감.'),('소가죽 스웨이드','부드러운 가죽.'),('3가지 컬러','체스트넛 · 초콜릿 · 샌드.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('샌드','SAND',I+'d_sand.jpg')],
 details=[[I+'d_top2.jpg'],[I+'d_front.jpg',I+'d_top3.jpg']],
 info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Rovelle (로벨)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드(스플릿)'),('안감','양털 (양모피 일체형)'),('풋베드','소가죽 스웨이드(스플릿)'),('밑창','EVA 발포 (밑창 높이 1cm)'),('색상','체스트넛 / 초콜릿 / 샌드'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','버클 스트랩으로 발등 높이를 맞출 수 있어요.','발볼이 넓다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','일부 사이즈는 재고에 따라 품절일 수 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'EVERAU® · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>EVERAU®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
