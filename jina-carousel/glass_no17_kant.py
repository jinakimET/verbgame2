# No.17 칸트: 이성과 법의 지배 — 새 양식. 컬러칩 3 (#1A2841 #F0E1CE #B11722)
from newfmt import *
th=Theme(base='#1A2841',blobs=['#B11722','#3B5380','#0F1A2E'],acc='#F0E1CE',acc_txt='#1A2841',soft='#F0E1CE',dim=0.5)
NO='No.17'
cover=[Card([Pill(f'{NO} · 철학'),
  Gap(20),Head(['법이 있어야',[('자유',True),('로울 수 있을까?',False)]],size=100),Gap(10),
  Text('칸트가 말한\n이성과 법의 관계',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 34번 연결',38),Gap(16),
  Text('오늘 읽을 인물\n임마누엘 칸트 (1724~1804)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1784년 12월, 독일 잡지 《베를린 월보》에 칸트의 짧은 글이 실렸다. 제목은 ‘계몽이란 무엇인가라는 물음에 대한 답’이었다. 칸트는 계몽을 스스로 초래한 미성숙에서 벗어나는 일이라고 보았다. 남이 대신 생각해 주는 대로 따르지 않고 자기 이성을 스스로 쓰는 것이다. 그는 이를 ‘감히 알려고 하라(Sapere aude)’라는 말로 요약했다.\n"
  "⟦계몽은 각자가 자기 이성을 쓸 용기를 내는 일이다.⟧\n"
  "그런데 사람마다 이성을 제멋대로 쓰기 시작하면 서로 부딪히지 않을까?",
  "출처: Kant, Berlinische Monatsschrift 4 (1784), 481–494 · 모토의 번역은 판본마다 다름"),
 ("칸트의 답은 법이다. 모두에게 똑같이 적용되는 법 아래에서는 각자가 자유를 쓰되 남의 자유를 짓밟지 못한다. 스탠퍼드 철학 백과는 모든 사람이 법에 따른 자유를 누리고 부당한 힘을 피할 수 있는 상태를 칸트가 ‘최고의 정치적 선’, 곧 영원한 평화라 불렀다고 설명한다.\n"
  "1795년 칸트는 《영원한 평화를 위하여》에서 그 조건의 첫째로, 각 나라의 시민 헌법이 공화적이어야 한다고 썼다. 여기서 공화적이란 입법부와 행정부가 나뉜 대의 정치를 뜻한다.\n"
  "⟦법은 자유를 막는 울타리가 아니라, 자유끼리 부딪히지 않게 하는 약속이다.⟧ 그렇다면 이 생각은 수능 지문에서 어떤 단어로 나타날까?",
  "출처: Stanford Encyclopedia of Philosophy, Kant’s Social and Political Philosophy · 공화적 헌법 조항과 대의제 설명은 위키백과 등 2차 자료 기준"),
 ("2026학년도 수능 34번 원문에서 칸트는 법치를 안전과 평화뿐 아니라 자유의 궁극적 보증으로 옹호한다. 사회가 구속력 있는(binding) 법으로 나아가는 까닭은, 그런 법만이 사람들이 조화(harmony) 속에 살며 번영(prosper)하게 하기 때문이다. 낙관적인 인간관은 아니어서, ‘악마의 나라’도 모두를 똑같이 묶는 법 아래에서는 조화롭게 살 수 있다고 쓴다.\n"
  "법은 모든 이성적(rational) 존재가 자유롭게 택할 원칙을 구현한다. 그렇다면 법이 금하는 일은 어차피 이성적으로 하지 않을 일이다.\n"
  "⟦그런 법은 자유에 대한 제약으로 이해될 수 없다.⟧",
  "출처: 2026학년도 수능 34번 원문 대조 · 빈칸의 정답은 평가원 공식 답안으로 확인 필요")]
wA=[Pill('기출 단어 · 2026 수능 34번'),Head([[('법과 ',False),('자유',True)]]),
  Word('guarantee','보장하다','Law can guarantee our freedom.'),
  Word('binding','구속력 있는','The rule is binding for everyone.'),
  Word('rational','이성적인','Humans are rational beings.'),
  Word('harmony','조화','Laws keep society in harmony.'),
  Word('prosper','번영하다','Free societies tend to prosper.')]
wB=[Pill('기출 단어 · 2026 수능 34번'),Head([[('이성과 ',False),('사회',True)]]),
  Word('optimistic','낙관적인','Kant was optimistic about progress.'),
  Word('benevolence','선의, 자비','Benevolence alone cannot keep order.'),
  Word('suppress','억누르다','Law should not suppress freedom.'),
  Word('embodiment','구현, 화신','The law is the embodiment of reason.'),
  Word('inevitable','불가피한','Conflict seems inevitable without rules.')]
make(th,NO,'칸트: 이성과 법의 지배','output/no17_glass',cover,[wA,wB],PAGES,HL='#F0C9CC')
