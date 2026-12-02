# No.10 시장이 가격을 매기지 못하는 가치(외부 효과) — 새 양식. 컬러칩 42 (Saffron Cherry #6D0317 · Rose Red #E52150 · Sunshine Yellow #F4EB06)
from newfmt import *
th=Theme(base='#1A0409',blobs=['#E52150','#6D0317','#C9A100'],acc='#F4EB06',acc_txt='#1A0409',soft='#FBE3E8',dim=0.5)
NO='No.10'
cover=[Card([Pill(f'{NO} · 경제·사회'),
  Gap(20),Head(['값이 없는 것도',[('비용',True),('일까?',False)]],size=100),Gap(10),
  Text('숲과 맑은 공기에\n가격표가 없을 때',46,bold=True,lh=1.45),
  Gap(24),Stamp('2024 수능 23번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n외부 효과 (externality)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("공장이 연기를 내뿜으면 이웃은 맑은 공기를 잃지만, 공장 주인은 그 값을 치르지 않는다. 이처럼 거래한 사람이 아닌 다른 사람에게 비용이나 이익이 대가 없이 넘어가는 일을 외부 효과(externality)라고 한다.\n"
  "⟦1920년 경제학자 아서 피구는 『The Economics of Welfare』에서 오염, 등대, 과학 연구처럼 보상 없는 이익이나 비용을 낳는 활동이 시장 가격과 사회 전체의 이익이 어긋나는 사례라고 보았다.⟧\n"
  "그렇다면 이런 어긋남은 누가, 어떻게 바로잡을까?",
  "출처: A. C. Pigou, The Economics of Welfare, 1920 (이차 자료 요약 기준)"),
 ("1960년 로널드 코스는 「사회적 비용의 문제」에서 피구와 다른 길을 보였다. 문제가 생긴 당사자들이 협상할 수 있다면 서로 합의해 해결할 수 있다는 것이다.\n"
  "⟦코스는 협상이 가능하다면, 처음에 권리가 누구에게 있든 결과가 효율적일 수 있다고 주장했다.⟧\n"
  "그런데 숲이나 공기처럼 마주 앉아 협상할 상대가 분명하지 않은 가치는 어떻게 따져야 할까?",
  "출처: R. H. Coase, The Problem of Social Cost, 1960 (이차 자료 요약 기준)"),
 ("1997년 로버트 코스탄자 연구진은 《네이처》에서 지구의 생태계 서비스 17가지를 16개 생물군계로 나누어 가치를 추정했다. ⟦그 값은 1년에 약 16조에서 54조 달러, 평균 약 33조 달러였고, 대부분은 시장 밖에 있었다.⟧ 당시 전 세계 국민총생산은 약 18조 달러였다.\n"
  "2024학년도 수능 23번의 주제는 ‘숲의 비시장적 생태계 가치를 평가해야 한다’이다. 시장에 가격이 없다고 가치가 없는 것은 아니라는 점을 알고 읽으면, ecosystem(생태계), habitat(서식지), inefficient(비효율적인) 같은 단어가 한 흐름으로 읽힌다.",
  "출처: R. Costanza et al., The value of the world's ecosystem services and natural capital, Nature 387, 1997")]
wA=[Pill('기출 단어 · 2024 수능 23번'),Head([[('숲의 ',False),('가치',True)]]),
  Word('ecosystem','생태계','A forest is a rich ecosystem.'),
  Word('habitat','서식지','Forests are the habitat of many animals.'),
  Word('purification','정화','Forests help the purification of water.'),
  Word('erosion','침식','Trees reduce soil erosion.')]
wB=[Pill('기출 단어 · 2024 수능 23번'),Head([[('시장과 ',False),('비용',True)]]),
  Word('incentive','유인책','Money can be an incentive to cut trees.'),
  Word('exploitation','착취, 개발','Forest exploitation brings quick profit.'),
  Word('extractive','채취하는','Extractive use takes resources from nature.'),
  Word('inefficient','비효율적인','Ignoring nature can be inefficient.')]
make(th,NO,'외부 효과','output/no10_glass',cover,[wA,wB],PAGES,HL='#F8F0A0')
