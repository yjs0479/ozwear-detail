import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wASA059'; I=W+'/img/'; G.OUT=W+'/out'; CODE='ASA059'
P=dict(code=CODE,en='GANIS BEANIE',title=['UGG 자수 로고 비니','울 혼방 골지 니트','겨울 털모자'],
 mat=['울 혼방 골지 니트','앞면 UGG 자수 로고'],chips=['FREE 사이즈','블랙'],
 tag_eb='LOGO KNIT · BEANIE',tag_h=['앞면 자수 로고','골지 니트 비니'],
 tag_p=['블랙 골지 니트에','브라운 UGG 자수 로고가 포인트예요.'],
 hero=I+'d_front.jpg',
 materials=[dict(pill='MATERIAL 01 · KNIT',h='울 혼방 골지 니트',p=['<b>폴리에스터 61% · 아크릴 15% · 나일론 15%</b>','· 울 6% · 스판덱스 3%.'],
   cards=[('골지 니트','도톰한<br>립 짜임'),('자수 로고','앞면<br>UGG 자수'),('폴드업 커프','접어서<br>두 겹으로')],photos=[I+'d_top.jpg',I+'d_black2.jpg']),
  dict(pill='MATERIAL 02 · LOGO',h='앞면 UGG 자수 로고',p=['커프 앞면에 <b>UGG AUSTRALIAN SHEPHERD</b>','자수 로고가 들어가요.'],photos=[I+'d_logo.jpg',I+'d_logo2.jpg']),
  dict(pill='MATERIAL 03 · FIT',h='커프 핏 · 슬라우치 핏',p=['커프를 접으면 <b>단정하게</b>,','펴서 쓰면 <b>루즈하게</b>.'],photos=[I+'d_slouch.jpg'])],
 logo_where='커프 앞면<br>UGG 자수',
 dark_h='겨울 매일 쓰는<br><em>로고</em> 니트 비니',dark_p=['<b>울 혼방</b> 골지 니트에 <b>자수 로고</b>.','어떤 아우터에도 잘 어울려요.'],
 points=[('울 혼방','따뜻한 골지 니트.'),('자수 로고','앞면 UGG 자수.'),('FREE 사이즈','신축성 니트.'),('블랙','데일리 컬러.')],
 colors=[('블랙','BLACK',I+'d_front.jpg')],
 details=[[I+'d_side.jpg'],[I+'d_box.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Ganis Beanie (가니스 비니)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터 61% · 아크릴 15% · 나일론 15% · 울 6% · 스판덱스 3%'),('색상','블랙'),('사이즈','FREE (성인)')],
 size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
 +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['<b>FREE 사이즈</b> 한 가지예요. 성인 기준이에요.','니트라 <b>신축성</b>이 있어 머리에 맞게 늘어나요.','커프를 접거나 펴서 <b>깊이</b>를 조절해요.'])
 +'<div class="pin">📌 공급사에서 cm 둘레 표기를 주지 않아 사진을 참고해 주세요.</div></div>')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">세탁망 손세탁</div><div class="d">찬물·중성세제로<br>비틀지 말고 눌러 빨아요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>니트 특성상 마찰이 많으면 보풀이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
