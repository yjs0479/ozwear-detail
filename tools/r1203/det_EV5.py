# 12/03 21:52 등록: 에버어그 소품 5개 상세 (det_common_acc 방식). 사용: python3 det_EV5.py CODE
import sys
exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE = sys.argv[1]; I = '/home/claude/w' + CODE + '/img/'
AS = ('브랜드', 'AUSTRALIAN SHEPHERD® UGG<br>(에버어그)')
if CODE == 'URA003':
    P = dict(code=CODE, en='REVERSIBLE BEANIE', title=['캐시미어 울 비니', '양면 리버시블 니트', '겨울 남녀 모자'],
     mat=['울 70%', '캐시미어 30%'], chips=['모자 1개', '양면 착용'],
     tag_eb='WOOL · CASHMERE · REVERSIBLE', tag_h=['뒤집어 쓰는', '양면 캐시미어 비니'],
     tag_p=['겉은 브라운, 뒤집으면 베이지.', '한 개로 두 가지 색을 써요.'],
     hero=I + 'd_brown.jpg',
     materials=[dict(pill='MATERIAL 01 · WOOL + CASHMERE', h='울 캐시미어 니트', p=['<b>울 70%</b>에', '<b>캐시미어 30%</b>를 섞었어요.'],
       cards=[('울', '포근하고<br>따뜻하게'), ('캐시미어', '부드러운<br>촉감'), ('골지 니트', '머리에<br>편하게')], photos=[I + 'd_knit.jpg']),
      dict(pill='REVERSIBLE · 2 COLORS', h='뒤집으면 베이지', p=['안쪽은 <b>베이지</b> 니트라', '뒤집어 쓰면 다른 색이 돼요.'], photos=[I + 'd_reverse.jpg', I + 'd_inside.jpg']),
      dict(pill='STYLE · CUFF · SLOUCH', h='접어서, 내려서', p=['밑단을 접으면 <b>베이지 포인트</b>,', '내려 쓰면 <b>슬라우치 핏</b>이에요.'], photos=[I + 'd_cuff.jpg', I + 'd_slouch.jpg'])],
     logo_where='옆면<br>UGG 가죽 패치',
     dark_h='겨울 머리 위에<br><em>캐시미어</em> 한 겹', dark_p=['<b>울</b>과 <b>캐시미어</b>.', '코트·패딩 어디에나 잘 어울려요.'],
     points=[('캐시미어 30%', '부드러운 촉감.'), ('양면 착용', '브라운 · 베이지.'), ('골지 니트', '편안한 착용감.'), ('선물 박스', '브랜드 박스 포장.')],
     colors=[('브라운/베이지', 'BROWN / BEIGE', I + 'd_brown.jpg')],
     details=[[I + 'd_side.jpg', I + 'd_box.jpg']],
     info=[('브랜드', 'AUSTRALIAN SHEPHERD® UGG<br>(에버어그) 어반 라인'), ('모델', 'Urban Reversible Beanie'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '울 70% · 캐시미어 30%'), ('색상', '브라운 / 베이지 (양면)'), ('사이즈', '머리둘레 56.5cm · 폭 25cm · 깊이 27cm (FREE)'), ('구성', '모자 1개')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['머리둘레 <b>56.5cm</b> · 폭 <b>25cm</b> · 깊이 <b>27cm</b>', '니트라 <b>신축성</b>이 있어요.', '사진의 색은 조명에 따라 조금 다를 수 있어요.'], '공급사 표기 치수예요. 재는 방법에 따라 1~2cm 차이가 있을 수 있어요.',
         care='<div class="t">손세탁 · 뉘어 말리기</div><div class="d">미지근한 물에 울 세제로<br>살살 눌러 빨아 주세요.</div>')
elif CODE == 'ASZ024':
    P = dict(code=CODE, en='BORIS KEYRING', title=['미니 어그부츠 키링', '쉽스킨 퍼 가방 참', '골드 링 키링'],
     mat=['쉽스킨(양가죽)', '골드톤 키링'], chips=['키링 1개', '체스트넛'],
     tag_eb='SHEEPSKIN · MINI BOOT', tag_h=['손바닥만 한', '미니 어그부츠 키링'],
     tag_p=['스웨이드 부츠에 하얀 퍼 커프.', '가방·열쇠에 달아 포인트를 줘요.'],
     hero=I + 'd_main.jpg',
     materials=[dict(pill='MATERIAL 01 · SHEEPSKIN', h='쉽스킨 미니 부츠', p=['겉은 <b>스웨이드</b>,', '커프는 하얀 <b>퍼</b>예요.'],
       cards=[('미니 부츠', '진짜 부츠<br>모양 그대로'), ('퍼 커프', '포근한<br>하얀 퍼'), ('골드 링', '가방에<br>쉽게 걸어요')], photos=[I + 'd_front.jpg', I + 'd_side.jpg']),
      dict(pill='DETAIL · SOLE', h='바닥에 UGG 로고', p=['밑창에 <b>UGG 로고</b>,', '가장자리는 <b>스티치</b> 마감이에요.'], photos=[I + 'd_sole.jpg', I + 'd_back.jpg']),
      dict(pill='DETAIL · RING', h='골드톤 링 + 클립', p=['<b>링</b>과 <b>클립 고리</b>가 있어', '가방 손잡이에 바로 걸어요.'], photos=[I + 'd_ring.jpg'])],
     logo_where='밑창<br>UGG 로고',
     dark_h='가방에 달아요<br><em>미니 어그</em> 한 켤레', dark_p=['손바닥만 한 <b>쉽스킨</b> 부츠.', '어그 좋아하는 분께 선물로 좋아요.'],
     points=[('쉽스킨', '스웨이드 미니 부츠.'), ('퍼 커프', '하얀 퍼 포인트.'), ('골드 링', '링 + 클립 고리.'), ('선물용', '작고 귀여운 선물.')],
     colors=[('체스트넛', 'CHESTNUT', I + 'd_main.jpg')],
     details=[[I + 'd_front.jpg', I + 'd_sole.jpg']],
     info=[AS, ('모델', 'Boris Keyring'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '쉽스킨(양가죽) · 금속 링'), ('색상', '체스트넛'), ('사이즈', 'FREE (공급사 cm 표기 없음)'), ('구성', '키링 1개')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['<b>미니 부츠 모양</b> 키링이에요.', '크기는 사진을 참고해 주세요.', '퍼는 손으로 가볍게 빗어 주세요.'], '공급사에서 cm 크기 표기를 주지 않아 사진을 참고해 주세요.',
         care='<div class="t">물기 · 열 피하기</div><div class="d">젖으면 그늘에서 말리고<br>퍼는 살살 빗어 주세요.</div>')
elif CODE == 'ASZ057':
    P = dict(code=CODE, en='PLUMA KEYRING', title=['오리너구리 퍼 키링', '양면 쉽스킨 인형', '가방 참 키링'],
     mat=['양면 쉽스킨(양가죽)', '충전재 폴리에스터'], chips=['키링 1개', '초콜릿'],
     tag_eb='DOUBLE-FACE SHEEPSKIN', tag_h=['호주에서 온', '오리너구리 키링'],
     tag_p=['보들보들한 쉽스킨 오리너구리.', '가방에 달면 귀여운 포인트가 돼요.'],
     hero=I + 'd_main.jpg',
     materials=[dict(pill='MATERIAL 01 · SHEEPSKIN', h='양면 쉽스킨', p=['겉은 <b>양면 쉽스킨</b>,', '속은 <b>폴리에스터 솜</b>이에요.'],
       cards=[('쉽스킨', '보들보들<br>부드러운 털'), ('오리너구리', '호주 대표<br>동물'), ('골드 링', '가방에<br>쉽게 걸어요')], photos=[I + 'd_side.jpg', I + 'd_face.jpg']),
      dict(pill='DETAIL · BELLY', h='배는 크림색', p=['뒤집으면 <b>크림색 배</b>와', '작은 발이 보여요.'], photos=[I + 'd_belly.jpg', I + 'd_back.jpg']),
      dict(pill='DETAIL · RING', h='UGG 로고 스트랩', p=['<b>UGG 로고 스트랩</b>과', '<b>골드톤 링</b>이 달려 있어요.'], photos=[I + 'd_ring2.jpg', I + 'd_hand.jpg'])],
     logo_where='스트랩<br>UGG 로고',
     dark_h='호주 감성 그대로<br><em>오리너구리</em> 키링', dark_p=['<b>양면 쉽스킨</b>으로 만든 인형.', '선물로 받으면 기분 좋은 키링이에요.'],
     points=[('양면 쉽스킨', '보들보들한 털.'), ('오리너구리', '호주 대표 동물.'), ('골드 링', 'UGG 로고 스트랩.'), ('선물용', '가방 참으로 딱.')],
     colors=[('초콜릿', 'CHOCOLATE', I + 'd_main.jpg')],
     details=[[I + 'd_tail.jpg', I + 'd_ring.jpg']],
     info=[AS, ('모델', 'Pluma Keyring'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '겉감 양면 쉽스킨(양가죽) / 충전재 폴리에스터'), ('색상', '초콜릿'), ('사이즈', 'FREE (공급사 cm 표기 없음)'), ('구성', '키링 1개')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['<b>손바닥 크기</b> 인형 키링이에요.', '크기는 손에 든 사진을 참고해 주세요.', '털은 손으로 가볍게 빗어 주세요.'], '공급사에서 cm 크기 표기를 주지 않아 사진을 참고해 주세요.',
         care='<div class="t">물기 · 열 피하기</div><div class="d">젖으면 그늘에서 말리고<br>털은 살살 빗어 주세요.</div>')
elif CODE == 'ASA078':
    P = dict(code=CODE, en='CLASSIC BALLCAP', title=['UGG 로고 볼캡', '코튼 100% 야구모자', '남녀공용 캡'],
     mat=['면 100%', '메탈 버클 조절'], chips=['모자 1개', '블랙'],
     tag_eb='100% COTTON · LOGO CAP', tag_h=['큼직한 UGG 로고', '코튼 볼캡'],
     tag_p=['앞면에 UGG 로고 자수.', '뒤 버클로 머리 둘레를 맞춰요.'],
     hero=I + 'd_main.jpg',
     materials=[dict(pill='MATERIAL 01 · COTTON', h='면 100%', p=['<b>코튼 100%</b> 원단이라', '가볍고 편하게 써요.'],
       cards=[('코튼', '가볍고<br>편하게'), ('로고 자수', '앞면<br>UGG 로고'), ('버클 조절', '둘레를<br>맞춰요')], photos=[I + 'd_front.jpg']),
      dict(pill='DETAIL · BACK', h='메탈 버클 스트랩', p=['뒤쪽 <b>메탈 버클 스트랩</b>으로', '머리 둘레를 조절해요.'], photos=[I + 'd_back.jpg', I + 'd_strap.jpg']),
      dict(pill='DETAIL · INSIDE', h='안쪽까지 깔끔하게', p=['안쪽 <b>밴드</b>와 <b>테이프 마감</b>.', '오래 써도 편해요.'], photos=[I + 'd_under.jpg', I + 'd_inner.jpg'])],
     logo_where='앞면<br>UGG 로고 자수',
     dark_h='어그 부츠에<br><em>로고 볼캡</em> 하나', dark_p=['<b>코튼 100%</b> 블랙 볼캡.', '데일리 코디에 잘 어울려요.'],
     points=[('코튼 100%', '가벼운 착용감.'), ('UGG 로고', '앞면 자수.'), ('버클 조절', '둘레 조절 가능.'), ('남녀공용', '누구나 편하게.')],
     colors=[('블랙', 'BLACK', I + 'd_main.jpg')],
     details=[[I + 'd_logo.jpg', I + 'd_buckle.jpg']],
     info=[AS, ('모델', 'Classic Ballcap'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '면 100%'), ('색상', '블랙'), ('사이즈', 'FREE (버클로 둘레 조절)'), ('구성', '모자 1개')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['<b>원사이즈(FREE)</b> 볼캡이에요.', '뒤 <b>버클 스트랩</b>으로 둘레를 맞춰요.', '공급사 cm 표기는 없어요.'], '공급사에서 cm 둘레 표기를 주지 않아 사진을 참고해 주세요.',
         care='<div class="t">부분 세탁</div><div class="d">오염된 곳만 중성세제로<br>살살 닦아 주세요.</div>')
elif CODE == 'URA004':
    P = dict(code=CODE, en='FOTINI SOCKS', title=['카멜헤어 니트 양말', '도톰한 골지 크루삭스', '겨울 여성 양말'],
     mat=['카멜헤어 7.2% · 스판덱스 55.8%', '폴리에스터 37%'], chips=['양말 1켤레', '2가지 색'],
     tag_eb='CAMEL HAIR · RIB KNIT', tag_h=['카멜헤어를 섞은', '도톰한 골지 양말'],
     tag_p=['카멜헤어가 들어간 니트 양말.', '어그 부츠 안에 신기 좋아요.'],
     hero=I + 'd_caramel.jpg',
     materials=[dict(pill='MATERIAL 01 · CAMEL HAIR', h='카멜헤어 니트', p=['<b>카멜헤어 7.2%</b>에', '<b>스판덱스</b>가 많아 잘 늘어나요.'],
       cards=[('카멜헤어', '포근한<br>보온감'), ('스판덱스', '쭉 늘어나는<br>신축성'), ('골지', '도톰한<br>니트 결')], photos=[I + 'd_rib_c.jpg', I + 'd_heel_c.jpg']),
      dict(pill='STRETCH', h='쭉 늘어나는 신축성', p=['손으로 당기면 <b>쭉 늘어나서</b>', '신고 벗기 편해요.'], photos=[I + 'd_stretch_c.jpg', I + 'd_stretch_g.jpg']),
      dict(pill='COLOR · DARK GREY', h='다크그레이', p=['차분한 <b>다크그레이</b>도', '함께 있어요.'], photos=[I + 'd_heel_g.jpg', I + 'd_rib_g.jpg'])],
     logo_where='포장<br>UGG 브랜드 카드',
     dark_h='어그 부츠 안에<br><em>카멜헤어</em> 양말', dark_p=['<b>카멜헤어</b>를 섞은 니트.', '도톰해서 겨울에 따뜻해요.'],
     points=[('카멜헤어', '포근한 니트.'), ('신축성', '잘 늘어나요.'), ('골지 니트', '도톰한 결.'), ('2가지 색', '카라멜 · 다크그레이.')],
     colors=[('카라멜', 'CARAMEL', I + 'd_caramel.jpg'), ('다크그레이', 'DARK GREY', I + 'd_darkgrey.jpg')],
     details=[[I + 'd_pack.jpg']],
     info=[AS, ('모델', 'Fotini Socks'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '카멜헤어 7.2% · 스판덱스 55.8% · 폴리에스터 37%'), ('색상', '카라멜 · 다크그레이'), ('사이즈', '225~245mm (EU 35~39)'), ('구성', '양말 1켤레')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['<b>225~245mm (EU 35~39)</b> 발에 맞아요.', '니트라 <b>신축성</b>이 좋아요.', '사진의 색은 조명에 따라 조금 다를 수 있어요.'], '250mm 이상(EU 40~44) 사이즈는 이번에 재고가 없어 올리지 않았어요.',
         care='<div class="t">손세탁 · 뉘어 말리기</div><div class="d">미지근한 물에 울 세제로<br>살살 빨아 주세요.</div>')
