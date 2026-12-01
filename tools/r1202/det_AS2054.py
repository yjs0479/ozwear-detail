import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wAS2054'; I=W+'/img/'; G.OUT=W+'/out'; CODE='AS2054'
P=dict(code=CODE,en='REMI',title=['양털 스트랩 클로그','더블 퍼 밴드 뮬','실내외 겸용'],
 mat=['소가죽 스웨이드 갑피 · 울 안감','패브릭 인솔 · 고무 밑창'],chips=['여성 EU 35 – 36','블랙'],
 tag_eb='SUEDE · SHEARLING STRAP',tag_h=['폭신한 퍼 밴드','블랙 양털 클로그'],
 tag_p=['발등을 감싸는 두 줄 퍼 밴드가 포인트.','뒤가 트인 뮬이라 쏙 신고 벗어요.'],
 hero=I+'d_black.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','발등엔 <b>두 줄 퍼 밴드</b>가 있어요.'],
   cards=[('퍼 밴드','발등<br>두 줄'),('뒤트임 뮬','쏙 신고<br>벗어요'),('UGG 로고','안쪽<br>로고')],photos=[I+'d_side.jpg',I+'d_band.jpg']),
  dict(pill='MATERIAL 02 · WOOL',h='울 안감',p=['안쪽은 <b>울</b> 안감이라 포근해요.','인솔은 <b>패브릭</b>이에요.'],photos=[I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · RUBBER',h='튼튼한 고무 밑창',p=['바닥은 <b>고무</b> 밑창.','홈이 깊어 미끄럼을 줄여 줘요.'],photos=[I+'d_sole.jpg',I+'d_front.jpg'])],
 logo_where='안쪽<br>UGG 로고',
 dark_h='포근한<br><em>퍼 밴드</em> 클로그',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>울</b>.','집 안에서도, 집 앞에서도.'],
 points=[('퍼 밴드','발등 두 줄 포인트.'),('울 안감','포근한 착화감.'),('고무 밑창','튼튼하고 덜 미끄러워요.'),('실내외 겸용','쏙 신고 나가요.')],
 colors=[('블랙','BLACK',I+'d_black.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_life.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Remi (레미)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감','울'),('인솔','패브릭'),('밑창','고무'),('색상','블랙'),('사이즈','여성 EU 35 ~ 36')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,37)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 뮬이라 발 길이 기준으로 고르시면 돼요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','지금은 EU 35 ~ 36(225 ~ 230mm)만 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
