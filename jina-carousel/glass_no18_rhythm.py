# No.18 그림 속 리듬 — 새 양식. 컬러칩 5 (#4A388E #CDC6E4 #FFBF48)
from newfmt import *
th=Theme(base='#241A4D',blobs=['#4A388E','#FFBF48','#CDC6E4'],acc='#FFBF48',acc_txt='#241A4D',soft='#E6E1F2',dim=0.5)
NO='No.18'
cover=[Card([Pill(f'{NO} · 예술'),
  Gap(20),Head(['눈으로 보는 그림에서',[('리듬',True),('이 들릴까?',False)]],size=96),Gap(10),
  Text('반복과 변화가\n만드는 박자',46,bold=True,lh=1.45),
  Gap(24),Stamp('2027 수능 34번 연결',38),Gap(16),
  Text('오늘 읽을 작품\n《브로드웨이 부기우기》',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("1911년 칸딘스키는 《예술에서의 영적인 것에 대하여》에서 자기 그림을 음악 용어에 빗대어 인상, 즉흥, 구성으로 나누었다. MoMA는 이 책이 알아볼 수 있는 대상의 중요성을 더 낮추는 새 회화 범주를 음악에서 가져왔다고 설명한다. 그는 색도 소리에 견주어, 노랑을 트럼펫에, 파랑을 파이프오르간 소리에 빗댔다.\n"
  "⟦그림도 음악처럼, 대상을 그리지 않고 색과 형태만으로 느낌을 만들 수 있다.⟧\n"
  "그렇다면 소리가 없는 그림에서 박자는 어디서 생길까?",
  "출처: MoMA, Britannica · 책의 출간 연도는 자료에 따라 1911년 또는 1912년으로 적힘(초판 1911년 12월)"),
 ("박자는 반복에서 생긴다. 비슷한 모양과 색이 되풀이되면 눈은 그 간격을 박자처럼 따라간다. 몬드리안은 1940년 10월 뉴욕으로 건너와 1942~43년에 《브로드웨이 부기우기》를 그렸다. MoMA는 그가 재즈의 한 갈래인 부기우기를 아주 좋아했다고 전한다.\n"
  "이 작품에서는 검은 선이 사라지고, 한 가지 색으로 이어지던 띠가 여러 색의 짧은 조각으로 끊긴다. 해설에 따르면 어느 띠도 끝까지 같은 박자를 지키지 않는다.\n"
  "⟦반복이 일정한 박자를 만들고, 그 박자를 어긋나게 하면 살아 있는 리듬이 된다.⟧ 그런데 그림은 한눈에 펼쳐진 공간인데, 박자는 시간 속에서만 느껴지는 것 아닐까?",
  "출처: MoMA 소장품 기록(유화, 127×127cm, 1942–43) · 띠의 박자에 대한 설명은 작품 해설글 기준(2차)"),
 ("2027학년도 수능 34번 원문이 바로 이 물음을 다룬다. 화가들이 음악의 개념인 리듬을 끌어오는 것은 회화가 자기 한계를 넘어서려는 신호라고 한다. 공간 예술에는 늘 구성(composition)이 있었다. 부분들의 크기·모양·색·밝기(luminosity)의 비례가 보기 좋도록 배치하는 일이다. 리듬은 이 구성에 소리의 지속 시간 속에서 규칙적으로 되풀이되는(reoccurring) 패턴을 더한 것이다.\n"
  "⟦공간 속의 구성이 시간 속에서 차례로 지각되는(perceived) 선과 색의 패턴이 되는 순간, 구성은 리듬이 된다.⟧ rhythm, pattern, composition이 이 흐름의 말이다.",
  "출처: 2027학년도 수능 34번 원문 대조 · 빈칸의 정답은 평가원 공식 답안으로 확인 필요")]
wA=[Pill('기출 단어 · 2027 수능 34번'),Head([[('그림의 ',False),('박자',True)]]),
  Word('rhythm','리듬','Repeated shapes create rhythm.'),
  Word('composition','구성','The composition guides the eye.'),
  Word('overstep','넘어서다','Art can overstep old limits.'),
  Word('fundamental','근본적인','Line is a fundamental element.'),
  Word('pictorial','그림의','Pictorial space is not real space.')]
wB=[Pill('기출 단어 · 2027 수능 34번'),Head([[('눈이 ',False),('듣는 리듬',True)]]),
  Word('luminosity','밝기, 광도','The luminosity of yellow stands out.'),
  Word('reoccurring','되풀이되는','A reoccurring shape sets the beat.'),
  Word('pattern','패턴, 무늬','The pattern repeats across the canvas.'),
  Word('duration','지속 시간','Duration matters in music and in seeing.'),
  Word('perceive','인지하다','We perceive rhythm in space.')]
make(th,NO,'그림 속 리듬','output/no18_glass',cover,[wA,wB],PAGES,HL='#FFE1A3')
