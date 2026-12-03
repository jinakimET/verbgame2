# No.11 몸집과 대사 (클라이버 법칙) — 새 양식. 컬러칩 39 (#347246 #BCCBAE #A49274) 숲 초록
from newfmt import *
th=Theme(base='#0C2616',blobs=['#347246','#BCCBAE','#A49274'],acc='#C9D8B8',acc_txt='#0C2616',soft='#E3EBDA',dim=0.5)
NO='No.11'
cover=[Card([Pill(f'{NO} · 과학·기술'),
  Gap(20),Head(['몸집이 10배면',[('에너지',True),('도 10배?',False)]],size=100),Gap(10),
  Text('쥐와 코끼리가\n에너지를 쓰는 방식',46,bold=True,lh=1.45),
  Gap(24),Stamp('2026 수능 26번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n클라이버 법칙 (Kleiber\'s law)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("동물은 가만히 있어도 에너지를 쓴다. 숨을 쉬고 체온을 지키고 심장을 뛰게 하는 데 드는 이 최소한의 에너지를 대사량이라고 한다. 몸무게가 10배인 동물은 대사량도 10배일까?\n"
  "몸이 커지면 열을 내보내는 피부 면적은 몸무게만큼 빨리 늘지 않는다. 몸무게가 10배가 될 때 표면적은 약 4.6배가 된다. 이 계산에 따라 대사량이 몸무게의 3분의 2제곱에 비례할 것이라는 기대가 있었다.\n"
  "⟦그렇다면 실제 측정값은 이 기대와 맞았을까?⟧",
  "※ 표면적 4.6배는 10의 3분의 2제곱 계산값"),
 ("1932년 막스 클라이버는 쥐에서 소까지 여러 동물의 측정 결과를 모아 몸무게와 대사량의 관계를 살폈다.\n"
  "⟦그는 대사량이 3분의 2제곱보다 4분의 3제곱에 더 잘 들어맞는다는 것을 보였다.⟧ 이 관계를 클라이버 법칙이라고 부른다.\n"
  "몸무게가 10배가 되면 대사량은 약 5.6배가 된다. 그러면 몸무게 1킬로그램당 쓰는 에너지는 몸집이 클수록 줄어든다는 뜻이다. 작은 동물이 큰 동물보다 몸무게에 비해 더 많은 에너지를 쓰는 까닭이 여기에 있다.\n"
  "그렇다면 왜 하필 4분의 3일까?",
  "출처: M. Kleiber, Body size and metabolism, Hilgardia, 1932 (이차 자료 요약 기준) · ※ 5.6배는 10의 4분의 3제곱 계산값"),
 ("1997년 제프리 웨스트, 제임스 브라운, 브라이언 엔퀴스트는 《사이언스》에서 하나의 설명을 내놓았다. 혈관처럼 가지를 치며 온몸에 영양을 나르는 관의 연결망이 일정한 규칙으로 뻗어 있다고 보면 4분의 3제곱이 나온다는 것이다. 이 설명을 둘러싼 논쟁은 지금도 이어지고 있다.\n"
  "2026학년도 수능 26번은 막스 클라이버의 생애를 다룬 글이다. 이 법칙을 알고 읽으면 pioneer(선구자), metabolism(대사) 같은 단어가 한 줄로 이어진다.\n"
  "⟦몸집이 커질수록 몸무게당 에너지는 줄어든다. 클라이버 법칙은 이 규칙을 한 줄의 관계로 보여 준다.⟧",
  "출처: G. B. West, J. H. Brown, B. J. Enquist, Science, 1997 (이차 자료 요약 기준)")]
wA=[Pill('기출 단어 · 2026 수능 26번'),Head([[('클라이버와 ',False),('대사',True)]]),
  Word('pioneer','선구자','Kleiber was a pioneer of metabolism research.'),
  Word('nutrition','영양','Animals get energy from nutrition.'),
  Word('metabolism','대사, 신진대사','A small animal has a fast metabolism.'),
  Word('distinguished','뛰어난, 저명한','He was a distinguished scientist.'),
  Word('subsequently','그 후에','He subsequently published his results.')]
wB=[Pill('기출 단어 · 2026 수능 26번'),Head([[('생애와 ',False),('업적',True)]]),
  Word('translated','번역된','His paper was translated into English.'),
  Word('outstanding','뛰어난','She did outstanding work.'),
  Word('undergraduates','학부생들','He taught undergraduates.'),
  Word('graduate','대학원의','He worked at a graduate school.'),
  Word('honor','영예, 명예','He received an honor for his work.')]
make(th,NO,'몸집과 대사','output/no11_glass',cover,[wA,wB],PAGES,HL='#D5E2C8')
