# 추상 개념어 편 C01 justification — 영어지문 세계관 새 양식(표지 + 책 쪽 3 + 키워드 카드 + 미니 퀴즈)을 개념어용 고정 포맷으로 씀
# 고정 포맷: 표지(글라스) → 책1 막히는 기출 문장과 장면 → 책2 실험 → 책3 본래 뜻과 두 시장 대비 → 키워드 카드 → 미니 퀴즈(글라스)
# 컬러칩 41 Galactic Blue #04183B · True Blue #2C92E5 · Magenta Pink #ED1F9E
import os,glob
from newfmt import *
th=Theme(base='#04183B',blobs=['#2C92E5','#ED1F9E','#0A2A5C'],acc='#ED1F9E',acc_txt='#FFFFFF',soft='#BFDDF7',dim=0.5)
NO='개념어 01'; CODE='C01-JUST'; OUT=f'output/{CODE}'
cover=[Card([Pill('추상 개념어 01 · 기출 문장에서'),
  Gap(20),Head([[('justification',True)]],size=104),Gap(6),
  Text('이유가 먼저였을까,\n결정이 먼저였을까?',50,bold=True,lh=1.4),
  Gap(24),Stamp('2026 6월 고1 학평 21번',36),Gap(18),
  Text('오늘 읽을 문장\nWe are in a market for justifications.',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("2026년 6월 고1 학평 21번에 이런 문장이 나온다.\n"
  "⟦We are in a market for justifications.⟧\n"
  "‘우리는 정당화의 시장에 있다.’ 옮길 수는 있어도 장면이 안 떠오른다. 그럼 장면부터 만들어 보자.\n"
  "새 휴대폰이 갖고 싶어진 날, 지금 휴대폰의 흠이 눈에 들어온다. 앱은 느린 것 같고 배터리는 반나절도 못 가는 것 같다. 저녁이면 부모님께 드릴 말도 정리돼 있다. 인강을 들으려면 바꿔야 한다고.\n"
  "거짓말은 아니다. 다만 ⟦마음은 이미 정해졌고, 사실들은 그 마음을 편들도록 골라져 줄을 섰다.⟧ 설마 사람이 정말 이유를 나중에 지어낼까?",
  "출처: 2026년 6월 고1 학평 21번"),
 ("2005년 스웨덴 룬드대학교 연구진의 ‘선택맹(choice blindness)’ 실험이 있다. 참가자는 두 얼굴 사진 A와 B 가운데 더 매력적인 쪽을 골랐다. 누군가 A를 골랐다고 하자. 연구진은 몰래 사진을 바꿔 B를 건네며 왜 골랐는지 물었다.\n"
  "대부분은 바뀐 줄 몰랐고, B를 보며 고른 이유를 댔다. 귀걸이는 B만 했는데 귀걸이가 마음에 들었다고 답하는 식이었다. 속이려 한 것이 아니다. 내가 골랐다고 믿는 순간 이유가 따라 나왔다.\n"
  "⟦이유를 말할 수 있다고 해서, 그 이유 때문에 골랐다고 장담할 수는 없다.⟧ 그렇다면 justification은 나쁜 말일까?",
  "출처: Johansson, Hall 외, Science 310 (2005) · Scientific American, When Free Choice Is an Illusion"),
 ("justification은 나쁜 말이 아니다. 본래 ‘옳거나 그럴 만하다고 보여 주는 이유’다. 지각한 학생의 버스 고장이 그렇다. 다만 결론을 먼저 정하고 받침대를 뒤에서 끼우면 ‘합리화’에 가까워진다.\n"
  "지문도 두 시장을 나눈다. 생각을 따져 보고 믿음의 바탕을 고르는 생각의 시장, 믿는 것을 받쳐 줄 말을 골라 담는 정당화의 시장.\n"
  "⟦생각의 시장: 따져 본 뒤 → 믿는다⟧\n"
  "⟦정당화의 시장: 믿은 뒤 → 말을 고른다⟧\n"
  "휴대폰을 바꾸고 싶던 그날 저녁, 우리가 서 있던 곳이 정당화의 시장이다.",
  "지문 흐름 요약: 2026년 6월 고1 학평 21번")]
words=[[Pill('이 지문의 키워드 · 2026 6월 고1 21번'),Head([[('두 시장',False),(' 읽는 단어',True)]]),
  Word('market for ideas','생각을 견주어 고르는 곳','Science works like a market for ideas.'),
  Word('evaluate','따져 보다','Evaluate the facts before you decide.'),
  Word('form the basis of','~의 바탕이 되다','Facts should form the basis of beliefs.'),
  Word('justification','이미 정한 것을 받쳐 주는 이유','He found a justification after deciding.'),
  Word('shop for','골라 담다, 찾아다니다','We shop for words that agree with us.'),
  Text('예문은 학습용으로 새로 쓴 문장이에요.',26,th.soft)],
 [Pill('미니 퀴즈 · 읽고 나서'),Head([[('Mina',True),('의 이유는?',False)]],size=80),
  Card([Text('Mina had already decided to quit the morning study group. That evening, she listed the long bus ride and the noisy classroom as her reasons. Looking back, she realized that these were justifications she had gathered after the decision.',34,lh=1.5)],pad=40),
  Text('justifications가 가리키는 것은?',38,bold=True),
  Option('1','그만두게 만든 진짜 원인'),Option('2','결정한 뒤에 모은 이유'),Option('3','다른 사람이 대신 댄 핑계'),Option('4','모임을 계속할 이유'),
  Text('지문은 학습용으로 새로 쓴 글이에요. 댓글로 번호를 남겨 보세요.',26,th.soft),Upside('정답 ② after the decision')]]
if __name__=='__main__':
    for f in glob.glob(OUT+'/*.png'): os.remove(f)
    make(th,NO,'추상 개념어 justification',OUT,cover,words,PAGES,HL='#F9C4E4',CHIP='수능 추상 개념어')
    # 4-5 파일명 규칙: 표지·키워드·퀴즈 gl, 책 쪽 tx, 퀴즈 qz
    n=len(PAGES); last=n+1+len(words)
    for p in glob.glob(OUT+'/*att_*.png'):
        k=int(p.rsplit('_',1)[1].split('.')[0])
        kind='tx' if 2<=k<=n+1 else ('qz' if k==last else 'gl')
        os.replace(p,f'{OUT}/{CODE}_{kind}_{k:02d}.png')
    print(sorted(os.listdir(OUT)))
