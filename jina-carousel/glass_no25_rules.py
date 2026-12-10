# No.25 규칙이 행동을 만든다 — 새 양식. 컬러칩 9 (#B6DFED #002941 #FD6E6E)
from newfmt import *
th=Theme(base='#002941',blobs=['#B6DFED','#FD6E6E','#001B2C'],acc='#FD6E6E',acc_txt='#002941',soft='#DDF0F7',dim=0.5)
NO='No.25'
cover=[Card([Pill(f'{NO} · 철학·언어'),
  Gap(20),Head(['규칙이 없으면',[('체스',True),('도 없을까?',False)]],size=100),Gap(10),
  Text('규칙이 행동을\n만들어 내는 방식',46,bold=True,lh=1.45),
  Gap(24),Stamp('2025 수능 34번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n구성 규칙 (constitutive rules)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1969년 철학자 존 설은 《언어 행위》에서 규칙을 두 종류로 나누었다. 규제 규칙은 이미 있던 행동을 다듬는 규칙이다. 구성 규칙은 새로운 행동의 형식을 만들어 내거나 정의하는 규칙이다. 후대의 해설은 식사 예절을 규제 규칙의, 체스 규칙을 구성 규칙의 예로 든다.\n"
  "체스의 규칙 없이는 체스를 둔다는 행동 자체가 성립하지 않는다.\n"
  "⟦규칙에는 행동을 다듬는 규칙과, 행동을 만들어 내는 규칙이 있다.⟧ 그렇다면 체스 말고 규칙이 만든 행동에는 또 무엇이 있을까?",
  "출처: J. Searle, Speech Acts (1969), 33쪽 부근 · 예절 예시와 ‘구성 규칙은 규제 규칙의 특수한 경우’라는 비판은 해설 논문 기준(2차)"),
 ("설이 든 또 하나의 예는 축구이다. 공을 골문에 넣는다는 행동은 누구나 할 수 있지만, ‘골을 넣었다’는 사건은 축구의 규칙 안에서만 성립한다.\n"
  "말하기도 마찬가지이다. 설은 《언어 행위》에서 ‘약속하기’ 같은 말의 행위를 규칙으로 분석했다. 약속은 그 말을 약속으로 인정하는 규칙이 있어야 성립한다. 같은 이유로 계약도, 법인이 계약을 맺는 일도 규칙이 있어야 가능한 행동이다.\n"
  "⟦규칙은 이미 있던 행동을 다듬을 뿐 아니라, 새로운 행동이 존재하게 한다.⟧ 그렇다면 이 생각은 수능 지문에서 어떤 말로 나올까?",
  "출처: Searle, Speech Acts (1969) · 계약과 법인에 대한 적용은 이 편의 예시임"),
 ("2025학년도 수능 34번의 주제는 ‘규칙이 행동과 활동을 만든다’이다. 이 배경을 알고 읽으면 regulate(규제하다)와 constitutes(구성하다)가 어떻게 다른지, constrain(제약하다)과 opportunity(기회)가 왜 한 쌍으로 나오는지 보인다.\n"
  "contracting(계약하는), corporations(기업), trustees(수탁자), guardians(보호자)처럼 규칙이 있어야 생기는 역할도 같은 맥락에 놓인다.\n"
  "⟦규칙은 행동을 제약하기도 하지만, 그 행동을 가능하게도 한다.⟧",
  "")]
wA=[Pill('기출 단어 · 2025 수능 34번'),Head([[('규칙의 ',False),('두 얼굴',True)]]),
  Word('regulate','규제하다','Rules regulate our behavior.'),
  Word('constitutes','구성하다','This rule constitutes the game.'),
  Word('negotiable','협상 가능한','The terms are negotiable.'),
  Word('instruments','수단, 도구','Rules are instruments of cooperation.'),
  Word('constrain','제약하다','Rules constrain what we can do.')]
wB=[Pill('기출 단어 · 2025 수능 34번'),Head([[('규칙이 만든 ',False),('역할',True)]]),
  Word('corporations','기업, 법인','Corporations exist by law.'),
  Word('contracting','계약하는','Two contracting parties sign.'),
  Word('trustees','수탁자','Trustees manage the fund.'),
  Word('guardians','보호자, 후견인','Guardians care for the child.'),
  Word('opportunity','기회','Rules also create opportunity.')]
make(th,NO,'규칙이 행동을 만든다','output/no25_glass',cover,[wA,wB],PAGES,HL='#FFD0D0')
