# No.15 비판적 사고와 휴리스틱 — 새 양식. 컬러칩 35 (#A1BDD6 #EFBDC8 #172645) 네이비·파스텔
from newfmt import *
th=Theme(base='#0E1830',blobs=['#A1BDD6','#EFBDC8','#172645'],acc='#EFBDC8',acc_txt='#0E1830',soft='#E4ECF4',dim=0.5)
NO='No.15'
cover=[Card([Pill(f'{NO} · 철학·사고'),
  Gap(20),Head(['빠른 판단은',[('편리',True),('한 만큼 틀릴까?',False)]],size=100),Gap(10),
  Text('우리가 어림짐작에\n기대는 이유',46,bold=True,lh=1.45),
  Gap(24),Stamp('2025 수능 32번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n휴리스틱 (heuristic)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("우리는 매일 많은 판단을 내리지만 모든 정보를 하나하나 따져 보지는 않는다. 시간도 힘도 모자라기 때문이다. 그래서 사람들은 빠르게 답을 찾는 요령에 기댄다.\n"
  "⟦이처럼 복잡한 판단을 단순한 규칙으로 줄여 빠르게 답을 내는 방법을 휴리스틱(heuristic)이라고 한다.⟧ 어림짐작이라고 옮기기도 한다.\n"
  "휴리스틱은 대체로 잘 맞는다. 그렇다면 언제, 어떻게 틀릴까?",
  ""),
 ("1974년 아모스 트버스키와 대니얼 카너먼은 《사이언스》에 논문을 실어, 불확실한 상황에서 사람들이 쓰는 세 가지 휴리스틱을 소개했다. 대표성, 가용성, 닻 내림이다.\n"
  "가용성은 어떤 일이 얼마나 자주 일어나는지를 그 예가 머릿속에 얼마나 쉽게 떠오르는가로 판단하는 방법이다. 닻 내림은 처음 본 숫자에 어림값이 끌려가는 현상이다.\n"
  "⟦이 휴리스틱들은 효율적이고 대체로 잘 들어맞지만, 예측할 수 있는 방향의 편향을 낳는다.⟧\n"
  "그렇다면 이 편향을 알고 있는 사람은 어떻게 생각해야 할까?",
  "출처: A. Tversky & D. Kahneman, Judgment under Uncertainty: Heuristics and Biases, Science 185(4157), 1974"),
 ("빠른 판단이 편하다는 이유로 쉽게 기대는 것이 습관이 되면, 우리는 스스로 생각하지 않고 눈앞의 자극을 따라가기 쉽다. 비판적 사고는 떠오른 답을 한 번 더 의심하는 데서 시작한다.\n"
  "2025학년도 수능 32번의 주제는 ‘비판적 사고와 자극 중심의 삶’이다. 휴리스틱이 어떤 편향을 낳는지 알고 읽으면 heuristic(어림짐작), convenience(편리함), stimulus(자극) 같은 단어가 한 줄로 이어진다.\n"
  "⟦휴리스틱은 생각을 줄여 주지만, 비판적 사고는 그 줄어든 생각을 되살린다.⟧",
  "")]
wA=[Pill('기출 단어 · 2025 수능 32번'),Head([[('생각의 ',False),('지름길',True)]]),
  Word('heuristic','어림짐작, 휴리스틱','A heuristic gives a fast answer.'),
  Word('convenience','편리함','We often choose convenience over thought.'),
  Word('stimulus','자극','A stimulus can draw our attention.'),
  Word('exhausting','지치게 하는','Thinking carefully can be exhausting.'),
  Word('inexperienced','경험이 없는','Inexperienced people trust quick guesses.')]
wB=[Pill('기출 단어 · 2025 수능 32번'),Head([[('비판적 ',False),('사고',True)]]),
  Word('succumbing','굴복하는','Succumbing to habit limits thought.'),
  Word('liberation','해방','Critical thinking brings liberation.'),
  Word('imperfect','불완전한','Quick judgments are imperfect.'),
  Word('possession','소유','Attention is a precious possession.'),
  Word('emotions','감정들','Emotions can steer our choices.')]
make(th,NO,'비판적 사고와 휴리스틱','output/no15_glass',cover,[wA,wB],PAGES,HL='#F3D3DB')
