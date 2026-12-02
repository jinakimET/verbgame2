# No.9 동조와 집단 규범 — 새 양식. 컬러칩 23 (Color Hunt 브라운·베이지 #AD8B73 #CEAB93 #E3CAA5 #FFFBE9)
from newfmt import *
th=Theme(base='#241A12',blobs=['#AD8B73','#8A6A52','#CEAB93'],acc='#E3CAA5',acc_txt='#241A12',soft='#FFFBE9',dim=0.5)
NO='No.9'
cover=[Card([Pill(f'{NO} · 심리'),
  Gap(20),Head(['정답이 보여도',[('다수',True),('를 따를까?',False)]],size=100),Gap(10),
  Text('규범은 어떻게 생기고\n우리는 왜 따라갈까?',46,bold=True,lh=1.45),
  Gap(24),Stamp('2024 수능 37번 · 2027 수능 33번',34),Gap(16),
  Text('오늘 읽을 개념\n동조와 집단 규범 (conformity, group norm)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("어두운 방에서 가만히 있는 불빛 하나를 오래 보면 불빛이 움직이는 것처럼 보인다. 1936년 무자퍼 셰리프는 이 착시를 이용해 사람들이 불빛이 얼마나 움직였는지 소리 내어 말하게 했다.\n"
  "⟦여럿이 함께 판단하자 사람들의 추정치는 점점 비슷한 값으로 모여, 집단 안에 공통된 기준이 생겼다.⟧ 혼자 판단한 사람들은 각자 좁은 범위의 값을 말했지만, 그 값은 집단마다 크게 달랐다. 정답이 없는 상황에서 집단의 규범이 만들어진 것이다.\n"
  "그렇다면 정답이 분명할 때도 사람들은 다수를 따를까?",
  "출처: M. Sherif, The Psychology of Social Norms, 1936"),
 ("1951년 솔로몬 애시는 선의 길이를 비교하는 쉬운 과제를 냈다. 정답은 누가 봐도 분명했지만, 실험 참가자 곁의 다른 사람들이 모두 같은 틀린 답을 말하도록 짜 놓았다.\n"
  "⟦실험 참가자 50명은 틀린 답이 나온 12번의 시행에서 평균 약 37% 다수의 틀린 답을 따랐고, 4분의 3 가까이가 한 번 이상 다수를 따랐다.⟧ 이처럼 개인이 집단의 압력에 맞춰 생각이나 행동을 바꾸는 일을 동조(conformity)라고 한다.\n"
  "셰리프의 실험은 규범이 생기는 과정을, 애시의 실험은 규범을 따르는 모습을 보여 준다. 그럼 이 둘은 수능 지문과 어떻게 만날까?",
  "출처: S. E. Asch, 1951 · 1956 (참가자 수와 비율은 이차 자료 요약 기준)"),
 ("2024학년도 수능 37번은 집단 규범이 생겨나고, 규범을 어긴 사람이 제재를 받는 순서를 다룬다. prescribe(규정하다), conform(따르다), sanction(제재하다) 같은 단어가 여기서 나온다.\n"
  "2027학년도 수능 33번에는 문화에 따라 배우는 내용이 달라진다는 주제와 anthropologists(인류학자), conformity(순응) 같은 단어가 나온다.\n"
  "⟦규범은 처음에 함께 판단하는 가운데 만들어지고, 그 뒤에는 집단 안에서 따르게 만드는 힘이 된다.⟧",
  "")]
wA=[Pill('기출 단어 · 2024 수능 37번'),Head([[('규범과 ',False),('제재',True)]]),
  Word('prescribe','규정하다','Rules prescribe how we should act.'),
  Word('conform','따르다','Most people conform to group rules.'),
  Word('sanction','제재하다','A group may sanction those who break a norm.'),
  Word('conformity','순응','Conformity keeps a group together.'),
  Word('gesture','몸짓','A simple gesture can show a norm.')]
wB=[Pill('기출 단어 · 2027 수능 33번'),Head([[('문화와 ',False),('학습',True)]]),
  Word('anthropologists','인류학자들','Anthropologists study cultures.'),
  Word('cultural','문화의','Cultural norms differ by place.'),
  Word('demonstrate','보여 주다','Studies demonstrate the power of groups.'),
  Word('individual','개인','An individual often follows the group.'),
  Word('community','공동체','Each community has its own rules.')]
make(th,NO,'동조와 집단 규범','output/no09_glass',cover,[wA,wB],PAGES,HL='#E9D5B5')
