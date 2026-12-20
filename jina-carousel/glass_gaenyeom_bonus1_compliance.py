# 개념편 번외 1 준수: 겉으로만 따르는 동조 — 새 양식. 켈먼 3과정 1/3. 컬러칩: 번트 오렌지 계열 (#3B1708 #E8743B #F6C28B)
from newfmt import *
th=Theme(base='#2A1006',blobs=['#E8743B','#9C3F16','#F6C28B'],acc='#F6C28B',acc_txt='#2A1006',soft='#FFEBD6',dim=0.5)
NO='개념편 번외 1'
cover=[Card([Pill(f'{NO} · 심리'),
  Gap(20),Head(['겉으론 따르고',[('속',True),('은 그대로?',False)]],size=100),Gap(10),
  Text('눈치와 보상 때문에\n따르는 동조, 준수',46,bold=True,lh=1.45),
  Gap(24),Stamp('2024 수능 37번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n준수 (compliance) · 켈먼의 3과정 ①',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("회식 자리에서 술을 좋아하지 않는데도 분위기를 깨기 싫어 잔을 받는 사람이 있다. 그 사람은 혼자 있을 때는 술을 전혀 찾지 않는다. 겉으로는 집단에 맞췄지만 속생각은 그대로인 것이다.\n"
  "1958년 심리학자 허버트 켈먼은 집단의 영향이 사람을 바꾸는 방식을 준수, 동일시, 내면화 세 과정으로 나누었다. ⟦준수(compliance)는 보상을 기대하거나 처벌을 피하려고 겉으로만 영향에 따르는 것이다.⟧\n"
  "그렇다면 겉으로만 따르는 모습은 실험에서 어떻게 나타났을까?",
  "출처: H. C. Kelman, Journal of Conflict Resolution 2(1), 1958, 51–60 · 회식 사례는 이해를 돕기 위한 예시"),
 ("1951년 솔로몬 애시는 선의 길이를 비교하는 쉬운 과제를 냈다. 정답은 누가 봐도 분명했지만, 실험 참가자 곁의 다른 사람들이 모두 같은 틀린 답을 말하도록 짜 놓았다.\n"
  "⟦참가자들은 틀린 답이 나온 12번의 시행에서 평균 약 37% 다수의 틀린 답을 따랐고, 4분의 3 가까이가 한 번 이상 다수를 따랐다.⟧ 정답이 분명한데도 말을 맞춘 것이다.\n"
  "다만 입으로 따라 말한 것이 속마음까지 바뀐 것인지는 이 결과만으로 알 수 없다. 겉행동과 속마음을 나누어 보아야 준수가 보인다. 그럼 이 개념은 수능 지문과 어떻게 만날까?",
  "출처: S. E. Asch, 1951 · 1956 (참가자 수와 비율은 이차 자료 요약 기준)"),
 ("2024학년도 수능 37번은 집단 규범이 생겨나고, 규범을 어긴 사람이 제재를 받는 순서를 다룬다. conform(따르다), sanction(제재하다), conformity(순응) 같은 단어가 여기서 나온다.\n"
  "제재는 벌을 피하려고 규범에 맞추게 만드는 힘이므로, 준수가 일어나는 대표적인 이유가 된다.\n"
  "⟦준수는 겉행동만 집단에 맞추는 동조이고, 그 힘은 보상과 처벌이 눈앞에 있을 때 가장 크다.⟧ 그럼 속마음까지 집단에 맞추는 동조는 무엇일까? 다음 편에서 이어진다.",
  "출처: 2024학년도 수능 37번 주제·단어 확인 · 제재와 준수를 잇는 설명은 이 편의 해석 · 보상·처벌이 사라지면 약해진다는 설명은 일반적인 교재 설명")]
wA=[Pill('기출 단어 · 2024 수능 37번'),Head([[('따르게 ',False),('만드는 힘',True)]]),
  Word('prescribe','규정하다','Rules prescribe how we should act.'),
  Word('conform','따르다','Most people conform to group rules.'),
  Word('sanction','제재하다','A group may sanction those who break a norm.'),
  Word('conformity','순응','Conformity keeps a group together.'),
  Word('privately','속으로, 사적으로','She privately disagreed with the group.')]
make(th,NO,'준수: 겉으로만 따르는 동조','output/gaenyeom_bonus1_compliance',cover,[wA],PAGES,HL='#F7D3AE')
