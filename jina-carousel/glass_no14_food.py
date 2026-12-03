# No.14 세계화와 먹거리 유통 — 새 양식. 컬러칩 26 (Emerald #0F5C45 · White · Tangerine #F28C28) 에메랄드·탠저린
from newfmt import *
th=Theme(base='#06261D',blobs=['#0F5C45','#F28C28','#0A3D2E'],acc='#F7B15C',acc_txt='#06261D',soft='#FDEBD2',dim=0.5)
NO='No.14'
cover=[Card([Pill(f'{NO} · 경제·사회'),
  Gap(20),Head(['지구 반대편 먹거리가',[('신선',True),('하게 오는 법',False)]],size=92),Gap(10),
  Text('냉동선에서\n바나나 품종까지',46,bold=True,lh=1.45),
  Gap(24),Stamp('2027 수능 24번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n먹거리의 세계화 (냉장 운송과 품종 단일화)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("먼 나라의 고기와 과일이 우리 식탁에 오르려면 가장 먼저 해결할 문제가 있다. 오는 동안 상하지 않아야 한다는 점이다.\n"
  "1882년 2월 15일 뉴질랜드 포트 챌머스 항구를 떠난 배 던이딘호는 얼린 고기를 싣고 영국으로 향했다. 이 배에는 냉동 기계가 새로 달렸고, 배는 약 석 달 뒤 5월에 런던에 닿았다. 이 항해는 뉴질랜드 최초의 성공적인 냉동육 수송으로 꼽힌다.\n"
  "⟦먼 곳의 먹거리가 상하지 않고 도착할 수 있게 되면서, 먹거리는 가까운 시장이 아니라 먼 나라의 시장을 향해 팔릴 수 있게 되었다.⟧\n"
  "그렇다면 이렇게 넓어진 시장은 무엇이 달라졌을까?",
  "출처: NZHistory, First shipment of frozen meat leaves NZ (nzhistory.govt.nz)"),
 ("시장이 넓어지면서 한 품종이 세계 시장을 채우는 일도 생겼다. 바나나가 그런 예로, 오랫동안 ‘그로 미셸’이라는 품종이 시장을 차지했다.\n"
  "그런데 1950년대에 파나마병이 중앙아메리카의 그로 미셸 농장을 휩쓸었다. 재배자들은 이 병에 견디는 ‘캐번디시’로 갈아탔고, 지금은 캐번디시가 세계에서 가장 많이 거래되는 바나나다.\n"
  "⟦그런데 2010년대 이후에는 새로 나타난 균주가 이번에는 캐번디시를 위협하고 있다.⟧\n"
  "하나의 품종에 기댄 세계 시장은 병 하나에도 흔들린다. 그렇다면 이 시장을 움직이는 사람들은 누구일까?",
  "출처: Britannica Gros Michel; Panama disease · Cavendish banana 요약 (이차 자료 기준)"),
 ("먼 곳의 농산물이 식탁에 오르려면 냉장 운송과 품종 선택, 그리고 이를 사고파는 유통업자와 수입 구조가 함께 움직여야 한다.\n"
  "2027학년도 수능 24번의 주제는 ‘신선 농산물 유통의 변화’이다. 이 배경을 알고 읽으면 globalization(세계화), distributors(유통업자), imports(수입), tropical(열대의) 같은 단어가 한 줄로 이어진다.\n"
  "⟦냉장 기술이 거리를 줄이고, 품종 단일화가 위험을 키웠다. 세계화된 먹거리는 이 두 힘 사이에서 움직인다.⟧",
  "")]
wA=[Pill('기출 단어 · 2027 수능 24번'),Head([[('먹거리의 ',False),('세계화',True)]]),
  Word('globalization','세계화','Globalization changed how food moves.'),
  Word('produce','농산물','Fresh produce travels by ship.'),
  Word('exotic','이국적인','Exotic fruit is sold in many shops.'),
  Word('imports','수입품','Imports of fruit have grown.'),
  Word('tropical','열대의','Tropical fruit comes from warm places.')]
wB=[Pill('기출 단어 · 2027 수능 24번'),Head([[('유통의 ',False),('변화',True)]]),
  Word('distributors','유통업자들','Distributors carry food to stores.'),
  Word('efficiently','효율적으로','Ships carry food efficiently.'),
  Word('advanced','발전된, 선진의','Advanced cooling keeps food fresh.'),
  Word('projections','예측','Projections show that trade will grow.'),
  Word('community','지역 사회','The community buys food from far away.')]
make(th,NO,'세계화와 먹거리 유통','output/no14_glass',cover,[wA,wB],PAGES,HL='#FBD9A6')
