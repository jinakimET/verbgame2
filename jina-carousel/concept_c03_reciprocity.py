# 추상 개념어 편 C03 reciprocity — C01과 같은 고정 포맷(표지 + 책 3 + 키워드 + 미니 퀴즈)
# 컬러칩 38 Raspberry Pink #BC164D · Pale Pink #FFD0DF · Butter Yellow #FFE164 (배경은 라즈베리를 어둡게)
import os,glob
from newfmt import *
th=Theme(base='#4A0B20',blobs=['#BC164D','#FFE164','#6E1030'],acc='#FFE164',acc_txt='#3A0A1A',soft='#FFD0DF',dim=0.5)
NO='개념어 03'; CODE='C03-RECI'; OUT=f'output/{CODE}'
cover=[Card([Pill('추상 개념어 03 · 기출 문장에서'),
  Gap(20),Head([[('reciprocity',True)]],size=104),Gap(6),
  Text('갚을 수 없는 사람도\n도와줄 수 있을까?',50,bold=True,lh=1.4),
  Gap(24),Stamp('2025 5월 고3 학평 37번',36),Gap(18),
  Text('오늘 읽을 문장\n…because they are least able to reciprocate.',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("2025년 5월 고3 학평 37번에 이런 문장이 나온다.\n"
  "⟦Individuals may be least likely to receive help when they most need it, because they are least able to reciprocate.⟧\n"
  "reciprocate는 ‘보답하다’다. 뜻은 아는데, 왜 가장 필요할 때 도움을 가장 못 받는다는 걸까?\n"
  "장면을 떠올려 보자. 시험 전날 친구가 노트를 빌려주면 다음엔 내가 돕는다. 그런데 그 친구가 오래 아파 아무것도 돌려줄 수 없게 되면? ⟦돌려받을 길이 없는 도움은 셈에서 밀려나기 쉽다.⟧ 우리는 정말 그렇게 셈을 할까?",
  "출처: 2025년 5월 고3 학평 37번"),
 ("1971년 심리학자 데니스 리건은 미술 감상 실험이라며 참가자를 불렀다. 함께 온 사람은 사실 연구진이 심어 둔 조교였다. 잠깐 쉬는 동안 조교는 콜라 두 병을 사 와 하나를 참가자에게 건넸다. 다른 참가자들에게는 아무것도 주지 않았다.\n"
  "실험이 끝날 무렵 조교가 복권을 사 달라고 부탁했다. ⟦콜라를 받은 참가자들은 받지 않은 참가자들보다 복권을 두 배쯤 많이 샀다.⟧ 조교를 좋아하는지보다 받았다는 사실이 더 크게 작용했다.\n"
  "이것이 reciprocity다. 받으면 돌려줘야 할 것 같은 마음이다. 그렇다면 돌려줄 힘이 없는 사람은 늘 손해를 볼까?",
  "출처: Regan, Journal of Experimental Social Psychology 7 (1971)"),
 ("기출은 두 가지 길을 보여 준다. 2023년 3월 고3 학평 21번은 평판을 말한다. 내가 누군가를 도운 일이 알려지면, 그 사람이 아니라 다른 누군가가 나를 돕는다.\n"
  "⟦direct reciprocity: 네가 도우면 내가 갚는다⟧\n"
  "⟦indirect reciprocity: 내가 도우면 남이 돕는다⟧\n"
  "37번은 한 걸음 더 간다. 셈만으로는 가장 필요한 사람을 돕기 어렵다. 그래서 친구 사이의 감정적 유대가 진화해, 아픈 친구를 버리지 않고 돕게 만든다는 것이다. ⟦우정은 셈을 넘어서는 보험이다.⟧",
  "지문 흐름 요약: 2025년 5월 고3 학평 37번 · 2023년 3월 고3 학평 21번")]
words=[[Pill('이 지문의 키워드 · 2025 5월 고3 37번'),Head([[('주고받는',False),(' 마음의 단어',True)]]),
  Word('reciprocity','주고받음, 호혜','Reciprocity keeps friendships going.'),
  Word('reciprocate','보답하다, 되갚다','She reciprocated his kindness.'),
  Word('reciprocal altruism','호혜적 이타주의','Reciprocal altruism expects a return.'),
  Word('indirect reciprocity','간접 호혜 (평판으로 돌아옴)','Indirect reciprocity works through reputation.'),
  Word('credit risk','갚지 못할 위험','The bank saw him as a credit risk.'),
  Text('예문은 학습용으로 새로 쓴 문장이에요.',26,th.soft)],
 [Pill('미니 퀴즈 · 읽고 나서'),Head([[('누가',False),(' 갚았을까?',True)]],size=80),
  Card([Text('Jun always shared his notes with classmates. When he broke his arm, the friends he had helped were away, but Mira, who had only heard about his kindness, carried his bag every day.',34,lh=1.5)],pad=40),
  Text('Mira의 행동에 가장 가까운 것은?',38,bold=True),
  Option('1','direct reciprocity'),Option('2','indirect reciprocity'),Option('3','credit risk'),Option('4','banker’s paradox'),
  Text('지문은 학습용으로 새로 쓴 글이에요. 댓글로 번호를 남겨 보세요.',26,th.soft),Upside('정답 ② only heard about his kindness')]]
if __name__=='__main__':
    for f in glob.glob(OUT+'/*.png'): os.remove(f)
    make(th,NO,'추상 개념어 reciprocity',OUT,cover,words,PAGES,HL='#FFF0A8',CHIP='수능 추상 개념어')
    n=len(PAGES); last=n+1+len(words)
    for p in glob.glob(OUT+'/*att_*.png'):
        k=int(p.rsplit('_',1)[1].split('.')[0])
        kind='tx' if 2<=k<=n+1 else ('qz' if k==last else 'gl')
        os.replace(p,f'{OUT}/{CODE}_{kind}_{k:02d}.png')
    print(sorted(os.listdir(OUT)))
