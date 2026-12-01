import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wUR12611'; I=W+'/img/'; G.OUT=W+'/out'; CODE='UR12611'
P=dict(code=CODE,en='URBAN ULTRA MINI',title=['어반 울트라 미니','양털 어그부츠','남녀공용 숏부츠'],
 mat=['천연 양가죽 · 천연 양털 안감','EVA·고무 밑창'],chips=['남녀공용 EU 35 – 44','4가지 컬러'],
 tag_eb='SHEEPSKIN · ULTRA MINI',tag_h=['발목 아래로 짧게','가볍게 신는 울트라 미니'],
 tag_p=['겉은 천연 양가죽, 속은 천연 양털.','짧은 기장이라 어떤 옷에도 가볍게 어울려요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='천연 양가죽 · 양털 한 장',p=['겉은 <b>천연 양가죽</b>, 속은 <b>천연 양털</b>.','한 장으로 이어진 시어링이라 따뜻해요.'],
   cards=[('울트라 미니','발목 아래<br>짧은 기장'),('천연 양털','속까지<br>포근하게'),('UGG 라벨','뒤꿈치<br>로고 라벨')],photos=[I+'d_chestnut.jpg']),
  dict(pill='MATERIAL 02 · WOOL LINING',h='포근한 양털 안감',p=['발이 닿는 안쪽은 <b>천연 양털</b>.','맨발로 신어도 보송하고 따뜻해요.'],photos=[I+'d_grey.jpg']),
  dict(pill='MATERIAL 03 · EVA + RUBBER',h='가벼운 EVA·고무 밑창',p=['바닥은 <b>EVA·고무</b> 밑창이라','가볍고 미끄럼이 덜해요.'],photos=[I+'d_black.jpg'])],
 logo_where='뒤꿈치 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>양털</em>이 다릅니다',dark_p=['겉은 <b>천연 양가죽</b>, 속은 <b>천연 양털</b>.','발이 닿는 곳에 따뜻한 소재를 썼어요.'],
 points=[('울트라 미니','짧은 기장으로 가볍게.'),('천연 양털','속은 따뜻하고 포근하게.'),('남녀공용','EU 35 ~ 44.'),('4가지 컬러','체스트넛 · 블랙 · 그레이 · 초콜릿.')],
 colors=[('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('블랙','BLACK',I+'d_black.jpg'),('그레이','GREY',I+'d_grey.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg')],
 details=[[I+'d_all.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그) 어반 라인'),('모델','Urban Ultra Mini (어반 울트라 미니)'),('브랜드 · 디자인','호주'),('갑피','천연 양가죽'),('안감','천연 양털'),('밑창','EVA · 고무'),('색상','체스트넛 / 블랙 / 그레이 / 초콜릿'),('사이즈','남녀공용 EU 35 ~ 44')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,45)),'남녀공용 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','양털 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','색상마다 있는 사이즈가 달라요. 옵션에서 확인해 주세요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
