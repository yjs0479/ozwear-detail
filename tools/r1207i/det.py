import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
B.MM[45]='300~305'; B.OPT[45]='300-305mm(EU45)'
CODE=sys.argv[1]; W='/home/claude/w'+CODE; I=W+'/img/'; G.OUT=W+'/out'
SZTXT=[];SZPIN=''
if CODE=='EAA001':
  P=dict(code=CODE,en='SHEEPSKIN INSOLE',title=['천연 양털 깔창','신발 속을 양털로 포근하게','1켤레 · 선물 상자'],
   mat=['천연 양털(쉽스킨) 일체형','도톰한 양털 + 바닥 패턴면'],chips=['240 · 245 · 250-255mm','내추럴 · 1켤레'],
   tag_eb='100% SHEEPSKIN · INSOLE',tag_h=['차가운 신발 속을','양털로 따뜻하게'],
   tag_p=['도톰한 천연 양털을 한 장으로 만든','겨울 깔창이에요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='발에 닿는 천연 양털',p=['발바닥이 닿는 면이 <b>천연 양털</b>이라','신는 순간부터 포근해요.'],
     cards=[('천연 양털','발바닥을<br>포근하게'),('도톰한 털','쿠션감<br>더하기'),('1켤레','좌우<br>한 쌍')],photos=[I+'d_fur.jpg',I+'d_edge.jpg']),
    dict(pill='MATERIAL 02 · BACK SIDE',h='바닥은 패턴면',p=['신발에 닿는 바닥면은 <b>그레이 패턴면</b>이라','깔끔하게 자리 잡아요.'],photos=[I+'d_sole2.jpg']),
    dict(pill='MATERIAL 03 · SOFT',h='부드럽게 휘어지는 깔창',p=['얇고 부드럽게 휘어져','<b>부츠·운동화·로퍼</b>에 넣기 편해요.'],photos=[I+'d_roll.jpg',I+'d_sole.jpg'])],
   logo_where='내추럴<br>양털',
   dark_h='겨울 신발엔<br><em>양털</em> 깔창',dark_p=['<b>천연 양털</b> 한 장으로.','출퇴근·등산·캠핑에 발이 따뜻해요.'],
   points=[('천연 양털','포근한 발바닥.'),('도톰한 털','쿠션감 업.'),('부드러운 깔창','넣고 빼기 쉬워요.'),('선물 상자','선물하기 좋아요.')],
   colors=[('내추럴','NATURAL',I+'d_natural.jpg')],
   details=[[I+'d_box.jpg'],[I+'d_sole.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Sheepskin Insole'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','천연 양털(쉽스킨) 일체형'),('구성','깔창 1켤레(2개) · 상자 포장'),('색상','내추럴'),('사이즈','240mm(EU38) · 245mm(EU39) · 250-255mm(EU40)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>240mm(EU38) · 245mm(EU39) · 250-255mm(EU40)</b> 세 가지예요.','평소 신는 <b>신발 사이즈</b>로 골라 주세요.','<b>1켤레(2개)</b> 구성이에요.']
  SZPIN='📌 양털 두께만큼 신발이 조금 끼게 느껴질 수 있어요.'
if CODE=='EAA045':
  P=dict(code=CODE,en='WAIST WARMER PAD',title=['양털 허리 워머','허리에 양털 패드 · 탈착형','최대 허리둘레 약 100cm'],
   mat=['패드: 천연 양털(쉽스킨)','밴드: 블랙 · 벨크로 조절'],chips=['길이 110cm · 폭 18cm','블랙 · 선물 상자'],
   tag_eb='SHEEPSKIN · WAIST WARMER',tag_h=['시린 허리와 배를','양털로 포근하게'],
   tag_p=['밴드 안쪽에 도톰한 양털 패드를 붙인','허리 워머예요.'],
   hero=I+'d_all.jpg',
   materials=[dict(pill='MATERIAL 01 · SHEEPSKIN',h='허리에 닿는 양털 패드',p=['허리·배에 닿는 곳에 <b>천연 양털 패드</b>를 붙여','찬 바람을 막아 줘요.'],
     cards=[('양털 패드','31.5×17cm<br>넉넉하게'),('탈착형','패드를<br>떼었다 붙였다'),('벨크로','허리에 맞게<br>조절')],photos=[I+'d_fur.jpg',I+'d_edge.jpg']),
    dict(pill='MATERIAL 02 · REMOVABLE',h='떼었다 붙였다 패드',p=['양털 패드가 <b>벨크로로 붙어 있어</b>','떼어서 따로 관리할 수 있어요.'],photos=[I+'d_remove.jpg',I+'d_pad.jpg']),
    dict(pill='MATERIAL 03 · ADJUST',h='넉넉한 길이 110cm',p=['긴 벨크로 밴드라 <b>허리둘레 약 100cm</b>까지','맞춰 감을 수 있어요.'],photos=[I+'d_hand.jpg',I+'d_inner.jpg'])],
   logo_where='깔끔한<br>블랙',
   dark_h='겨울 외출엔<br><em>양털</em> 허리 워머',dark_p=['<b>허리엔 양털</b>, <b>밴드는 벨크로</b>.','출퇴근·등산·캠핑에 든든해요.'],
   points=[('양털 패드','허리를 포근하게.'),('탈착형','패드만 떼어 관리.'),('110cm 밴드','허리에 맞게 조절.'),('선물 상자','선물하기 좋아요.')],
   colors=[('블랙','BLACK',I+'d_black.jpg')],
   details=[[I+'x_life_black.jpg'],[I+'d_box.jpg']],
   info=[('브랜드','EVERAU® (에버어그 · 호주)'),('모델','Waist Warmer Pad'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('소재','패드 천연 양털(쉽스킨) · 블랙 밴드'),('구성','허리 워머 1개 · 선물 상자'),('색상','블랙'),('사이즈','FREE (길이 약 110cm · 폭 약 18cm · 패드 31.5×17cm)')],
   size=dict(opts=['x'],note=['x']), sz=None)
  SZTXT=['<b>FREE 사이즈</b> 한 가지예요. 길이 <b>약 110cm</b> · 폭 <b>약 18cm</b>.','벨크로로 조절해 <b>허리둘레 약 100cm</b>까지 맞출 수 있어요.','양털 패드는 <b>31.5×17cm</b>, 떼었다 붙였다 할 수 있어요.']
  SZPIN='📌 측정 방법에 따라 1~2cm 차이가 있을 수 있어요.'
h=G.build(P)
BR= ('EVERAU® · 에버어그','EVERAU®')
h=h.replace('OZWEAR® UGG · '+CODE,BR[0]).replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>'+BR[1]+'</b>가')
k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k)
if P['sz']: h=h[:i]+size_html(*P['sz'])+'</body></html>'
else:
  SZ=('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'
   +''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in SZTXT)
   +'<div class="pin">'+SZPIN+'</div></div>')
  h=h[:i]+SZ+'</body></html>'
os.makedirs(W,exist_ok=True); open(W+'/full.html','w').write(h)
if CODE in ('EAA001','EAA045'):
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">손세탁</div><div class="d">찬물·중성세제로<br>눌러 빨고 그늘 건조.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>',('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>' if True else '')).replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
elif False:
  B.BOT_HTML=B.BOT_HTML.replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>가죽 특성상 물에 젖으면 얼룩이 생길 수 있어요.</li>')
else:
  B.BOT_HTML=B.BOT_HTML.replace('<div class="t">결 따라 브러싱</div><div class="d">스웨이드 전용 브러시로<br>한 방향으로 쓸어요.</div>','<div class="t">뒤집어 세탁망</div><div class="d">찬물 세탁 · 건조기는<br>피해 주세요.</div>').replace('<li>천연 양털 특성상 초기에 털 빠짐이 있을 수 있어요.</li>','<li>실리콘 그립이 상하지 않게 고온 건조·다림질은 피해 주세요.</li>').replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>촬영 조명·모니터에 따라 실제 색감과 약간 차이가 있을 수 있어요.</li>')
F=run_big(P,html_path=W+'/full.html'); print('CP',F.size)
od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND'); D='/home/claude/ozwear-detail/tools/detail_std'
F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
print('ND',F1.size,'HJ',F2.size)
