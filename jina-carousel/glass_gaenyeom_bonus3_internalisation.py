# 개념편 번외 3 내면화: 내 신념이 된 동조 — 새 양식. 켈먼 3과정 3/3. 컬러칩: 인디고 계열 (#15133F #6C63E8 #D7D3FF)
from newfmt import *
th=Theme(base='#110F36',blobs=['#6C63E8','#3A33A8','#D7D3FF'],acc='#D7D3FF',acc_txt='#110F36',soft='#ECEAFF',dim=0.5)
NO='개념편 번외 3'
cover=[Card([Pill(f'{NO} · 심리'),
  Gap(20),Head(['남이 안 봐도',[('똑같이',True),(' 하는 이유',False)]],size=100),Gap(10),
  Text('내 신념이 된 동조,\n내면화',46,bold=True,lh=1.45),
  Gap(24),Stamp('2024 수능 37번 · 2027 수능 33번',34),Gap(16),
  Text('오늘 읽을 개념\n내면화 (internalisation) · 켈먼의 3과정 ③',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("건강을 챙기는 친구들과 어울리다 운동과 식단 관리의 효과를 직접 느낀 사람이 있다. 시간이 지나 혼자 살게 되어도 그는 운동을 계속한다. 친구도, 칭찬도, 벌도 없는데 달라지지 않는다.\n"
  "켈먼의 세 번째 과정이 이것이다. ⟦내면화(internalisation)는 집단의 규범이나 의견이 실제로 옳다고 스스로 납득해 자신의 가치 체계로 받아들이는 것이다.⟧ 겉행동과 속마음이 하나로 일치한다.\n"
  "그렇다면 집단이 바뀌어도 남는 신념은 실제로 확인된 적이 있을까?",
  "출처: H. C. Kelman, Journal of Conflict Resolution 2(1), 1958, 51–60 · 운동 사례는 이해를 돕기 위한 예시"),
 ("1935년부터 시어도어 뉴컴은 베닝턴 대학 학생들의 태도를 추적했다. 보수적인 가정에서 자란 학생들이 매우 진보적인 학교 분위기 속에서 정치 성향이 보수 쪽에서 진보 쪽으로 옮겨 갔다.\n"
  "⟦졸업하고 25년이 지나 다시 만났을 때도 이들은 평균적으로 꽤 진보적인 성향을 유지하고 있었다.⟧ 학교라는 집단을 떠난 뒤에도 태도가 남은 것이다.\n"
  "다만 이 연구가 모두를 내면화로 설명하는 것은 아니다. 중요한 것은 집단이 사라져도 태도가 이어졌다는 점이다. 그럼 세 과정을 한눈에 놓으면 무엇이 달라질까?",
  "출처: T. M. Newcomb 외, Persistence and Change: Bennington College and Its Students After Twenty-Five Years, 1967 (이차 자료 요약 기준)"),
 ("준수는 겉행동만 맞추고, 동일시는 관계가 이어지는 동안 태도까지 맞춘다. 내면화는 옳다고 믿기 때문에 남이 보든 안 보든, 집단이 바뀌든 기준이 같다.\n"
  "2024학년도 수능 37번은 규범이 생기고 제재가 따르는 순서를, 2027학년도 수능 33번은 문화에 따라 배우는 내용이 달라진다는 주제를 다룬다. 규범(norm)을 따르는 이유가 제재인지, 관계인지, 스스로의 확신인지에 따라 동조의 깊이가 달라진다.\n"
  "⟦같은 행동도 따르는 이유에 따라 준수, 동일시, 내면화로 나뉜다.⟧",
  "출처: 2024학년도 수능 37번 · 2027학년도 수능 33번 주제·단어 확인 · 세 과정과 수능 주제를 잇는 설명은 이 편의 해석")]
wA=[Pill('기출 단어 · 2027 수능 36번 외'),Head([[('스스로 ',False),('받아들이다',True)]]),
  Word('norm','규범','Every group has its own norm.'),
  Word('absolute','절대적인 (2027 수능 33번)','He holds an absolute belief in fairness.'),
  Word('motivated','동기가 부여된 (2026 수능 29번)','She is motivated by her own goals.'),
  Word('innate','선천적인 (2024 수능 29번)','Some habits are innate, others are learned.'),
  Word('desirable','바람직한 (2025 수능 20번)','Daily exercise is a desirable habit.')]
make(th,NO,'내면화: 내 신념이 된 동조','output/gaenyeom_bonus3_internalisation',cover,[wA],PAGES,HL='#D9D5FF')
