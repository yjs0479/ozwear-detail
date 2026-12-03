# 12/03 DK 신발 상세 (DK401 · DK399 · DK168) — 사진: DK 사이트 대표사진 1장(체스트넛). 소재는 사진으로 보이는 것만.
import sys,os; sys.path.insert(0,'/home/claude/ozwear-detail/tools/detail_std')
from build import *
import build as B
import gen_ozw as G
D='/home/claude/ozwear-detail/tools/detail_std'
def P_for(CODE):
    I=f'/home/claude/w{CODE}/img/'
    if CODE=='DK401':
        eu=list(range(35,42)); szs='EU 35 ~ 41'; col=('체스트넛','CHESTNUT')
        P=dict(code=CODE,en='LACE-UP FUR CUFF MULE',title=['레이스업 퍼 커프 뮬','어그 털뮬 슬리퍼','스웨이드 키높이 털슬리퍼'],
         mat=['스웨이드 갑피 · 보송한 퍼 커프','레이스업 디테일 · 도톰한 밑창'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · FUR CUFF · LACE-UP',tag_h=['스니커즈처럼 끈을 묶은','포근한 퍼 커프 뮬'],
         tag_p=['스웨이드 갑피에 보송한 퍼 커프,','앞쪽엔 포인트 레이스업을 더했어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · FUR CUFF',h='보송한 퍼 커프',p=['발목 둘레를 <b>보송한 퍼</b>가','도톰하게 감싸요.'],
            cards=[('퍼 커프','발목 둘레<br>포근하게'),('레이스업','끈 포인트<br>디테일'),('뒤트임 뮬','쓱 신고<br>벗기 편해요')],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 02 · LACE-UP',h='레이스업 포인트',p=['발등 위 <b>레이스업 끈</b>이','스니커즈 같은 무드를 줘요.'],photos=[I+'d_lace.jpg']),
          dict(pill='DETAIL 03 · SOLE',h='도톰한 밑창',p=['홈이 파인 <b>도톰한 밑창</b>으로','실내외 모두 신기 좋아요.'],photos=[I+'d_sole.jpg'])],
         logo_where='옆면<br>엠보 로고',
         dark_h='겨울엔<br><em>퍼 커프 뮬</em>',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','뒤가 트인 뮬이라 신고 벗기 편해요.'],
         points=[('스웨이드','부드러운 갑피.'),('퍼 커프','발목까지 포근.'),('레이스업','끈 포인트.'),('체스트넛','기본 컬러.')],
         details=[[I+'d_fur.jpg',I+'d_lace.jpg']],
         info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Nicki Slipper'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('커프','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)])
    elif CODE=='DK399':
        eu=list(range(35,41)); szs='EU 35 ~ 40'; col=('체스트넛','CHESTNUT')
        P=dict(code=CODE,en='FUR COLLAR LOAFER',title=['퍼 칼라 털로퍼','어그 로퍼 털슬립온','스웨이드 키높이 털로퍼'],
         mat=['스웨이드 갑피 · 보송한 퍼 칼라','도톰한 밑창'],chips=['여성 '+szs,'체스트넛'],
         tag_eb='SUEDE · FUR COLLAR · LOAFER',tag_h=['발등까지 보송하게 감싼','포근한 털로퍼'],
         tag_p=['스웨이드 갑피에 접힌 듯한 퍼 칼라를','발등까지 둘렀어요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · FUR',h='보송한 퍼 칼라',p=['발등과 발목 둘레를 <b>보송한 퍼</b>가','도톰하게 감싸요.'],
            cards=[('퍼 칼라','발등까지<br>포근하게'),('슬립온','쓱 신는<br>로퍼'),('도톰 밑창','키높이<br>효과')],photos=[I+'d_fur.jpg']),
          dict(pill='DETAIL 02 · SUEDE',h='부드러운 스웨이드 갑피',p=['겉은 결이 고운 <b>스웨이드</b>.','옆면에 브랜드 로고를 새겼어요.'],photos=[I+'d_logo.jpg']),
          dict(pill='DETAIL 03 · SOLE',h='도톰한 밑창',p=['홈이 파인 <b>도톰한 밑창</b>으로','실내외 모두 신기 좋아요.'],photos=[I+'d_sole.jpg'])],
         logo_where='옆면<br>엠보 로고',
         dark_h='겨울엔<br><em>털로퍼</em>',dark_p=['겉은 <b>스웨이드</b>, 둘레는 <b>보송한 퍼</b>.','바지·스커트 모두 잘 어울려요.'],
         points=[('스웨이드','부드러운 갑피.'),('퍼 칼라','발등까지 포근.'),('슬립온','신고 벗기 편해요.'),('체스트넛','기본 컬러.')],
         details=[[I+'d_fur.jpg',I+'d_logo.jpg']],
         info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Sophie Loafer'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','스웨이드'),('칼라','퍼'),('색상','체스트넛'),('사이즈','여성 '+szs)])
    else:
        eu=list(range(36,42)); szs='EU 36 ~ 41'; col=('블랙','BLACK')
        P=dict(code=CODE,en='GLOSSY CHUNKY BOOT',title=['유광 청키 패딩부츠','어그 청키부츠 숏부츠','트랙 밑창 겨울부츠'],
         mat=['광택 나는 유광 갑피','두툼한 트랙 밑창'],chips=['여성 '+szs,'블랙'],
         tag_eb='GLOSSY · CHUNKY · TRACK SOLE',tag_h=['반짝이는 유광 갑피에','두툼한 트랙 밑창'],
         tag_p=['광택 나는 유광 갑피에 주름 디테일,','두툼한 트랙 밑창을 더한 숏부츠예요.'],
         hero=I+'d_pair.jpg',
         materials=[dict(pill='DETAIL 01 · GLOSSY',h='반짝이는 유광 갑피',p=['광택 나는 <b>유광 갑피</b>에','자연스러운 주름 디테일.'],
            cards=[('유광 갑피','반짝이는<br>포인트'),('트랙 밑창','두툼한<br>청키 솔'),('풀 탭','뒤쪽 고리로<br>신기 편하게')],photos=[I+'d_shaft.jpg']),
          dict(pill='DETAIL 02 · LOGO',h='세로 레터링 로고',p=['옆면에 <b>UGG D&amp;KSHEEPSKIN</b>','세로 레터링이 들어가요.'],photos=[I+'d_logo.jpg']),
          dict(pill='DETAIL 03 · SOLE',h='두툼한 트랙 밑창',p=['홈이 깊은 <b>트랙 밑창</b>으로','키높이 효과도 있어요.'],photos=[I+'d_sole.jpg'])],
         logo_where='옆면<br>세로 레터링',
         dark_h='겨울엔<br><em>유광 청키부츠</em>',dark_p=['반짝이는 <b>유광 갑피</b>, 두툼한 <b>트랙 밑창</b>.','블랙이라 어디에나 잘 어울려요.'],
         points=[('유광 갑피','반짝이는 포인트.'),('트랙 밑창','두툼한 청키 솔.'),('숏 기장','발목 위 기장.'),('블랙','기본 컬러.')],
         details=[[I+'d_shaft.jpg',I+'d_logo.jpg']],
         info=[('브랜드','UGG D&amp;KSHEEPSKIN®<br>(디케이 어그)'),('모델','Waterproof Chunky Boot'),('브랜드 · 디자인','호주'),('제조국','중국 (OEM 생산)'),('갑피','유광 갑피 (공급사 혼용률 표기 없음)'),('밑창','트랙 밑창'),('색상','블랙'),('사이즈','여성 '+szs)])
    P['colors']=[(col[0],col[1],I+'d_pair.jpg')]; P['size']=dict(opts=['x'],note=['x'])
    P['sz']=(eu,'여성 사이즈 가이드',['평소 신는 사이즈(mm) 그대로 골라 주세요.','털이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','발볼이 넓거나 발등이 높다면 <b>한 사이즈 업</b>을 추천드려요.'],
        ['📌 제품 라벨에는 <b>EU 사이즈</b>로 표기되어 있어요.','색상은 '+col[0]+' 한 가지예요. 굽 높이는 공급사 자료가 없어 표기하지 않았어요.'])
    if CODE=='DK168': P['sz']=(P['sz'][0],P['sz'][1],[x.replace('털이 도톰해서 처음엔 꼭 맞을 수 있어요. 신을수록 발에 맞게 편해져요.','두꺼운 양말을 신는다면 여유 있게 골라 주세요.') for x in P['sz'][2]],P['sz'][3])
    return P
for CODE in sys.argv[1:]:
    W=f'/home/claude/w{CODE}'; G.OUT=W+'/out'; P=P_for(CODE)
    h=G.build(P)
    h=h.replace('OZWEAR® UGG · '+CODE,'UGG D&amp;KSHEEPSKIN® · 디케이 어그').replace('호주 브랜드 <b>OZWEAR®</b>가','호주 브랜드 <b>D&amp;K SHEEPSKIN®</b>이')
    k='<div class="sec white"><div class="eb">SIZE GUIDE</div>'; i=h.index(k); h=h[:i]+size_html(*P['sz'])+'</body></html>'
    os.makedirs(G.OUT,exist_ok=True); open(G.OUT+'/full.html','w').write(h)
    B.BOT_HTML=B.BOT_HTML.replace('<li>천연 가죽 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>','<li>소재 특성상 제품마다 색감과 결에 약간의 차이가 있을 수 있어요.</li>')
    F=run_big(P,html_path=G.OUT+'/full.html'); print('CP',F.size)
    od=G.OUT+'/'+CODE; parts=G.render(h,860,od+'/ND')
    F1=G.assemble(parts,D+'/blocks/ND_top.png',D+'/blocks/ND_bot.png',860,od+'/ND_FULL.jpg',hero=P['hero'],box=(70,620,790,1155))
    F2=G.assemble(parts,D+'/blocks/HJ_top.png',D+'/blocks/HJ_bot.png',860,od+'/HJ_FULL.jpg',hero=P['hero'],box=(15,445,845,1053))
    R='/home/claude/ozwear-detail/r1202ev/'+CODE; os.makedirs(R,exist_ok=True)
    print(CODE,len(G.split(F,R+'/cp')),len(G.split(F1,R+'/nd')),len(G.split(F2,R+'/hj')))
