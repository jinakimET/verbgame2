import sys; sys.path.insert(0,'.')
from engine import *
# 번외 3편 JINA'S CRITIC — 컬러칩 40 (Obsidian Black #111217 · Ice Grey #DFE5EB · Racing Red #EF233C). 지나쌤이 직접 쓴 글을 그대로 슬라이드로 옮김.
th=Theme(base='#111217',blobs=['#EF233C','#5A1018','#8C96A3'],acc='#FF4D5E',acc_txt='#111217',soft='#DFE5EB',dim=0.5)
S=[]
# 1 THE QUESTION (표지)
S.append([Card([Pill('THE QUESTION'),
  Gap(20),Head(['AI가 더 잘하는데,',[('외국어',True),('를 왜 배워?',False)]],size=100),Gap(14),
  Text('듣고, 말하고, 읽고, 쓰는 것까지\nAI가 대신해 줄 수 있는 시대.',44,bold=True,lh=1.5),
  Gap(20),
  Text('그런데 우리는 왜 여전히\n외국어를 배우려고 할까?',40,th.soft,lh=1.5)],pad=64)])
# 2 THE ANALOGY
S.append([Pill('THE ANALOGY'),
  Card([Text('김치를 사 먹을 수 있는데\n왜 김치를 담글까?',46,bold=True,lh=1.5),
        Text('비행기가 더 빠른데\n왜 자동차가 필요할까?',46,bold=True,lh=1.5)],gap=26),
  Card([Text('우리는 모든 일을\n가장 빠르고 효율적인 방법으로만\n선택하지 않는다.',40,lh=1.5)]),
  Card([AccText('할 수 있다는 것과\n직접 해보고 싶다는 것은 다르니까.',44,True,1.5)],accent=True)])
# 3 BEYOND TRANSLATION
S.append([Pill('BEYOND TRANSLATION'),
  Card([Text('AI는 외국어를 대신할 수 있다.',40,bold=True),
        Text('내 말을 번역하고,\n내 글을 다듬고,\n내가 읽지 못하는 글을 읽어준다.',36,lh=1.45)],gap=14),
  Card([Text('하지만 언어는 단순히\n정보를 전달하는 도구만은 아니다.',38,lh=1.45),
        Text('내가 오랫동안 품어온 생각,\n그 생각이 만들어진 과정,\n말로 다 설명하기 어려운 의도까지.',36,th.soft,lh=1.45)],gap=14),
  Card([AccText('언어는 생각이 타인에게 도달하는 방식이다.',40,True,1.45),
        Text('AI는 표현을 도울 수 있지만,\n그 생각을 살아온 사람을 대신할 수는 없다.',34,lh=1.45)],accent=True,gap=14)])
# 4 THE PROCESS
S.append([Pill('THE PROCESS'),
  Card([Text('외국어를 배운다는 것은\n단순히 새로운 단어를 외우는 일이 아니다.',40,bold=True,lh=1.45),
        Text('모르는 것을 궁금해하고,\n이해하지 못했던 것을 하나씩 알아가고,\n어제는 몰랐던 표현을 오늘은 이해하고,\n마침내 그 표현을 내 생각에 맞게 사용해 보는 과정이다.',36,lh=1.5)],gap=18),
  Card([Text('궁금증에서 시작해\n이해를 거쳐\n자기만의 표현에 도달하는 것.',40,th.acc,True,lh=1.5)]),
  Card([AccText('배움에는 결과만으로 설명할 수 없는\n과정의 가치가 있다.',40,True,1.45)],accent=True)])
# 5 THE SATISFACTION
S.append([Pill('THE SATISFACTION'),
  Card([Text('누군가 대신 완성해 준 문장을 얻는 것과\n내가 직접 문장을 완성하는 것은 다르다.',40,bold=True,lh=1.5)]),
  Card([Text('처음에는 서툴렀던 표현을\n스스로 이해하고,\n내 생각을 담아 문장으로 만들었을 때.',36,lh=1.5),
        Text('그때의 자기효능감과 성취감은\n단순히 결과물을 얻는 것과 같지 않다.',36,th.soft,lh=1.5)],gap=16),
  Card([AccText('내가 할 수 있게 되었다는 감각.',44,True,1.45),
        Text('그것이 배움이 주는 고유한 보상이다.',38,bold=True)],accent=True,gap=12)])
# 6 THE REAL QUESTION
S.append([Pill('THE REAL QUESTION'),
  Card([Text('AI가 500페이지 분량의 글을\n3분 만에 만들어 낼 수는 있다.',40,bold=True,lh=1.5),
        Text('하지만 인간에게는\n500시간 동안 생각한 것을\n단 5줄로 압축해\n다른 사람의 생각 속으로 들어가는 글을 쓰는 일도 있다.',36,lh=1.5)],gap=16),
  Card([Text('중요한 것은 분량이나 속도가 아니다.',38,th.acc,True),
        Text('무엇을 말하고 싶은지,\n왜 그것을 말하고 싶은지,\n어떤 생각을 타인과 나누고 싶은지.',36,lh=1.5)],gap=14),
  Card([AccText('표현의 가치는 결국\n생각에서 시작된다.',44,True,1.45)],accent=True)])
# 7 THE CONCLUSION
S.append([Pill('THE CONCLUSION'),
  Card([Text('AI가 더 잘하는데\n외국어를 왜 배우느냐고?',40,bold=True,lh=1.5),
        Text('AI가 대신해 줄 수 있는 일과\n내가 직접 해보고 싶은 일은 다르다.',36,lh=1.5)],gap=14),
  Card([Text('우리는 단지 외국어라는 결과물을 얻기 위해\n언어를 배우는 것이 아니다.',36,lh=1.5),
        Text('더 많이 이해하고,\n더 깊이 생각하고,\n내 생각을 더 정확하게 표현하기 위해 배운다.',36,th.soft,lh=1.5)],gap=14),
  Card([AccText('AI는 언어의 장벽을 낮출 수 있다.\n하지만 더 넓은 세계를 이해하고 싶어 하는\n인간의 호기심까지 대신할 수는 없다.',38,True,1.5),
        Text('WHY LEARN A LANGUAGE IN THE AGE OF AI?',28,bold=True)],accent=True,gap=14)])
# 8 THE LAST QUESTION
S.append([Pill('THE LAST QUESTION'),
  Card([Text('AI는 500페이지를 3분 만에 쓸 수 있다.',40,bold=True,lh=1.5),
        Text('하지만 500시간 동안 살아온 생각을 다섯 줄에 담아 누군가의 마음과 생각에 도달하는 것.',36,lh=1.5),
        Text('그것은 단순히 글을 생성하는 일이 아니라, 한 인간이 자기 삶을 통해 만들어 온 것을 나누는 일이다.',36,th.soft,lh=1.5)],gap=18),
  Card([AccText('If AI can do it for us, does that mean we no longer need to learn how to do it ourselves?',42,True,1.45)],accent=True)])
render(th,S,'output/bonus03_critic/att',"JINA'S CRITIC",label='영어지문 세계관 번외 3')
