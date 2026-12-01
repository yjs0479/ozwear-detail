import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wAS2084'; I=W+'/img/'; G.OUT=W+'/out'; CODE='AS2084'
P=dict(code=CODE,en='CALLA',title=['플랫폼 양털 슬리퍼','자수 밴드 포인트','실내외 겸용'],
 mat=['소가죽 스웨이드 갑피 · 천연 양털 안감','양털 인솔 · TPR+EVA 플랫폼 밑창'],chips=['여성 EU 35 – 37','체스트넛'],
 tag_eb='SHEEPSKIN · PLATFORM',tag_h=['쏙 신고 나가는','플랫폼 양털 슬리퍼'],
 tag_p=['발등의 자수 밴드가 포인트인 스웨이드 뮬.','안쪽은 천연 양털로 포근해요.'],
 hero=I+'d_chestnut.jpg',
 materials=[dict(pill='MATERIAL 01 · COW SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','발등엔 <b>자수 밴드</b>가 들어가 있어요.'],
   cards=[('자수 밴드','발등<br>포인트'),('뒤트임 뮬','쏙 신고<br>벗어요'),('UGG 로고','옆면<br>로고')],photos=[I+'d_side.jpg',I+'d_band.jpg']),
  dict(pill='MATERIAL 02 · SHEEPSKIN WOOL',h='천연 양털 안감 · 양털 인솔',p=['안쪽은 <b>천연 양털</b> 안감.','발바닥까지 <b>양털 인솔</b>이라 포근해요.'],photos=[I+'d_insole.jpg']),
  dict(pill='MATERIAL 03 · TPR + EVA',h='두툼한 플랫폼 밑창',p=['바닥은 <b>TPR+EVA</b> 플랫폼 밑창.','가볍고 미끄럼을 줄여 줘요.'],photos=[I+'d_sole.jpg',I+'d_front.jpg'])],
 logo_where='옆면<br>UGG 로고',
 dark_h='포근한<br><em>플랫폼</em> 양털 슬리퍼',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>천연 양털</b>.','집 안에서도, 집 앞에서도.'],
 points=[('플랫폼','두툼한 밑창.'),('천연 양털','안감·인솔 모두 양털.'),('자수 밴드','발등 포인트.'),('실내외 겸용','쏙 신고 나가요.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_top.jpg'],[I+'d_pair.jpg',I+'d_back.jpg'],[I+'d_life.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Calla (칼라)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드'),('안감 · 인솔','천연 양털'),('밑창','TPR · EVA 플랫폼'),('색상','체스트넛'),('사이즈','여성 EU 35 ~ 37')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,38)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','뒤가 트인 뮬이라 발 길이 기준으로 고르시면 돼요.','양털이 두툼해 처음엔 꼭 맞을 수 있어요 — 신을수록 양털이 눌려 편해져요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','지금은 EU 35 ~ 37(225 ~ 235mm)만 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
