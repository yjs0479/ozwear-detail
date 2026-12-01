import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wASA058'; I=W+'/img/'; G.OUT=W+'/out'; CODE='ASA058'
P=dict(code=CODE,en='MUSI HAT',title=['스트라이프 니트 버킷햇','울 혼방 골지 벙거지','겨울 버킷햇'],
 mat=['울 혼방 골지 니트','스트라이프 배색'],chips=['S-M · L-XL','체스트넛'],
 tag_eb='STRIPE KNIT · BUCKET HAT',tag_h=['배색 스트라이프','니트 버킷햇'],
 tag_p=['크림·브라운 배색 스트라이프에','옆면 가죽 라벨이 포인트예요.'],
 hero=I+'d_front.jpg',
 materials=[dict(pill='MATERIAL 01 · KNIT',h='울 혼방 골지 니트',p=['<b>폴리에스터 61% · 아크릴 15% · 나일론 15%</b>','· 울 6% · 스판덱스 3%.'],
   cards=[('골지 니트','도톰한<br>립 짜임'),('스트라이프','크림·브라운<br>배색'),('가죽 라벨','옆면<br>UGG 라벨')],photos=[I+'d_brim.jpg',I+'d_top.jpg']),
  dict(pill='MATERIAL 02 · SHAPE',h='얼굴을 감싸는 버킷 핏',p=['넓게 퍼지는 <b>챙</b>이','얼굴을 작아 보이게 감싸요.'],photos=[I+'d_side.jpg',I+'d_tilt.jpg']),
  dict(pill='MATERIAL 03 · LABEL',h='옆면 가죽 라벨',p=['옆면에 작은 <b>UGG 가죽 라벨</b>.','과하지 않은 포인트예요.'],photos=[I+'d_label.jpg'])],
 logo_where='옆면<br>UGG 가죽 라벨',
 dark_h='겨울 코디의<br><em>스트라이프</em> 버킷햇',dark_p=['<b>울 혼방</b> 골지 니트에 <b>배색</b>.','코트·패딩 어디에나 잘 어울려요.'],
 points=[('울 혼방','따뜻한 골지 니트.'),('스트라이프','크림·브라운 배색.'),('2가지 사이즈','S-M · L-XL.'),('가죽 라벨','옆면 포인트.')],
 colors=[('체스트넛','CHESTNUT',I+'d_front.jpg')],
 details=[[I+'d_life1.jpg'],[I+'d_life3.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Musi Hat (무시 햇)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터 61% · 아크릴 15% · 나일론 15% · 울 6% · 스판덱스 3%'),('색상','체스트넛 (크림·브라운 스트라이프)'),('사이즈','S-M / L-XL')],
 size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
 +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['평소 쓰는 모자 사이즈 기준으로 골라 주세요.','머리둘레가 작거나 보통이면 <b>S-M</b>, 큰 편이면 <b>L-XL</b>.','니트라 살짝 늘어나요.'])
 +'<h3 class="szh">모자 사이즈</h3><table class="vt"><tr><th>옵션</th><th>추천</th></tr><tr><td>S-M</td><td class="r">작은~보통 머리둘레</td></tr><tr><td>L-XL</td><td class="r">큰 머리둘레 · 넉넉하게</td></tr></table>'
 +'<div class="pin">📌 공급사에서 cm 둘레 표기를 주지 않아 대략적인 추천이에요.<br>사이즈가 애매하면 <b>L-XL</b>을 추천드려요.</div></div>')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">세탁망 손세탁</div><div class="d">찬물·중성세제로<br>비틀지 말고 눌러 빨아요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>니트 특성상 마찰이 많으면 보풀이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
