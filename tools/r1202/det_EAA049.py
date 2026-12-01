import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
W='/home/claude/wEAA049'; I=W+'/img/'; G.OUT=W+'/out'; CODE='EAA049'
P=dict(code=CODE,en='MARNIE GLOVES',title=['울 혼방 니트 장갑','스마트폰 터치 장갑','겨울 데일리 장갑'],
 mat=['울 20% 혼방 니트','엄지·검지 터치 팁'],chips=['FREE 사이즈','6가지 컬러'],
 tag_eb='KNIT · TOUCH GLOVES',tag_h=['끼고 그대로 터치','니트 장갑'],
 tag_p=['엄지·검지 끝 터치 팁으로','장갑을 벗지 않고 폰을 써요.'],
 hero=I+'d_all.jpg',
 materials=[dict(pill='MATERIAL 01 · KNIT',h='부드러운 울 혼방 니트',p=['<b>울 20% · 레이온(비스코스) 50%</b>','· 기타 섬유 25% · 스판덱스 5%.'],
   cards=[('울 혼방','부드럽고<br>따뜻하게'),('터치 팁','엄지·검지<br>2손가락'),('신축성','손에<br>착 감기게')],photos=[I+'d_black.jpg',I+'d_stretch.jpg']),
  dict(pill='MATERIAL 02 · TOUCH',h='장갑 낀 채로 스마트폰',p=['엄지·검지 끝 <b>터치 팁</b>으로','장갑을 벗지 않고 화면을 눌러요.'],photos=[I+'d_touch.jpg',I+'d_touch2.jpg']),
  dict(pill='MATERIAL 03 · DAILY',h='매일 끼는 데일리 장갑',p=['얇고 가벼워 <b>코트 주머니</b>에 쏙.','출퇴근·산책에 좋아요.'],photos=[I+'d_life1.jpg'])],
 logo_where='심플한<br>무지 니트',
 dark_h='겨울 매일 끼는<br><em>터치</em> 니트 장갑',dark_p=['<b>울 혼방</b> 니트에 <b>터치 팁</b>.','6가지 컬러로 골라요.'],
 points=[('울 혼방','부드럽고 따뜻해요.'),('터치 팁','폰 사용 가능.'),('FREE 사이즈','신축성 니트.'),('6가지 컬러','블랙 · 초콜릿 · 다크그레이 · 네이비 · 누드베이지 · 핑크.')],
 colors=[('블랙','BLACK',I+'d_black.jpg'),('초콜릿','CHOCOLATE',I+'d_chocolate.jpg'),('다크그레이','DARK GREY',I+'d_grey.jpg'),('네이비','DARK BLUE',I+'d_navy.jpg'),('누드베이지','NUDE',I+'d_nude.jpg'),('핑크','PINK',I+'d_pink.jpg')],
 details=[[I+'d_hands.jpg'],[I+'d_life2.jpg']],
 info=[('브랜드','AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'),('모델','Marnie Gloves (마니 장갑)'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','울 20% · 레이온(비스코스) 50% · 기타 섬유 25% · 스판덱스 5%'),('색상','블랙 / 초콜릿 / 다크그레이 / 네이비 / 누드베이지 / 핑크'),('사이즈','FREE (여성 성인)')],
 size=dict(opts=['x'],note=['x']), sz=None)
h=G.build(P)
h=h.replace('OZWEAR® UGG · '+CODE,'AUSTRALIAN SHEPHERD® UGG · 에버어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>AUSTRALIAN SHEPHERD®</b>가')
SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
 +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in ['<b>FREE 사이즈</b> 한 가지예요. 여성 손 기준이에요.','니트라 <b>신축성</b>이 있어 손에 맞게 늘어나요.','터치 팁은 <b>엄지·검지</b> 두 손가락이에요.'])
 +'<div class="pin">📌 공급사에서 cm 표기를 주지 않아 길이는 사진을 참고해 주세요.<br>손이 큰 편이면 조금 꼭 맞을 수 있어요.</div></div>')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">세탁망 손세탁</div><div class="d">찬물·중성세제로<br>비틀지 말고 눌러 빨아요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>니트 특성상 마찰이 많으면 보풀이 생길 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
