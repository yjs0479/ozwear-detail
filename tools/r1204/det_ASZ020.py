# 12/04 등록: ASZ020 Knish 양모 카시트 커버 상세 (det_common_acc 방식)
import sys
exec(open('/home/claude/ozwear-detail/tools/r1202/det_common_acc.py').read())
CODE = 'ASZ020'; I = '/home/claude/wASZ020/img/'
P = dict(code=CODE, en='WOOL CAR SEAT COVER', title=['양모 카시트 커버', '호주 울 100% 운전석 시트', '버클 고정식'],
 mat=['윗면 호주 울 100%', '충전재 스펀지 · 바닥 폴리에스터'], chips=['시트커버 1개', '아이보리'],
 tag_eb='100% AUSTRALIAN WOOL', tag_h=['겨울 차 시트 위에', '포근한 양모 커버'],
 tag_p=['등받이부터 방석까지 한 장으로 덮어요.', '버클 스트랩으로 시트에 고정해요.'],
 hero=I + 'd_side.jpg',
 materials=[dict(pill='MATERIAL 01 · WOOL', h='호주 울 100%', p=['윗면은 <b>호주 울 100%</b>,', '속은 <b>스펀지</b>라 폭신해요.'],
   cards=[('호주 울', '포근한<br>양모'), ('스펀지', '폭신한<br>쿠션감'), ('55 x 163cm', '등받이부터<br>방석까지')], photos=[I + 'd_pile.jpg', I + 'd_edge.jpg']),
  dict(pill='FIT · STRAPS', h='버클 스트랩 고정', p=['뒤쪽 <b>스트랩과 버클</b>로', '시트에 단단히 고정해요.'], photos=[I + 'd_backfull.jpg', I + 'd_strap.jpg']),
  dict(pill='DETAIL · HEADREST', h='헤드레스트까지', p=['윗부분은 <b>헤드레스트</b>에 씌우고', '<b>버클</b>로 잠가요.'], photos=[I + 'd_top.jpg', I + 'd_buckle.jpg'])],
 logo_where='바닥<br>UGG 브랜드 라벨',
 dark_h='차가운 겨울 시트에<br><em>양모</em> 한 장', dark_p=['<b>호주 울 100%</b> 시트 커버.', '출퇴근길이 따뜻해져요.'],
 points=[('호주 울 100%', '포근한 양모.'), ('스펀지 충전', '폭신한 쿠션감.'), ('버클 고정', '스트랩 4줄.'), ('55 x 163cm', '한 장으로 덮어요.')],
 colors=[('아이보리', 'IVORY', I + 'd_main.jpg')],
 details=[[I + 'd_flat.jpg', I + 'd_label.jpg']],
 info=[('브랜드', 'AUSTRALIAN SHEPHERD® UGG<br>(에버어그)'), ('모델', 'Knish Wool Car Seat Cover'), ('브랜드 · 디자인', '호주'), ('제조국', '중국 (OEM 생산)'), ('소재', '윗면 호주 울 100% / 충전재 스펀지 / 바닥 폴리에스터 / 스트랩 폴리프로필렌'), ('색상', '아이보리'), ('크기', '약 55 x 163cm (±4%) · 약 1kg'), ('구성', '시트커버 1개')],
 size=dict(opts=['x'], note=['x']), sz=None)
make(CODE, P, ['크기는 약 <b>55 x 163cm</b> (±4%)예요.', '무게는 약 <b>1kg</b>이에요.', '<b>차종별</b> 시트 모양에 따라 맞음새가 다를 수 있어요.'], '공급사 라벨 표기 크기예요. 구매 전 시트 크기를 한 번 재 보세요.',
     care='<div class="t">드라이클리닝 · 30℃ 이하</div><div class="d">표백·건조기는 피하고<br>그늘에서 말려 주세요.</div>')
