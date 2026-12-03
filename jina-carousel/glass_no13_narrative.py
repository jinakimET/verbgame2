# No.13 이야기의 힘: 내러티브 경쟁 — 새 양식. 컬러칩 44 (Butter Yellow 7401 C · Raspberry 7636 C · Pistachio 580 C) 라즈베리
from newfmt import *
th=Theme(base='#2A0A12',blobs=['#AF2F48','#6E1D2D','#C7D5A0'],acc='#FBE8AD',acc_txt='#2A0A12',soft='#FBEFD2',dim=0.5)
NO='No.13'
cover=[Card([Pill(f'{NO} · 언어·미디어'),
  Gap(20),Head(['사실보다 이야기가',[('먼저',True),(' 믿어질 때',False)]],size=96),Gap(10),
  Text('같은 사건을 두고\n이야기들이 겨루는 방식',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 38번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n내러티브 몰입 (narrative transportation)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("우리는 숫자와 주장보다 이야기에 더 쉽게 마음이 움직인다. 이야기 속에서는 장면이 떠오르고 감정이 생기고, 주의가 한곳으로 모인다.\n"
  "⟦2000년 멜라니 그린과 티머시 브록은 이처럼 이야기 속으로 빠져드는 상태를 ‘이야기 몰입(transportation)’이라 부르고, 상상, 감정, 주의 집중이 함께 일어나는 상태라고 정의했다.⟧\n"
  "그렇다면 이야기에 빠져드는 일은 우리의 믿음에도 영향을 줄까?",
  "출처: M. C. Green & T. C. Brock, Journal of Personality and Social Psychology 79(5), 2000"),
 ("그린과 브록은 사람들에게 이야기를 읽게 한 뒤 몰입한 정도와 믿음을 함께 쟀다. 정신 질환자를 다룬 이야기를 읽은 사람들은 이야기와 같은 쪽의 믿음을 말했다.\n"
  "⟦이야기에 더 깊이 빠져든 사람일수록 이야기가 전하는 내용에 더 크게 설득되었다.⟧\n"
  "몰입은 이야기를 읽는 즐거움에서 그치지 않고, 읽은 사람의 믿음을 이야기 쪽으로 옮겨 놓는다.\n"
  "그렇다면 같은 사건을 두고 서로 다른 이야기가 나란히 놓이면 어떻게 될까?",
  "출처: M. C. Green & T. C. Brock, 2000 (이차 자료 요약 기준)"),
 ("같은 사건을 두고 서로 다른 이야기가 놓이면, 사람들은 어느 이야기에 더 깊이 빠져드느냐에 따라 다른 믿음을 갖게 된다. 이야기들은 사실의 양이 아니라 몰입을 얻는 정도로 겨루는 셈이다.\n"
  "2026학년도 수능 38번의 주제는 ‘내러티브 간의 경쟁’이다. 이 배경을 알고 읽으면 narratives(이야기들), persuasiveness(설득력), memorability(기억에 남는 정도) 같은 단어가 한 줄로 이어진다.\n"
  "⟦이야기는 믿음을 옮기고, 이야기들은 그 믿음을 두고 서로 겨룬다.⟧",
  "")]
wA=[Pill('기출 단어 · 2026 수능 38번'),Head([[('이야기의 ',False),('힘',True)]]),
  Word('narratives','이야기들, 서사들','Different narratives explain the same event.'),
  Word('persuasiveness','설득력','The persuasiveness of a story matters.'),
  Word('memorability','기억에 남는 정도','Memorability helps a story spread.'),
  Word('anecdotes','일화들','Anecdotes make an idea vivid.'),
  Word('identity','정체성','A story can shape our identity.')]
wB=[Pill('기출 단어 · 2026 수능 38번'),Head([[('이야기들의 ',False),('경쟁',True)]]),
  Word('incumbent','현재의, 기존의','The incumbent narrative is well known.'),
  Word('challenger','도전자','A challenger offers a new story.'),
  Word('rooted','뿌리를 둔','The story is rooted in people\'s beliefs.'),
  Word('ideology','이념','Ideology shapes the stories we accept.'),
  Word('unfortunate','불운한','The result was unfortunate for the challenger.')]
make(th,NO,'이야기의 힘','output/no13_glass',cover,[wA,wB],PAGES,HL='#F6E3A6')
