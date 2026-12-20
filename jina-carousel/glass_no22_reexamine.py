# No.22 믿음을 다시 따져 보는 사고 — 새 양식. 컬러칩 2 (#005C47 #E0F354 #FD550A)
from newfmt import *
th=Theme(base='#06382D',blobs=['#0A7A5E','#E0F354','#032A21'],acc='#E0F354',acc_txt='#06382D',soft='#E6F2C8',dim=0.5)
NO='No.22'
cover=[Card([Pill(f'{NO} · 철학·사고'),
  Gap(20),Head(['내가 믿는 것을',[('다시',True),(' 따져 본 적 있나?',False)]],size=96),Gap(10),
  Text('믿음을 검토하는 사고',46,bold=True,lh=1.45),
  Gap(24),Stamp('2027 수능 29번 연결',38),Gap(16),
  Text('오늘 읽을 인물\n데카르트와 듀이',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1641년 데카르트는 《제1철학에 관한 성찰》에서 확실하지 않은 믿음을 모두 내려놓는 데서 출발했다. 그는 믿음을 하나씩 의심하지 않았다. 믿음이 서 있는 토대와 기본 원리를 의심하면 그 위의 믿음도 한꺼번에 의심할 수 있기 때문이다. 첫 번째로 의심한 토대는 감각이었다.\n"
  "목표는 모든 믿음을 허물고 더 탄탄한 토대 위에 새로 세우는 것이었다.\n"
  "⟦믿음은 받아들이는 데서 끝나지 않고, 근거를 물어야 한다.⟧ 그렇다면 일상에서는 어떻게 믿음을 따져야 할까?",
  "출처: Descartes, Meditations on First Philosophy (1641) · 스탠퍼드 철학 백과 등 요약 기준(2차)"),
 ("1910년 존 듀이는 《우리는 어떻게 생각하는가》에서 그 답을 ‘성찰적 사고’라 불렀다. 믿음의 근거를 일부러 찾고, 그 근거가 믿음을 받칠 만한지 살피는 과정이다.\n"
  "이 사고는 늘 번거롭다. 떠오른 생각을 그대로 받아들이려는 관성을 이겨야 하기 때문이다. 해설서는 이를 더 알아볼 때까지 판단을 미루는 일이라고 요약한다.\n"
  "⟦성찰적 사고는 떠오른 믿음을 곧바로 믿지 않고, 근거를 찾을 때까지 판단을 미루는 일이다.⟧ 그렇다면 이 사고는 수능 지문에서 어떤 단어로 나타날까?",
  "출처: J. Dewey, How We Think (1910) · 정의의 표현은 해설서 요약 기준(2차)"),
 ("2027학년도 수능 29번 원문은 이렇게 시작한다. 사람은 객관적 증거가 거의 없어도 자기 믿음(beliefs)과 맞는 생각을 믿는 경향이 있다. 그래서 신중한 사람은 믿음을 지키기만 하지 않고 시험한다. 새 증거가 맞지 않으면 다른 관점에서 재검토한다(reexamine).\n"
  "성찰적으로(reflectively) 생각하면 증거(evidence)에 따라 믿음을 조정할 수 있다. 그러면 솔깃하다(tempting)거나 오래 믿어 온 것과 일치한다(consistent)는 이유만으로 새 생각을 받아들이지 않는다.\n"
  "⟦믿음을 다시 따져 보는 일은, 의심에서 시작해 근거에서 끝난다.⟧",
  "출처: 2027학년도 수능 29번 원문 대조")]
wA=[Pill('기출 단어 · 2027 수능 29번'),Head([[('믿음을 ',False),('따지다',True)]]),
  Word('reexamine','재검토하다','Reexamine your beliefs often.'),
  Word('reflectively','성찰적으로','Think reflectively before you decide.'),
  Word('critically','비판적으로','Read the claim critically.'),
  Word('evidence','증거','Good beliefs rest on evidence.'),
  Word('beliefs','믿음','Old beliefs can be wrong.')]
wB=[Pill('기출 단어 · 2027 수능 29번'),Head([[('생각의 ',False),('함정',True)]]),
  Word('tempting','솔깃한','It is tempting to agree quickly.'),
  Word('consistent','일치하는, 일관된','A consistent story is not always true.'),
  Word('entertained','품었다','She entertained a new idea.'),
  Word('objectify','객관화하다','Try to objectify your own view.'),
  Word('largely','대체로','Beliefs are largely habits.')]
make(th,NO,'믿음을 재검토하는 사고','output/no22_glass',cover,[wA,wB],PAGES,HL='#EAF58C')
