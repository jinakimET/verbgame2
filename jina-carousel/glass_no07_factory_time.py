# No.7 공장이 바꾼 시간 개념 — 새 양식. 컬러칩 6 (Sky Blue #2C99D6 · Cloud White #F8FAFC · Scarlet Red #EB2F33) 하늘색
from newfmt import *
th=Theme(base='#08202F',blobs=['#2C99D6','#7CC4EA','#0F4C75'],acc='#8FCDEE',acc_txt='#08202F',soft='#D6EAF5',dim=0.5)
NO='No.7'
cover=[Card([Pill(f'{NO} · 경제·사회'),
  Gap(20),Head(['시계는 언제부터',[('노동',True),('을 지배했을까?',False)]],size=100),Gap(10),
  Text('해가 뜨면 일하던 사람들이\n종소리에 맞춰 일하게 된 이유',46,bold=True,lh=1.45),
  Gap(24),Stamp('2025 수능 23번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n시간 규율 (time-discipline)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("산업화 이전의 일은 해야 할 일의 양에 맞춰 흘러갔다. 가축을 먹이고 곡식을 거두는 일은 날씨와 계절, 해의 길이를 따랐고, 시계가 정한 몇 시부터 몇 시까지가 일의 기준이 되지는 않았다.\n"
  "⟦역사학자 E. P. 톰슨은 1967년 논문에서 이런 시간 감각을 ‘과업 중심(task-orientation)’이라고 불렀다.⟧ 일의 길이를 시계가 아니라 일 자체가 정했다는 뜻이다.\n"
  "그렇다면 공장은 이 시간 감각을 어떻게 바꾸었을까?",
  "출처: E. P. Thompson, Time, Work-Discipline, and Industrial Capitalism, Past & Present 38, 1967"),
 ("공장은 달랐다. 여러 사람이 같은 시각에 함께 일해야 기계가 돌아갔고, 한 사람이 늦으면 다른 사람의 일도 멈추었다. 그래서 출근과 식사 시각을 알리는 종과 시계가 필요해졌다. 영국의 도예가 조사이어 웨지우드의 ‘벨 웍스’ 공장은 일꾼을 호른이 아닌 종소리로 불러 모은 데서 그 이름이 붙었다.\n"
  "⟦톰슨은 이때부터 시간이 그냥 흘려보내는 것이 아니라, 돈처럼 아껴 쓰고 셈하는 것이 되었다고 보았다.⟧\n"
  "시간을 셈하는 방식이 정해지면, 일한 대가는 무엇으로 계산하게 될까?",
  "출처: E. P. Thompson, 1967 / 웨지우드 벨 웍스: World History Encyclopedia, Josiah Wedgwood"),
 ("시간을 셈하게 되자 일은 해야 할 일이 아니라 일한 시간으로 계산하기 쉬워졌고, 임금과 생산성도 시간을 기준으로 따지게 되었다. 2025학년도 수능 23번의 주제는 ‘산업화와 시간·생산성의 변화’이다.\n"
  "⟦결국 공장은 일의 단위를 ‘해야 할 일’에서 ‘일한 시간’으로 바꾸었고, 시간은 임금과 생산성을 재는 기준이 되었다.⟧\n"
  "이 배경을 알고 읽으면 productivity(생산성), wages(임금), factories(공장), machines(기계) 같은 단어가 한 줄로 이어진다.",
  "")]
wA=[Pill('기출 단어 · 2025 수능 23번'),Head([[('공장과 ',False),('생산성',True)]]),
  Word('productivity','생산성','Machines raised the productivity of workers.'),
  Word('wages','임금','Workers were paid wages by the hour.'),
  Word('factories','공장들','Large factories began to use clocks.'),
  Word('machines','기계들','Machines made work faster.'),
  Word('reorganize','재편하다','Owners had to reorganize the work.')]
wB=[Pill('기출 단어 · 2025 수능 23번'),Head([[('시간과 ',False),('변화',True)]]),
  Word('relationship','관계','Time and work have a close relationship.'),
  Word('volume','양, 부피','The volume of goods increased.'),
  Word('potential','잠재력','Each worker has the potential to produce more.'),
  Word('principles','원리, 원칙','Factories followed new principles of work.'),
  Word('shifts','변화, 교대 근무','Work shifts began at the same time.')]
make(th,NO,'공장이 바꾼 시간 개념','output/no07_glass',cover,[wA,wB],PAGES,HL='#BFE0F3')
