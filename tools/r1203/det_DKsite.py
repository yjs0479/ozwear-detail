# 12/03 DK 신발 상세 (DK248 · DK250) — 사진: DK 사이트 대표사진 1장(체스트넛). 소재는 사진으로 보이는 것만.
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
D='/home/claude/ozwear-detail/tools/detail_std'
def P_for(CODE):
    I=f'/home/claude/w{CODE}/img/'
    if CODE=='DK248':
        eu=list(range(35,41)); szs='EU 35 ~ 40'
        P=dict(code=CODE,en='FUR STRAP PLATFORM SLIPPER',title=['퍼 스트랩 플랫폼 슬리퍼','어그 플랫폼 털슬리퍼','키높이 털뮬'],
         mat=['스웨이드 갑피 · 보송한 퍼 칼라','도톰한 플랫폼 밑창'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · FUR STRAP · PLATFORM',tag_h=['발등까지 포근한','퍼 스트랩 플랫폼 슬리퍼'],
         tag_p=['스웨이드 갑피에 보송한 퍼 칼라와','발등을 감싸는 퍼 스트랩을 더했어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · FUR',h='보송한 퍼 칼라 · 퍼 스트랩',p=['발목 둘레와 발등 스트랩을','<b>보송한 퍼</b>가 감싸요.'],
            cards=[('퍼 칼라','발목까지<br>포근하게'),('퍼 스트랩','발등을<br>잡아 줘요'),('플랫폼','도톰한<br>키높이 밑창')],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 02 · SUEDE',h='부드러운 스웨이드 갑피',p=['겉은 결이 고운 <b>스웨이드</b>.','둥근 앞코로 발이 편안해요.'],photos=[I+'d_toe.jpg']),
          dict(pill='DETAIL 03 · PLATFORM',h='도톰한 플랫폼 밑창',p=['두툼한 <b>플랫폼 밑창</b>으로','키높이 효과가 있어요.'],photos=[I+'d_sole.jpg'])],
         logo_where='스트랩 위<br>레터링 로고',
         dark_h='겨울엔<br><em>퍼 스트랩</em> 슬리퍼',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','플랫폼 밑창으로 키도 살짝 올려 줘요.'],
         points=[('스웨이드','부드러운 갑피.'),('퍼 스트랩','발등까지 포근.'),('플랫폼','키높이 밑창.'),('체스트넛','기본 컬러.')],
         colors=[('체스트넛','CHESTNUT',I+'d_pair.jpg')],details=[[I+'d_fur.jpg',I+'d_toe.jpg']],
         info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Mary Jane Platform Slipper'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라 · 스트랩','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)],
         size=dict(opts=['x'],note=['x']))
    else:
        eu=list(range(35,42)); szs='EU 35 ~ 41'
        P=dict(code=CODE,en='DOUBLE BUCKLE MARY JANE',title=['더블 버클 털 메리제인','어그 메리제인 플랫','퍼 칼라 리본 플랫슈즈'],
         mat=['스웨이드 갑피 · 보송한 퍼 칼라','더블 버클 스트랩 · 리본'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · DOUBLE BUCKLE · MARY JANE',tag_h=['버클 두 줄로 완성한','포근한 겨울 메리제인'],
         tag_p=['스웨이드 갑피에 보송한 퍼 칼라,','아일렛 더블 버클 스트랩과 리본을 더했어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · BUCKLE',h='아일렛 더블 버클 스트랩',p=['발등을 가로지르는 <b>더블 버클 스트랩</b>.','버클로 발등 둘레를 맞춰요.'],
            cards=[('더블 버클','발등<br>조절'),('퍼 칼라','발목 둘레<br>포근하게'),('리본','앞코<br>리본 포인트')],photos=[I+'d_strap.jpg']),
          dict(pill='DETAIL 02 · FUR',h='보송한 퍼 칼라',p=['발목 둘레를 <b>보송한 퍼</b>가 감싸','찬바람을 막아 줘요.'],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 03 · RIBBON',h='앞코 리본 포인트',p=['둥근 앞코 위 <b>리본</b>이','사랑스러운 포인트예요.'],photos=[I+'d_toe.jpg'])],
         logo_where='앞코<br>엠보 로고',
         dark_h='겨울에도<br><em>메리제인</em>',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','바지·스커트 모두 잘 어울려요.'],
         points=[('스웨이드','부드러운 갑피.'),('더블 버클','발등 맞춤 조절.'),('퍼 칼라','발목까지 포근.'),('체스트넛','기본 컬러.')],
         colors=[('체스트넛','CHESTNUT',I+'d_pair.jpg')],details=[[I+'d_strap.jpg',I+'d_toe.jpg']],
         info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Reva Mary Jane Flat'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)],
         size=dict(opts=['x'],note=['x']))
    P['sz']=(eu,'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','털이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
        ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','색상은 체스트넛 한 가지예요. 굽 높이는 공급사 자료가 없어 표기하지 않았어요.'])
    return P
for CODE in sys.argv[1:]:
    W=f'/home/claude/w{CODE}'; G.OUT=W+'/out'; P=P_for(CODE)
    h=G.build(P)
    h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
    k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
    os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
    B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>스웨이드·퍼 특성상 제품마다 색감과 털 결에 약간의 차이가 있을 수 있어요.</li>')
    F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
    od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
    F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
    F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
    R='/home/claude/ozwear-detail/r1202ev/'+CODE; os.makedirs(R,exist_ok=True)
    print(CODE,len(G.split(F,R+'/cp')),len(G.split(F1,R+'/nd')),len(G.split(F2,R+'/hj')))
