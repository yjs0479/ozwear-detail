import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
SZTXT=[];SZPIN=''
if CODE=='EAA044':
  P=dict(code=CODE,en='KNEE WARMER PAD',title=['양털 무릎 워머','무릎에 양털 패드 일체형','쫀쫀한 니트 밴드 · 1쌍'],
   mat=['무릎 패드: 천연 양털(쉽스킨 울)','밴드: 나일론 니트 · 신축성'],chips=['길이 49cm · 폭 18cm','블랙 · 1쌍'],
   tag_eb='SHEEPSKIN WOOL · KNEE WARMER',tag_h=['시린 무릎을','양털로 포근하게'],
   tag_p=['무릎 앞쪽에 도톰한 양털 패드를 붙인','니트 밴드형 무릎 워머예요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · SHEEPSKIN WOOL',h='무릎에 닿는 양털 패드',p=['무릎 앞쪽에 <b>천연 양털 패드</b>를 붙여','찬 바람이 닿는 곳을 따뜻하게 감싸요.'],
     cards=[('양털 패드','무릎을<br>포근하게'),('니트 밴드','쫀쫀하게<br>감싸게'),('긴 기장','허벅지~종아리<br>49cm')],photos=[I+'d_fur.jpg',I+'d_hand.jpg']),
    dict(pill='MATERIAL 02 · STRETCH KNIT',h='신축성 좋은 니트 밴드',p=['<b>나일론 니트</b> 밴드가 늘어나서','무릎에 맞게 착 붙고 잘 안 흘러내려요.'],photos=[I+'d_knit.jpg']),
    dict(pill='MATERIAL 03 · DAILY',h='바지 안에 쏙',p=['얇은 밴드라 <b>바지·스커트 안</b>에','입어도 부해 보이지 않아요.'],photos=[I+'d_worn.jpg',I+'d_side.jpg'])],
   logo_where='깔끔한<br>블랙',
   dark_h='겨울 외출엔<br><em>양털</em> 무릎 워머',dark_p=['<b>무릎엔 양털</b>, <b>밴드는 니트</b>.','출퇴근·등산·캠핑에 든든해요.'],
   points=[('양털 패드','무릎을 포근하게.'),('니트 밴드','쫀쫀하게 잡아줘요.'),('긴 기장','49cm로 넉넉하게.'),('선물 상자','선물하기 좋아요.')],
   colors=[('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'x_life_black.jpg'],[I+'d_box.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Knee Warmer Pad'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','무릎 패드 천연 양털(쉽스킨 울) · 밴드 나일론 니트'),('구성','무릎 워머 1쌍(2개) · 선물 상자'),('색상','블랙'),('사이즈','FREE (길이 약 49cm · 폭 약 18cm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 길이 <b>약 49cm</b> · 폭 <b>약 18cm</b>.','니트 밴드가 늘어나 남녀 모두 쓸 수 있어요.','<b>1쌍(2개)</b> 구성이고 선물 상자에 담겨 와요.']
  SZPIN='📌 측정 방법에 따라 1~2cm 차이가 있을 수 있어요.'
if CODE=='EAA008':
  P=dict(code=CODE,en='THICK LEG WARMER',title=['두꺼운 니트 레그워머','쭈글쭈글 루즈핏 발토시','58.5cm 롱 기장'],
   mat=['폴리에스터 골지 니트','도톰하고 신축성 좋게'],chips=['길이 58.5cm','베이지화이트 · 다크그레이'],
   tag_eb='CHUNKY KNIT · LEG WARMER',tag_h=['부츠 위에','루즈하게 쌓이는 핏'],
   tag_p=['도톰한 골지 니트를','쭈글쭈글하게 내려 신는 레그워머예요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · CHUNKY KNIT',h='도톰한 골지 니트',p=['굵은 <b>골지 니트</b>라 두툼하고','다리를 포근하게 감싸요.'],
     cards=[('골지 니트','도톰하고<br>포근하게'),('신축성','쭉 늘어나<br>편하게'),('롱 기장','58.5cm<br>쌓아 신기')],photos=[I+'d_knit.jpg',I+'d_knit2.jpg']),
    dict(pill='MATERIAL 02 · STRETCH',h='쭉 늘어나는 신축성',p=['잘 늘어나서 <b>신고 벗기 편하고</b>','종아리·허벅지 어디에 둬도 돼요.'],photos=[I+'d_stretch.jpg']),
    dict(pill='MATERIAL 03 · STYLING',h='루즈하게 쌓는 핏',p=['<b>58.5cm 롱 기장</b>을 아래로 내려','쭈글쭈글하게 연출해 보세요.'],photos=[I+'d_roll.jpg',I+'d_flat.jpg'])],
   logo_where='베이지화이트<br>· 다크그레이',
   dark_h='부츠 위에<br><em>니트</em> 레그워머',dark_p=['<b>도톰한 골지 니트</b>에 <b>롱 기장</b>.','스커트·숏팬츠·부츠에 잘 어울려요.'],
   points=[('골지 니트','도톰하고 포근하게.'),('신축성','편하게 신고 벗어요.'),('롱 기장','58.5cm 루즈핏.'),('2가지 색','베이지화이트 · 다크그레이.')],
   colors=[('베이지화이트','BEIGE WHITE',I+'d_beige.jpg'),('다크그레이','DARK GREY',I+'d_grey.jpg')],
   details=[[I+'x_life_beige.jpg'],[I+'x_life_grey.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Thick Leg Warmer'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터 니트'),('구성','레그워머 1쌍'),('색상','베이지화이트 · 다크그레이'),('사이즈','FREE (길이 약 58.5cm · 폭 약 10cm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 길이 <b>약 58.5cm</b> · 폭 <b>약 10cm</b>(펼친 상태).','니트가 잘 늘어나 대부분 다리에 맞아요.','<b>1쌍</b> 구성이에요. 색별로 골라 담아 주세요.']
  SZPIN='📌 측정 방법에 따라 1~2cm 차이가 있을 수 있어요.'
if CODE=='EAA007':
  P=dict(code=CODE,en='3 IN 1 BEAR PLUSH HAT',title=['곰돌이 뽀글이 후드 모자','모자·목도리·손 포켓 일체형','포근한 3in1 겨울 방한템'],
   mat=['폴리에스터 100% 뽀글이 플러시','곰돌이 귀 후드'],chips=['FREE (성인)','베이지브라운'],
   tag_eb='BEAR PLUSH · 3 IN 1',tag_h=['모자·목도리·손 포켓을','하나로 포근하게'],
   tag_p=['곰돌이 귀 후드에 긴 목도리,','양 끝에는 손을 넣는 포켓이 달려 있어요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='POINT 01 · 3 IN 1',h='모자 + 목도리 + 손 포켓',p=['후드를 쓰고 <b>목도리</b>를 두르고','양 끝 <b>포켓</b>에 손을 넣어요.'],
     cards=[('곰돌이 후드','머리와 귀를<br>따뜻하게'),('긴 목도리','목까지<br>포근하게'),('손 포켓','양 끝에<br>손 쏙')],photos=[I+'d_fleece.jpg',I+'d_side.jpg']),
    dict(pill='POINT 02 · PLUSH',h='뽀글뽀글 플러시',p=['<b>폴리에스터 100% 뽀글이</b> 원단이라','부드럽고 가벼워요.'],photos=[I+'d_hood.jpg']),
    dict(pill='POINT 03 · STYLING',h='자유롭게 두르는 목도리',p=['목도리를 <b>X자로 둘러</b> 쓰거나','길게 늘어뜨려 연출해 보세요.'],photos=[I+'d_open.jpg',I+'d_flat.jpg'])],
   logo_where='부드러운<br>베이지브라운',
   dark_h='추운 날엔<br><em>곰돌이</em> 3in1',dark_p=['<b>후드 · 목도리 · 손 포켓</b>을 하나로.','출퇴근·산책·캠핑에 든든해요.'],
   points=[('곰돌이 귀','귀여운 후드.'),('긴 목도리','목까지 포근하게.'),('손 포켓','장갑처럼 손 쏙.'),('뽀글이 원단','가볍고 부드럽게.')],
   colors=[('베이지브라운','BEIGE BROWN',I+'d_brown.jpg')],
   details=[[I+'d_side.jpg'],[I+'d_hood.jpg']],
   info=[('브랜드','UGG Australian Shepherd (에버어그 · 호주)'),('모델','3 in 1 Bear Plush Hat'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','폴리에스터 100% (플러시)'),('구성','후드 모자 · 목도리 · 손 포켓 일체형 1개'),('색상','베이지브라운'),('사이즈','FREE (성인)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 성인 기준이에요.','후드 · 목도리 · 손 포켓이 <b>한 몸</b>으로 이어져 있어요.','목도리 양 끝 포켓에 손을 넣어 장갑처럼 써요.']
  SZPIN='📌 성인 기준 FREE 사이즈라 아이에게는 클 수 있어요.'
h=G.build(P)
BR=('UGG AUSTRALIAN SHEPHERD · 에버어그','UGG Australian Shepherd') if CODE=='EAA007' else ('EVERAU® · 에버어그','EVERAU®')
h=h.replace('OZWEAR® UGG · '+CODE,BR[0]).replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>'+BR[1]+'</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k)
if P['sz']: h=h[:i]+size_html(*P['sz'])+'</body></html>'
else:
  SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
   +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in SZTXT)
   +'<div class="pin">'+SZPIN+'</div></div>')
  h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
if CODE in ('EAA044','EAA008','EAA007'):
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">손세탁</div><div class="d">찬물·중성세제로<br>눌러 빨고 그늘 건조.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>' if CODE=='EAA044' else '<li>플러시 원단 특성상 초기에 잔털이 빠질 수 있어요.</li>' if CODE=='EAA007' else '<li>니트 특성상 보풀이 생길 수 있어요.</li>')).replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
elif False:
  B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
else:
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">뒤집어 세탁망</div><div class="d">찬물 세탁 · 건조기는<br>피해 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>실리콘 그립이 상하지 않게 고온 건조·다림질은 피해 주세요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
