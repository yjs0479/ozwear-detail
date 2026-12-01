import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEAA021'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EAA021'
P=dict(code=CODE,en='MELLOO HAT',title=['골지 니트 비니','폴드업 커프 털모자','겨울 데일리 비니'],
 mat=['폴리에스터 골지 니트','접어 쓰는 커프'],chips=['FREE 사이즈','6가지 컬러'],
 tag_eb='RIB KNIT · BEANIE',tag_h=['푹 눌러쓰는','골지 니트 비니'],
 tag_p=['도톰한 골지 짜임에','접어 쓰는 커프로 따뜻해요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · RIB KNIT',h='도톰한 골지 니트',p=['<b>폴리에스터</b> 골지 니트.','신축성이 있어 머리에 편하게 맞아요.'],
   cards=[('골지 니트','도톰한<br>립 짜임'),('폴드업 커프','접어서<br>두 겹으로'),('2가지 핏','커프 핏<br>슬라우치 핏')],photos=[I+'d_rib.jpg',I+'d_cuff.jpg']),
  dict(pill='MATERIAL 02 · STYLING',h='커프 핏 · 슬라우치 핏',p=['커프를 접으면 <b>단정하게</b>,','펴서 쓰면 <b>루즈한 슬라우치</b>.'],photos=[I+'d_black.jpg',I+'d_slouch.jpg']),
  dict(pill='MATERIAL 03 · DAILY',h='어떤 아우터에도',p=['무지 디자인이라 <b>패딩·코트</b>','어디에나 잘 어울려요.'],photos=[I+'d_life1.jpg'])],
 logo_where='심플한<br>무지 니트',
 dark_h='겨울 매일 쓰는<br><em>골지</em> 니트 비니',dark_p=['<b>골지 니트</b>에 <b>폴드업 커프</b>.','6가지 컬러로 골라요.'],
 points=[('골지 니트','도톰하고 따뜻해요.'),('폴드업 커프','접어 쓰거나 펴서.'),('FREE 사이즈','신축성 니트.'),('6가지 컬러','블랙 · 체스트넛 · 그레이 · 핑크 · 레드 · 화이트.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg'),('그레이','GREY',I+'d_grey.jpg'),('핑크','PINK',I+'d_pink.jpg'),('레드','RED',I+'d_red.jpg'),('화이트','WHITE',I+'d_white.jpg')],
 details=[[I+'d_flat.jpg'],[I+'d_life2.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Melloo Hat (멜루 햇)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터'),('색상','블랙 / 체스트넛 / 그레이 / 핑크 / 레드 / 화이트'),('사이즈','FREE (성인)')],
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
