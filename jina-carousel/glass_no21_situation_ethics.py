# No.21 상황 윤리 vs 절대 윤리 — 새 양식. 컬러칩 7 (#121212 #FDF9EA #FE5105)
from newfmt import *
th=Theme(base='#161616',blobs=['#FE5105','#5A2308','#FDF9EA'],acc='#FE5105',acc_txt='#161616',soft='#FDF9EA',dim=0.5)
NO='No.21'
cover=[Card([Pill(f'{NO} · 철학·윤리'),
  Gap(20),Head(['거짓말은 언제나',[('틀린',True),(' 일일까?',False)]],size=100),Gap(10),
  Text('상황 윤리 vs 절대 윤리',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 30번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n상황 윤리 (situational ethics)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1797년 칸트는 〈인간애에서 거짓말할 권리라는 것에 대하여〉라는 글에서 벤저민 콩스탕의 반론에 답했다. 살인자가 문 앞에 와서 집에 숨은 친구의 행방을 물어도 거짓말을 해서는 안 되는가 하는 문제이다. 이 글은 보통 어떤 긴급한 상황에서도 진실을 말할 의무가 절대적이라는 주장으로 읽힌다.\n"
  "⟦규칙을 결과와 상관없이 언제나 지켜야 한다는 입장이 절대 윤리이다.⟧\n"
  "그렇다면 규칙보다 상황을 먼저 보는 입장은 무엇이라 말할까?",
  "출처: Kant, 1797 · ‘절대적 의무’라는 읽기가 통설이며, 이를 다르게 해석하는 학자(Wood, Varden 등)도 있음"),
 ("1966년 조지프 플레처는 《상황 윤리》를 냈다. 그는 언제나 선한 것은 사랑(아가페) 하나뿐이라고 보았다. 고정된 규칙으로 옳고 그름을 정하는 율법주의와, 규칙을 모두 버리는 무규범주의 사이의 ‘중간 길’을 찾겠다는 것이었다.\n"
  "플레처에게 규칙은 길잡이일 뿐이고, 무엇이 옳은지는 그 자리의 상황에서 사랑이 결정한다. 비판도 따랐다. 사랑과 자기 이익을 가를 기준이 없다는 지적이다.\n"
  "⟦상황 윤리는 규칙을 버리는 것이 아니라, 규칙보다 그 상황 속 사랑을 앞세운다.⟧ 그렇다면 두 입장은 수능 지문에서 어떤 말로 만날까?",
  "출처: J. Fletcher, Situation Ethics: The New Morality (1966) · 요약과 비판(McCabe 등)은 해설서·백과 기준(2차)"),
 ("2026학년도 수능 30번의 주제는 ‘상황 윤리와 스포츠 경쟁’이다. 이 배경을 알고 읽으면 situational(상황적인)과 absolute(절대적인), contrasting(대조되는) ethics(윤리)가 서로 맞서는 두 입장의 이름표라는 것이 보인다.\n"
  "스포츠는 규칙과 심판(officials)이 분명한 현장이다. 그래서 규칙을 어떻게 볼 것인가라는 물음이 가장 또렷하게 드러난다.\n"
  "⟦규칙을 끝까지 지킬 것인가, 상황을 따져 볼 것인가. 두 윤리는 이 물음에 서로 다르게 답한다.⟧",
  "")]
wA=[Pill('기출 단어 · 2026 수능 30번'),Head([[('두 윤리의 ',False),('이름표',True)]]),
  Word('situational','상황적인','Situational ethics looks at the case.'),
  Word('absolute','절대적인','Some rules are absolute.'),
  Word('justifies','정당화하다','Love justifies the choice.'),
  Word('contrasting','대조되는','They hold contrasting views.'),
  Word('ethics','윤리','Sports have their own ethics.')]
wB=[Pill('기출 단어 · 2026 수능 30번'),Head([[('경기장의 ',False),('규칙',True)]]),
  Word('officials','심판, 관계자','Officials enforce the rules.'),
  Word('admit','인정하다','He did not admit the foul.'),
  Word('competitive','경쟁적인','The game was highly competitive.'),
  Word('advantages','이점','Cheating gives unfair advantages.'),
  Word('abandon','포기하다','Should we abandon the rule?')]
make(th,NO,'상황 윤리 vs 절대 윤리','output/no21_glass',cover,[wA,wB],PAGES,HL='#FFD2BC')
