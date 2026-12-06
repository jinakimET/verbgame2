# 번외 3편 JINA'S CRITIC — 새 양식(표지 + 지문 3쪽). 컬러칩 40. 지나쌤 글을 이어 쓰는 글로 재구성(슬라이드 구성 무시).
from newfmt import *
th=Theme(base='#111217',blobs=['#EF233C','#5A1018','#8C96A3'],acc='#FF4D5E',acc_txt='#111217',soft='#DFE5EB',dim=0.5)
NO='번외 3'
cover=[Card([Pill('THE QUESTION'),
  Gap(20),Head(['AI가 더 잘하는데,',[('외국어',True),('를 왜 배워?',False)]],size=100),Gap(14),
  Text('듣고, 말하고, 읽고, 쓰는 것까지\nAI가 대신해 줄 수 있는 시대.',44,bold=True,lh=1.5),
  Gap(20),
  Text('그런데 우리는 왜 여전히\n외국어를 배우려고 할까?',40,th.soft,lh=1.5)],pad=64)]
PAGES=[
 ("듣고, 말하고, 읽고, 쓰는 일까지 AI가 대신해 줄 수 있는 시대다. 그런데 우리는 왜 여전히 외국어를 배우려고 할까?\n"
  "김치를 사 먹을 수 있는데도 김치를 담그고, 비행기가 더 빠른데도 자동차를 탄다. 우리는 모든 일을 가장 빠르고 효율적인 방법으로만 선택하지 않는다.\n"
  "⟦할 수 있다는 것과 직접 해보고 싶다는 것은 다르다.⟧\n"
  "그렇다면 외국어는 AI가 대신해 줄 수 있어도, 직접 배울 때만 얻는 것이 있을까?",
  ""),
 ("AI는 내 말을 번역하고, 내 글을 다듬고, 내가 읽지 못하는 글을 읽어 준다. 하지만 언어는 정보를 전달하는 도구만은 아니다. 내가 오랫동안 품어 온 생각, 그 생각이 만들어진 과정, 말로 다 설명하기 어려운 의도까지 언어에 담긴다.\n"
  "⟦언어는 생각이 타인에게 도달하는 방식이다.⟧ AI는 표현을 도울 수 있지만, 그 생각을 살아온 사람을 대신할 수는 없다.\n"
  "외국어를 배우는 일도 단어를 외우는 일이 아니다. 모르는 것을 궁금해하고, 이해하지 못했던 것을 하나씩 알아 가고, 마침내 그 표현을 내 생각에 맞게 써 보는 과정이다. 그 과정을 지나면 무엇이 남을까?",
  ""),
 ("누군가 대신 완성해 준 문장을 얻는 것과 내가 직접 문장을 완성하는 것은 다르다. 서툴렀던 표현을 스스로 이해하고 내 생각을 담아 문장으로 만들었을 때의 자기효능감은, 결과물을 얻는 것과 같지 않다. ⟦내가 할 수 있게 되었다는 감각, 그것이 배움이 주는 고유한 보상이다.⟧\n"
  "AI는 500페이지를 3분 만에 쓸 수 있다. 하지만 500시간 동안 살아온 생각을 다섯 줄에 담아 누군가의 마음과 생각에 도달하는 일은, 글을 생성하는 일이 아니라 한 인간이 자기 삶으로 만들어 온 것을 나누는 일이다.\n"
  "⟦If AI can do it for us, does that mean we no longer need to learn how to do it ourselves?⟧",
  "")]
wA=[Pill('단어 · 표현 정리 1'),Head([[('생각을 ',False),('전하는 말',True)]]),
  Word('translate','번역하다','AI can translate my words in seconds.'),
  Word('polish','다듬다','AI can polish a sentence.'),
  Word('convey','전달하다','Language conveys more than information.'),
  Word('compress','압축하다','She compressed her ideas into five lines.'),
  Word('reach','도달하다','Words can reach another person\'s mind.')]
wB=[Pill('단어 · 표현 정리 2'),Head([[('배움이 주는 ',False),('보상',True)]]),
  Word('curiosity','호기심','Curiosity is where learning starts.'),
  Word('self-efficacy','자기효능감','Writing it myself builds self-efficacy.'),
  Word('sense of accomplishment','성취감','I felt a sense of accomplishment.'),
  Word('barrier','장벽','AI can lower the language barrier.'),
  Word('generate','생성하다','AI can generate 500 pages in minutes.')]
make(th,NO,'AI 시대의 외국어','output/bonus03_critic_page',cover,[wA,wB],PAGES,HL='#F9C5CB',CHIP="JINA'S CRITIC")
