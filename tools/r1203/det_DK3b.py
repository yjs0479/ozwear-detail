# 12/03 18시 DK 신발 상세 (DK092 Cora · DK108 Vana · DK104 Tracy) — 사진: DK 사이트 대표사진 1장(체스트넛). 소재는 사진으로 보이는 것만.
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
D='/home/claude/ozwear-detail/tools/detail_std'
INFO0=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)')]
def size_sxl():
    R=[('225 ~ 230','S (EU 35-36)','S 225-230mm(EU35-36)'),('235 ~ 240','M (EU 37-38)','M 235-240mm(EU37-38)'),('245 ~ 250','L (EU 39-40)','L 245-250mm(EU39-40)'),('255 ~ 265','XL (EU 41-42)','XL 255-265mm(EU41-42)')]
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td class="r">{c}</td></tr>' for a,b,c in R)
    chk=['평소 신는 사이즈(mm)에 맞는 S · M · L · XL을 골라 주세요.','털이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','사이 사이즈라면 발볼이 넓은 분은 <b>큰 쪽</b>을 추천드려요.']
    pin=['📌 제품 라벨에는 <b>S · M · L · XL</b>로 표기되어 있어요.','색상은 체스트넛 한 가지예요. 굽 높이는 공급사 자료가 없어 표기하지 않았어요.']
    return ('<div class="sec white"><div class="eb">SIZE GUIDE</div><h2>사이즈 안내</h2>'+''.join(f'<div class="chk"><i>✓</i><span>{c}</span></div>' for c in chk)+
      f'<h3 class="szh">여성 사이즈 가이드</h3><table class="vt"><tr><th>평소 사이즈(mm)</th><th>제품 라벨</th><th>옵션 선택</th></tr>{rows}</table><div class="pin">{"<br>".join(pin)}</div></div>')
def P_for(CODE):
    I=f'/home/claude/w{CODE}/img/'
    if CODE=='DK092':
        szs='S · M · L · XL'
        P=dict(code=CODE,en='SLINGBACK FUR SLIPPER',title=['슬링백 퍼 털슬리퍼','어그 털슬리퍼 뒤끈','스웨이드 키높이 털뮬'],
         mat=['스웨이드 갑피 · 보송한 퍼 칼라','로고 밴드 뒤끈 · 도톰한 밑창'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · FUR · SLINGBACK',tag_h=['뒤끈으로 단단히 잡아 주는','포근한 슬링백 털슬리퍼'],
         tag_p=['스웨이드 갑피에 보송한 퍼 칼라,','발뒤꿈치를 잡아 주는 로고 밴드 뒤끈을 더했어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · FUR',h='보송한 퍼 칼라',p=['발등과 발목 둘레를 <b>보송한 퍼</b>가','도톰하게 감싸요.'],
            cards=[('퍼 칼라','발등까지<br>포근하게'),('뒤끈','벗겨지지 않게<br>잡아 줘요'),('도톰 밑창','실내외<br>겸용')],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 02 · STRAP',h='로고 밴드 뒤끈',p=['발뒤꿈치를 감싸는 <b>로고 밴드 뒤끈</b>으로','걸을 때 슬리퍼가 덜 벗겨져요.'],photos=[I+'d_strap.jpg']),
          dict(pill='DETAIL 03 · SOLE',h='도톰한 밑창',p=['홈이 파인 <b>도톰한 밑창</b>으로','실내외 모두 신기 좋아요.'],photos=[I+'d_sole.jpg'])],
         logo_where='옆면<br>로고 · 뒤끈 레터링',
         dark_h='겨울엔<br><em>슬링백 털슬리퍼</em>',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','뒤끈 덕분에 걸어 다니기 편해요.'],
         points=[('스웨이드','부드러운 갑피.'),('퍼 칼라','발등까지 포근.'),('뒤끈','벗겨짐 방지.'),('체스트넛','기본 컬러.')],
         details=[[I+'d_fur.jpg',I+'d_strap.jpg']],
         info=INFO0+[('모델','Cora Slipper'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)])
    elif CODE=='DK108':
        szs='S · M · L · XL'
        P=dict(code=CODE,en='PLATFORM FUR SLIPPER',title=['플랫폼 퍼 털슬리퍼','어그 키높이 털슬리퍼','스웨이드 통굽 털뮬'],
         mat=['스웨이드 갑피 · 보송한 퍼 칼라','두툼한 플랫폼 밑창'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · FUR · PLATFORM',tag_h=['두툼한 플랫폼 위에','보송한 퍼를 두른 털슬리퍼'],
         tag_p=['스웨이드 갑피에 보송한 퍼 칼라를 두르고,','두툼한 플랫폼 밑창으로 키높이 효과를 더했어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · FUR',h='보송한 퍼 칼라',p=['발등과 발목 둘레를 <b>보송한 퍼</b>가','도톰하게 감싸요.'],
            cards=[('퍼 칼라','발등까지<br>포근하게'),('플랫폼','키높이<br>통굽'),('슬립온','쓱 신고<br>벗기 편해요')],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 02 · SUEDE',h='부드러운 스웨이드 갑피',p=['겉은 결이 고운 <b>스웨이드</b>.','옆면에 브랜드 로고를 새겼어요.'],photos=[I+'d_logo.jpg']),
          dict(pill='DETAIL 03 · PLATFORM',h='두툼한 플랫폼 밑창',p=['두툼한 <b>플랫폼 밑창</b>으로','키높이 효과가 있어요.'],photos=[I+'d_sole.jpg'])],
         logo_where='옆면<br>엠보 로고',
         dark_h='겨울엔<br><em>플랫폼 털슬리퍼</em>',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','플랫폼 밑창으로 키도 살짝 올려 줘요.'],
         points=[('스웨이드','부드러운 갑피.'),('퍼 칼라','발등까지 포근.'),('플랫폼','키높이 밑창.'),('체스트넛','기본 컬러.')],
         details=[[I+'d_fur.jpg',I+'d_logo.jpg']],
         info=INFO0+[('모델','Vana Slipper'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)])
    else:
        eu=list(range(35,42)); szs='EU 35 ~ 41'
        P=dict(code=CODE,en='PLATFORM FUR BOOTIE SLIPPER',title=['플랫폼 퍼 털단화','어그 키높이 털슬리퍼','스웨이드 통굽 털신'],
         mat=['스웨이드 갑피 · 보송한 퍼 칼라','두툼한 플랫폼 밑창'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · FUR · PLATFORM',tag_h=['뒤꿈치까지 감싸는','플랫폼 털단화'],
         tag_p=['스웨이드 갑피가 뒤꿈치까지 감싸고,','보송한 퍼 칼라와 두툼한 플랫폼 밑창을 더했어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · FUR',h='보송한 퍼 칼라',p=['발목 둘레를 <b>보송한 퍼</b>가','도톰하게 감싸요.'],
            cards=[('퍼 칼라','발목까지<br>포근하게'),('뒤꿈치 커버','벗겨지지<br>않아요'),('플랫폼','키높이<br>통굽')],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 02 · SUEDE',h='부드러운 스웨이드 갑피',p=['겉은 결이 고운 <b>스웨이드</b>.','옆면에 브랜드 로고를 새겼어요.'],photos=[I+'d_logo.jpg']),
          dict(pill='DETAIL 03 · PLATFORM',h='두툼한 플랫폼 밑창',p=['두툼한 <b>플랫폼 밑창</b>으로','키높이 효과가 있어요.'],photos=[I+'d_sole.jpg'])],
         logo_where='옆면<br>엠보 로고',
         dark_h='겨울엔<br><em>플랫폼 털단화</em>',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','뒤꿈치까지 감싸 실내외 모두 편해요.'],
         points=[('스웨이드','부드러운 갑피.'),('퍼 칼라','발목까지 포근.'),('플랫폼','키높이 밑창.'),('체스트넛','기본 컬러.')],
         details=[[I+'d_fur.jpg',I+'d_logo.jpg']],
         info=INFO0+[('모델','Tracy Platform Slipper'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)])
        P['sz']=(eu,'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','털이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
          ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','색상은 체스트넛 한 가지예요. 굽 높이는 공급사 자료가 없어 표기하지 않았어요.'])
    P['colors']=[('체스트넛','CHESTNUT',I+'d_pair.jpg')]; P['size']=dict(opts=['x'],note=['x'])
    return P
for CODE in sys.argv[1:]:
    W=f'/home/claude/w{CODE}'; G.OUT=W+'/out'; P=P_for(CODE)
    h=G.build(P)
    h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
    k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+(size_html(*P['sz']) if 'sz' in P else size_sxl())+'</body></html>'
    os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
    B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드·퍼 특성상 제품마다 색감과 털 결에 약간의 차이가 있을 수 있어요.</li>')
    F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
    od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
    F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
    F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
    R='/home/claude/ozwear-detail/r1202ev/'+CODE; os.makedirs(R,exist_ok=True)
    print(CODE,len(G.split(F,R+'/cp')),len(G.split(F1,R+'/nd')),len(G.split(F2,R+'/hj')))
