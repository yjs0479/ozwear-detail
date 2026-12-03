# 12/04 등록: ASZ037 스퀘어·ASZ038 라운드 양털 방석 상세 (det_common_acc 방식). 사용: python3 det_CUSH.py CODE
import sys
exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE = sys.argv[1]; I = '/home/claude/w' + CODE + '/img/'
AS = ('브랜드', 'AUSTRALIAN SHEPHERD® UGG<br>(에버어그)')
CARE = '<div class="t">드라이클리닝 · 물세탁 X</div><div class="d">물세탁·건조기는 피하고<br>털은 살살 빗어 주세요.</div>'
if CODE == 'ASZ037':
    P = dict(code=CODE, en='SQUARE WOOL CUSHION', title=['양털 방석 40x40', '쉽스킨 사각 의자 방석', '호주 동물 디자인'],
     mat=['겉 쉽스킨(양모피)', '바닥 폴리에스터 퀼팅'], chips=['방석 1개', '4가지 디자인'],
     tag_eb='SHEEPSKIN · 40 x 40 cm', tag_h=['폭신한 양털로 만든', '사각 의자 방석'],
     tag_p=['코알라·캥거루·양 그림을 양털로 짜 맞췄어요.', '의자에 깔면 겨울에도 따뜻해요.'],
     hero=I + 'd_koala.jpg',
     materials=[dict(pill='MATERIAL 01 · SHEEPSKIN', h='진짜 양털 방석', p=['윗면은 <b>쉽스킨(양모피)</b>,', '촘촘하고 부드러운 털이에요.'],
       cards=[('쉽스킨', '포근한<br>양털'), ('40 x 40cm', '의자에<br>딱 맞게'), ('퀼팅 바닥', '깔끔한<br>마감')], photos=[I + 'd_koala_close.jpg', I + 'd_koala_angle.jpg']),
      dict(pill='DETAIL · BOTTOM', h='바닥은 퀼팅 원단', p=['바닥은 <b>폴리에스터 퀼팅</b>이라', '의자 위에서 깔끔해요.'], photos=[I + 'd_koala_back.jpg', I + 'd_koala_label.jpg']),
      dict(pill='DESIGN · 4 TYPES', h='4가지 호주 동물', p=['<b>코알라 · 캥거루</b>', '<b>화이트 양 · 그레이 양</b>'], photos=[I + 'd_kangaroo.jpg', I + 'd_whitesheep.jpg', I + 'd_greysheep.jpg'])],
     logo_where='바닥<br>UGG 브랜드 라벨',
     dark_h='차가운 의자 위에<br><em>양털</em> 한 장', dark_p=['<b>쉽스킨</b>으로 만든 방석.', '거실·서재·사무실 의자에 좋아요.'],
     points=[('쉽스킨', '부드러운 양털.'), ('40 x 40cm', '사각 방석.'), ('호주 동물', '4가지 디자인.'), ('선물용', '집들이 선물로.')],
     colors=[('코알라', 'KOALA', I + 'd_koala.jpg'), ('캥거루', 'KANGAROO', I + 'd_kangaroo.jpg'), ('화이트 양', 'WHITE SHEEP', I + 'd_whitesheep.jpg'), ('그레이 양', 'GREY SHEEP', I + 'd_greysheep.jpg')],
     details=[[I + 'd_all.jpg']],
     info=[AS, ('모델', 'Square Wool Cushion'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '윗면 쉽스킨(양모피) / 바닥 폴리에스터'), ('색상', '코알라 · 캥거루 · 화이트 양 · 그레이 양'), ('크기', '약 40 x 40cm'), ('구성', '방석 1개')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['크기는 약 <b>40 x 40cm</b>예요.', '수제품이라 <b>1~2cm</b> 차이가 있을 수 있어요.', '사진의 색은 조명에 따라 조금 다를 수 있어요.'], '공급사 표기 크기예요. 털 길이에 따라 조금 달라 보일 수 있어요.', care=CARE)
elif CODE == 'ASZ038':
    P = dict(code=CODE, en='ROUND WOOL CUSHION', title=['양털 원형 방석 40cm', '쉽스킨 동그란 의자 방석', '동물 디자인'],
     mat=['겉 쉽스킨(양모피)', '바닥 폴리에스터 퀼팅'], chips=['방석 1개', '4가지 디자인'],
     tag_eb='SHEEPSKIN · ROUND 40 cm', tag_h=['폭신한 양털로 만든', '동그란 의자 방석'],
     tag_p=['코알라·판다·북극곰·곰발바닥을 양털로 짜 맞췄어요.', '의자에 깔면 겨울에도 따뜻해요.'],
     hero=I + 'd_koala.jpg',
     materials=[dict(pill='MATERIAL 01 · SHEEPSKIN', h='진짜 양털 방석', p=['윗면은 <b>쉽스킨(양모피)</b>,', '촘촘하고 부드러운 털이에요.'],
       cards=[('쉽스킨', '포근한<br>양털'), ('지름 40cm', '의자에<br>딱 맞게'), ('퀼팅 바닥', '깔끔한<br>마감')], photos=[I + 'd_koala_close.jpg', I + 'd_koala_angle.jpg']),
      dict(pill='DETAIL · BOTTOM', h='바닥은 퀼팅 원단', p=['바닥은 <b>폴리에스터 퀼팅</b>이라', '의자 위에서 깔끔해요.'], photos=[I + 'd_koala_back.jpg', I + 'd_koala_label.jpg']),
      dict(pill='DESIGN · 4 TYPES', h='4가지 동물 디자인', p=['<b>코알라 · 판다</b>', '<b>북극곰 · 곰발바닥</b>'], photos=[I + 'd_panda.jpg', I + 'd_polarbear.jpg', I + 'd_bearpaw.jpg'])],
     logo_where='바닥<br>UGG 브랜드 라벨',
     dark_h='차가운 의자 위에<br><em>양털</em> 한 장', dark_p=['<b>쉽스킨</b>으로 만든 방석.', '거실·서재·아이 방 의자에 좋아요.'],
     points=[('쉽스킨', '부드러운 양털.'), ('지름 40cm', '동그란 방석.'), ('동물 디자인', '4가지 중 선택.'), ('선물용', '집들이 선물로.')],
     colors=[('코알라', 'KOALA', I + 'd_koala.jpg'), ('판다', 'PANDA', I + 'd_panda.jpg'), ('북극곰', 'POLAR BEAR', I + 'd_polarbear.jpg'), ('곰발바닥', 'BEAR PAW', I + 'd_bearpaw.jpg')],
     details=[[I + 'd_all.jpg']],
     info=[AS, ('모델', 'Round Wool Cushion'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '윗면 쉽스킨(양모피) / 바닥 폴리에스터'), ('색상', '코알라 · 판다 · 북극곰 · 곰발바닥'), ('크기', '약 40 x 40cm (원형 · 곰발바닥 모양)'), ('구성', '방석 1개')],
     size=dict(opts=['x'], note=['x']), sz=None)
    make(CODE, P, ['크기는 약 <b>40 x 40cm</b>예요.', '수제품이라 <b>1~2cm</b> 차이가 있을 수 있어요.', '<b>곰발바닥</b>은 발 모양이에요.'], '공급사 표기 크기예요. 털 길이에 따라 조금 달라 보일 수 있어요.', care=CARE)
