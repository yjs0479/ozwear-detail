import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
I='/home/claude/w3193/img/'; G.OUT='/home/claude/w3193/out'; CODE='AS3193'
P=dict(code=CODE,en='ROCCO',title=['레오파드 울트라 미니','호피 카라 어그부츠','양털 숏부츠'],
 mat=['호피 패턴 소가죽(헤어온) 카라 · 소가죽 스웨이드','울 안감 · 가벼운 EVA 밑창'],chips=['여성 EU 35 – 41','체스트넛'],
 tag_eb='LEOPARD · ULTRA MINI',tag_h=['클래식 울트라 미니에','호피 포인트 한 줄'],
 tag_p=['발목 카라에 털결이 살아 있는 레오파드 패턴 소가죽.','심플한 체스트넛 스웨이드에 포인트를 더했어요.'],
 hero=I+'d_pair.jpg',
 materials=[dict(pill='MATERIAL 01 · LEOPARD COLLAR',h='호피 패턴 헤어온 카라',p=['카라는 털결이 살아 있는 <b>헤어온 소가죽</b>에','레오파드 패턴을 입혔어요.'],
   cards=[('호피 카라','털결이 살아 있는<br>레오파드 포인트'),('울트라 미니','발목 아래<br>짧은 기장'),('UGG 라벨','뒤꿈치<br>로고 라벨')],photos=[I+'d_side.jpg']),
  dict(pill='MATERIAL 02 · SUEDE',h='부드러운 소가죽 스웨이드',p=['겉은 <b>소가죽 스웨이드</b>.','체스트넛 컬러라 어떤 옷에도 잘 어울려요.'],photos=[I+'d_front.jpg']),
  dict(pill='MATERIAL 03 · WOOL LINING',h='포근한 울 안감',p=['안쪽은 <b>울(양털) 안감</b>.','맨발로 신어도 따뜻하고 포근해요.'],photos=[I+'d_lining.jpg'])],
 logo_where='뒤꿈치 UGG<br>로고 라벨',
 dark_h='좋은 어그는<br><em>소재</em>가 다릅니다',dark_p=['겉은 <b>소가죽 스웨이드</b>, 속은 <b>울 안감</b>.','발이 닿는 곳에 따뜻한 소재를 썼어요.'],
 points=[('호피 카라','털결 살아 있는 레오파드.'),('울트라 미니','짧은 기장으로 가볍게.'),('울 안감','속은 따뜻하고 포근하게.'),('체스트넛','어디에나 어울리는 컬러.')],
 colors=[('체스트넛','CHESTNUT',I+'d_c2.jpg')],
 details=[[I+'d_pair3.jpg'],[I+'d_back.jpg',I+'d_top.jpg'],[I+'d_heel.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Rocco (로코)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','소가죽 스웨이드<br>카라: 헤어온 소가죽(호피 패턴)'),('안감','울'),('밑창','EVA'),('색상','체스트넛'),('사이즈','여성 EU 35 ~ 41')],
 size=dict(opts=['x'],note=['x']),
 sz=(list(range(35,42)),'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','울 안감이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
     ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','체스트넛 EU 35 ~ 41까지 있어요.']))
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
os.makedirs('/home/claude/w3193',exist_ok=True); open('/home/claude/w3193/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>울 안감 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path='/home/claude/w3193/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
