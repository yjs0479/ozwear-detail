import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wASZ060'; I=W+'/img/'; G.OUT=W+'/out'; CODE='ASZ060'
P=dict(code=CODE,en='NOVI CHARM',title=['양털 키위새 키링','가방 참 · 백참','폭신한 쉽스킨'],
 mat=['쉽스킨(양털 일체) 몸통','부리·발 벨벳'],chips=['키링 1개','2가지 컬러'],
 tag_eb='SHEEPSKIN · BAG CHARM',tag_h=['가방에 달면','귀여운 키위새'],
 tag_p=['호주·뉴질랜드의 상징 키위새를','폭신한 양털로 만들었어요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='폭신한 양털 몸통',p=['몸통은 <b>쉽스킨(양털 일체)</b>,','부리와 발은 <b>벨벳 원단</b>이에요.'],
   cards=[('양털 몸통','폭신하고<br>보들보들'),('골드 링','가방·열쇠에<br>바로 연결'),('UGG 라벨','라벨 스트랩<br>포인트')],photos=[I+'d_beige.jpg',I+'d_chestnut.jpg']),
  dict(pill='MATERIAL 02 · RING',h='골드 링 · UGG 라벨',p=['<b>골드 링</b>으로 가방 손잡이·지퍼에','쉽게 걸 수 있어요.'],photos=[I+'d_tag.jpg',I+'d_hand.jpg']),
  dict(pill='MATERIAL 03 · SIDE',h='옆모습도 귀여운',p=['동글동글한 몸에 <b>긴 부리</b>.','어느 쪽에서 봐도 귀여워요.'],photos=[I+'d_side.jpg'])],
 logo_where='라벨 스트랩<br>UGG 로고',
 dark_h='가방에 다는<br><em>양털</em> 키위새',dark_p=['<b>폭신한 양털</b>에 <b>골드 링</b>.','선물용으로도 좋아요.'],
 points=[('양털','폭신하고 부드러워요.'),('골드 링','가방·열쇠에 연결.'),('키위새','호주·뉴질랜드 감성.'),('2가지 컬러','베이지 · 체스트넛.')],
 colors=[('베이지','BEIGE',I+'d_beige.jpg'),('체스트넛','CHESTNUT',I+'d_chestnut.jpg')],
 details=[[I+'d_side2.jpg'],[I+'d_hand2.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Novi Charm (노비 참)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','몸통: 쉽스킨(양털 일체) / 부리·발: 벨벳 원단'),('색상','베이지 / 체스트넛'),('구성','키링 1개')],
 size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>크기 안내</h2>'
 +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['손바닥에 쏙 들어오는 <b>미니 사이즈</b>예요.','<b>키링 1개</b> 구성이에요.','천연 양털이라 털 모양·색이 조금씩 달라요.'])
 +'<div class="pin">📌 공급사에서 cm 크기 표기를 주지 않아 손에 든 사진을 참고해 주세요.</div></div>')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">가볍게 빗질</div><div class="d">털이 눌리면<br>부드럽게 빗어 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
