import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wASA048'; I=W+'/img/'; G.OUT=W+'/out'; CODE='ASA048'
P=dict(code=CODE,en='SLOUCH SOCKS',title=['니트 레그워머','루즈핏 슬라우치 삭스','겨울 어그 코디'],
 mat=['아크릴 · 나일론 · 폴리에스터 니트','골지 립 짜임'],chips=['FREE 사이즈','5가지 컬러'],
 tag_eb='KNIT · LEG WARMER',tag_h=['주름 잡아 신는','니트 레그워머'],
 tag_p=['부츠 위로 자연스럽게 주름을 잡아','다리를 따뜻하게 감싸 줘요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · KNIT',h='도톰한 골지 니트',p=['<b>아크릴 42% · 나일론 30% · 폴리에스터 28%</b>.','신축성이 좋아 흘러내림이 덜해요.'],
   cards=[('골지 니트','도톰한<br>립 짜임'),('루즈핏','주름 잡아<br>슬라우치'),('UGG 라벨','윗단<br>가죽 라벨')],photos=[I+'d_black.jpg',I+'d_roll.jpg']),
  dict(pill='MATERIAL 02 · STYLING',h='어그 부츠 위에 그대로',p=['미니 부츠·슬리퍼 위로 <b>쭉 올려 주름을 잡거나</b>','길게 펴서 니삭스처럼 신어요.'],photos=[I+'d_life1.jpg',I+'d_life3.jpg']),
  dict(pill='MATERIAL 03 · LABEL',h='윗단 가죽 라벨',p=['윗단에 작은 <b>UGG 라벨</b>.','과하지 않은 포인트예요.'],photos=[I+'d_flat.jpg'])],
 logo_where='윗단<br>UGG 라벨',
 dark_h='겨울 어그 코디의<br><em>레그워머</em>',dark_p=['부츠 위로 <b>주름 잡아</b> 신는 루즈핏.','어떤 어그 부츠에도 잘 어울려요.'],
 points=[('골지 니트','도톰하고 따뜻해요.'),('루즈핏','주름 잡아 슬라우치.'),('FREE 사이즈','한 사이즈로 넉넉하게.'),('5가지 컬러','블랙 · 초콜릿 · 그레이 · 로지핑크 · 화이트.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('그레이','GREY',I+'d_grey.jpg'),('로지핑크','ROSY DAWN',I+'d_rosy.jpg'),('화이트','WHITE',I+'d_white.jpg')],
 details=[[I+'d_side.jpg'],[I+'d_stack.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Slouch Socks (슬라우치 삭스)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','아크릴 42% · 나일론 30% · 폴리에스터 28%'),('색상','블랙 / 초콜릿 / 그레이 / 로지핑크 / 화이트'),('사이즈','FREE (발 없는 레그워머)')],
 size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
 +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['발 부분이 없는 <b>레그워머</b>예요. 양말·스타킹 위에 신어 주세요.','<b>FREE 사이즈</b> 한 가지예요. 니트라 신축성이 있어요.','길게 펴서 신거나, 부츠 위로 내려 <b>주름을 잡아</b> 신어요.'])
 +'<div class="pin">📌 1세트 = 2짝(양쪽)이에요.<br>공급사에서 cm 길이 표기를 주지 않아 길이는 사진을 참고해 주세요.</div></div>')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>니트 특성상 마찰이 많으면 보풀이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
