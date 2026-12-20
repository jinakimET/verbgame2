# No.19 평판이라는 자본 — 새 양식. 컬러칩 34 (#0B3B8F #7C97AE #F3F4F7)
from newfmt import *
th=Theme(base='#0A2455',blobs=['#0B3B8F','#7C97AE','#06193D'],acc='#A9C0D6',acc_txt='#0A2455',soft='#E6EDF4',dim=0.5)
NO='No.19'
cover=[Card([Pill(f'{NO} · 경제'),
  Gap(20),Head(['계약서 없이도',[('거래',True),('가 이어질까?',False)]],size=96),Gap(10),
  Text('눈에 보이지 않는\n평판이라는 자본',46,bold=True,lh=1.45),
  Gap(24),Stamp('2025 수능 36번 연결',38),Gap(16),
  Text('오늘 읽을 개념\n평판 (reputation)',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("중세 지중해의 마그리브 상인들은 먼 항구의 대리인에게 물건을 맡겼다. 대리인이 가로채도 멀리서는 막기 어려웠다. 경제사학자 아브너 그레이프는 카이로 게니자 문서를 근거로, 이 상인들이 정보를 나누는 연합을 이루었다고 1989년 논문에서 설명했다. 그의 설명에서는 한 대리인이 속이면 소식이 퍼져 연합 안의 거래가 끊긴다.\n"
  "⟦법이 닿지 않는 곳에서는 ‘그 사람을 믿어도 되는가’를 알려 주는 정보가 계약서 역할을 했다.⟧\n"
  "그렇다면 서로 모르는 사람끼리는 그 정보를 어떻게 얻을까?",
  "출처: Greif, J. Economic History 49(4) (1989) · 반론: Edwards & Ogilvie(2008)는 공식 법적 집행도 작동했다고 봄"),
 ("낯선 사람끼리도 평판을 쌓는 장치가 있다. 1995년 문을 연 이베이는 거래가 끝나면 서로 후기를 남기게 했다. 레스닉과 제크하우저가 1999년 자료를 분석하니, 후기는 거래의 절반이 넘게 남았고 거의 언제나 긍정적이었으며 이후의 거래 성과를 예측했다.\n"
  "1998년 노왁과 지그문트는 《네이처》 논문에서, 남을 도우면 ‘이미지 점수’가 오르는 모형을 분석했다. 상대의 평판을 알 확률이 도움의 비용을 이익으로 나눈 값보다 커야 협력이 유지된다는 결과였다.\n"
  "⟦평판은 아는 사이가 아니어도 믿을 수 있게 하는 공유 기록이다.⟧ 그렇다면 평판은 어떻게 약속을 지키게 만들까?",
  "출처: Resnick & Zeckhauser, Trust Among Strangers in Internet Transactions (1999년 자료) · Nowak & Sigmund, Nature 393 (1998), 573–577"),
 ("평판이 약속을 지키게 하는 길은 두 갈래이다. 어기면 평판이 깎여 거래가 줄고, 그 평판을 잃지 않으려고 스스로 지킨다.\n"
  "2025학년도 수능 36번 원문은 이를 농촌의 농민과 지주로 보여 준다. 작은 농촌 공동체에서는 평판이 잘 알려진다. 지주는 보고된 수확량과 토양 상태로 농민을 감시(monitor)하고, 농민은 수확을 축소 보고(underreport)할 수 있다. 지주도 울타리와 배수로를 소홀히 관리(undermaintain)할 수 있다. 평가(assessments)가 쌓이면, 서로를 속이는 쪽은 거래를 거부당한다.\n"
  "⟦평판 자본은 계약을 어기면 가치가 떨어지기(devalued) 때문에 계약 집행을 돕는다.⟧",
  "출처: 2025학년도 수능 36번 원문 대조")]
wA=[Pill('기출 단어 · 2025 수능 36번'),Head([[('믿음의 ',False),('집행',True)]]),
  Word('enforcement','집행','Contract enforcement can be costly.'),
  Word('reputational','평판의','A reputational loss hurts trade.'),
  Word('devalued','가치가 떨어진','A broken promise leaves a name devalued.'),
  Word('undermaintain','소홀히 관리하다','Firms may undermaintain their image.'),
  Word('assessments','평가','Public assessments guide buyers.')]
wB=[Pill('기출 단어 · 2025 수능 36번'),Head([[('평판을 ',False),('지키다',True)]]),
  Word('monitor','감시하다','Traders monitor each other’s deals.'),
  Word('reputations','평판','Good reputations take years to build.'),
  Word('underreport','축소해서 보고하다','Some sellers underreport defects.'),
  Word('overuse','남용하다','Do not overuse trust.'),
  Word('fairness','공정성','Fairness keeps a market stable.')]
make(th,NO,'평판이라는 자본','output/no19_glass',cover,[wA,wB],PAGES,HL='#CFDDEB')
