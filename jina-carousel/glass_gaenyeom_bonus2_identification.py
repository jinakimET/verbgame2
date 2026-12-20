# 개념편 번외 2 동일시: 되고 싶어서 따라 하는 동조 — 새 양식. 켈먼 3과정 2/3. 컬러칩: 딥 틸 계열 (#06302E #1FA89A #BDEDE4)
from newfmt import *
th=Theme(base='#052725',blobs=['#1FA89A','#0F6B63','#BDEDE4'],acc='#BDEDE4',acc_txt='#052725',soft='#E3F7F2',dim=0.5)
NO='개념편 번외 2'
cover=[Card([Pill(f'{NO} · 심리'),
  Gap(20),Head(['닮고 싶어서',[('따라',True),(' 하는 마음',False)]],size=100),Gap(10),
  Text('좋아하는 집단이 되려는\n동조, 동일시',46,bold=True,lh=1.45),
  Gap(24),Stamp('2027 수능 33번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n동일시 (identification) · 켈먼의 3과정 ②',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("새로 들어온 동아리 회원이 선배들의 말투와 생활 방식을 열심히 따라 한다. 누가 시켜서도, 상을 받으려고도 아니다. 그 동아리의 일원이 되고 싶어서다.\n"
  "1958년 켈먼이 나눈 세 과정 가운데 두 번째가 이것이다. ⟦동일시(identification)는 자신이 좋아하거나 닮고 싶은 상대·집단과 관계를 맺고 이어 가려고 그 집단의 기대와 역할을 따르는 것이다.⟧\n"
  "그렇다면 이 따라 하기는 앞 편의 준수와 무엇이 다를까?",
  "출처: H. C. Kelman, Journal of Conflict Resolution 2(1), 1958, 51–60 · 동아리 사례는 이해를 돕기 위한 예시"),
 ("준수는 벌이나 눈치를 피하려는 마음에서 나오므로 속생각은 그대로 둔 채 겉행동만 맞춘다. 동일시는 집단을 좋아하는 마음에서 나오므로 집단 안에 머무는 동안 행동뿐 아니라 태도까지 집단을 닮아 간다.\n"
  "⟦동일시는 관계를 지키려고 따르는 동조이므로, 소속이 바뀌면 태도도 달라질 수 있다.⟧ 졸업하거나 동아리를 떠난 회원이 예전 스타일로 돌아가는 것이 그런 경우다. 그 생각이 모든 상황에서 완전히 자기 신념으로 굳은 것은 아니기 때문이다.\n"
  "그럼 집단에서 배운 것이 개인에게 남는 정도는 수능 지문에서 어떻게 나올까?",
  "출처: Kelman 1958 (동일시는 ‘존경하는 상대’와 관계가 있는 영향이라는 설명) · 준수와의 비교와 사례의 전개는 지나쌤 원고 정리"),
 ("2027학년도 수능 33번의 주제는 문화에 따라 배우는 내용이 달라진다는 것이다. anthropologists(인류학자), cultural(문화의), community(공동체), individual(개인), conformity(순응) 같은 단어가 나온다.\n"
  "개인은 속한 공동체에서 말투와 생활 방식을 배운다. 그 과정에서 동일시가 일어나는 경우가 많다고 볼 수 있다.\n"
  "⟦동일시는 속한 집단에서 배운 것이 그 집단과의 관계 속에서 유지되는 동조이다.⟧ 그럼 집단이 바뀌어도 변하지 않는 동조는 어떤 것일까? 다음 편에서 이어진다.",
  "출처: 2027학년도 수능 33번 주제·단어 확인 · 수능 주제와 동일시를 잇는 설명은 이 편의 해석")]
wA=[Pill('기출 단어 · 2027 수능 33번'),Head([[('집단과 ',False),('개인',True)]]),
  Word('community','공동체','Each community has its own rules.'),
  Word('individual','개인','An individual often follows the group.'),
  Word('cultural','문화의','Cultural norms differ by place.'),
  Word('anthropologists','인류학자들','Anthropologists study cultures.'),
  Word('imitate','모방하다 (2024 수능 29번)','Children imitate the people they admire.')]
make(th,NO,'동일시: 되고 싶어서 따라 하는 동조','output/gaenyeom_bonus2_identification',cover,[wA],PAGES,HL='#C9EFE6')
