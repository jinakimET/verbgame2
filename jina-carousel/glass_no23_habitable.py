# No.23 생명이 살 수 있는 행성 — 새 양식. 컬러칩 41 (#04183B #2C92E5 #ED1F9E)
from newfmt import *
th=Theme(base='#04183B',blobs=['#2C92E5','#ED1F9E','#02102A'],acc='#2C92E5',acc_txt='#04183B',soft='#D9E9F9',dim=0.5)
NO='No.23'
cover=[Card([Pill(f'{NO} · 과학·우주'),
  Gap(20),Head(['생명이 살 수 있는',[('행성',True),('의 조건은?',False)]],size=100),Gap(10),
  Text('지구 밖 생명을\n찾는 첫 질문',46,bold=True,lh=1.45),
  Gap(24),Stamp('2027 수능 41번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n거주 가능 영역 (habitable zone)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1993년 제임스 캐스팅 연구진은 《이카루스》에 별 주변의 ‘거주 가능 영역’을 계산한 논문을 실었다. 이들은 지구와 비슷한 행성을 가정하고, 거주 가능하려면 행성 표면에 액체 물이 있어야 한다고 보았다. 별에 너무 가까우면 물이 끓고, 너무 멀면 얼어붙는다.\n"
  "⟦거주 가능 영역은 표면에 액체 물이 머물 수 있는 궤도의 범위이다.⟧ 이 계산은 이후 연구에서 여러 번 고쳐졌다.\n"
  "그렇다면 그런 행성은 실제로 찾았을까?",
  "출처: Kasting, Whitmire & Reynolds, Icarus 101 (1993) · 이후 Kopparapu 외(2013)가 추정치를 고침"),
 ("1995년 10월 미셸 마요르와 디디에 켈로는 태양과 비슷한 별을 도는 첫 행성 51 페가시 b를 발표했다. 이 공로로 두 사람은 2019년 노벨 물리학상을 받았다. 그 뒤 케플러 우주망원경 같은 장비 덕에 외계 행성 후보는 8000개가 넘게 발견되었다.\n"
  "하지만 51 페가시 b는 별에 아주 가까이 4.2일 만에 한 바퀴를 도는 뜨거운 목성형 행성이었다. 행성을 찾는 것과 생명이 살 만한 행성을 찾는 것은 다른 문제이다.\n"
  "⟦행성을 많이 찾았다는 것과 생명이 살 수 있는 곳을 찾았다는 것은 다른 말이다.⟧ 그렇다면 우리는 어떤 전제를 두고 생명을 찾는 걸까?",
  "출처: Physics Today·ESO 보도 등 · 후보 8000개는 2016년 보도 기준(현재 수치는 NASA 외계행성 아카이브 참고)"),
 ("답은 우리가 아는 생명을 본보기로 삼는 것이다. 캐스팅의 모형도 지구와 비슷한 대기를 가진 행성을 전제로 했다. 지금의 탐색은 이 전제 위에서 출발한다.\n"
  "2027학년도 수능 41번의 주제는 ‘지구 밖 생명 탐색의 전제’이다. 이 배경을 알고 읽으면 liquid(액체), atmospheres(대기), orbits(궤도), stellar(별의), habitable(거주 가능한)이 한 문장 안에서 만난다.\n"
  "⟦지금의 탐색은 ‘우리가 아는 생명’을 본보기로 삼는다.⟧",
  "")]
wA=[Pill('기출 단어 · 2027 수능 41번'),Head([[('살 수 있는 ',False),('조건',True)]]),
  Word('liquid','액체','Liquid water is the first clue.'),
  Word('atmospheres','대기','Thick atmospheres trap heat.'),
  Word('orbits','궤도, 공전하다','The planet orbits a small star.'),
  Word('stellar','별의','Stellar heat decides the zone.'),
  Word('habitable','거주 가능한','Is this planet habitable?')]
wB=[Pill('기출 단어 · 2027 수능 41번'),Head([[('탐색의 ',False),('전제',True)]]),
  Word('fuels','연료가 되다','Sunlight fuels life on Earth.'),
  Word('contradicts','모순되다','New data contradicts the old idea.'),
  Word('typical','전형적인','Earth may not be typical.'),
  Word('microbial','미생물의','Microbial life could be common.'),
  Word('exceptions','예외','There may be exceptions.')]
make(th,NO,'생명이 살 수 있는 행성','output/no23_glass',cover,[wA,wB],PAGES,HL='#C6E0F7')
