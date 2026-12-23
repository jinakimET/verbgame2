# 추상 개념어 편 C02 respiratory — C01과 같은 고정 포맷(표지 + 책 3 + 키워드 + 미니 퀴즈)
# 컬러칩 43 Forest Green ≈#1E3628 · Sky Blue ≈#8CCCE8 · Tangerine ≈#E67442
import os,glob
from newfmt import *
th=Theme(base='#1E3628',blobs=['#8CCCE8','#E67442','#2C4F3A'],acc='#E67442',acc_txt='#FFFFFF',soft='#CDE9F5',dim=0.5)
NO='개념어 02'; CODE='C02-RESP'; OUT=f'output/{CODE}'
cover=[Card([Pill('추상 개념어 02 · 기출 문장에서'),
  Gap(20),Head([[('respiratory',True)]],size=104),Gap(6),
  Text('숨은 폐가 쉴까,\n세포가 쉴까?',50,bold=True,lh=1.4),
  Gap(24),Stamp('2026 9월 고1 학평 29번',36),Gap(18),
  Text('오늘 읽을 문장\nOur lungs and respiratory system haven’t caught up.',34,th.soft,lh=1.45)],pad=64)]
PAGES=[
 ("2026년 9월 고1 학평 29번에 이런 문장이 나온다.\n"
  "⟦Our lungs and respiratory system haven’t caught up.⟧\n"
  "respiratory system은 ‘호흡계’다. 그런데 같은 글은 aerobic respiration(유산소 호흡)으로 몸이 에너지를 만든다고 한다.\n"
  "2024년 7월 고3 학평 37번에서는 폐도 없는 흙 속 미생물이 탄소를 respire해 CO2로 돌려보낸다.\n"
  "⟦폐가 없는데 호흡을 한다면, 호흡은 숨쉬기와 같은 말이 아니다.⟧ 그럼 호흡은 무엇일까?",
  "출처: 2026년 9월 고1 학평 29번 · 2024년 7월 고3 학평 37번"),
 ("1780년대 프랑스의 화학자 라부아지에는 수학자 라플라스와 함께 기니피그를 얼음으로 둘러싼 장치에 넣었다. 기니피그의 몸에서 나온 열이 얼음을 녹이면, 녹은 물의 양으로 열을 잴 수 있었다.\n"
  "그들은 같은 양의 이산화탄소가 나올 때, 숯이 탈 때와 기니피그가 숨 쉴 때 나오는 열이 비슷하다는 결론을 냈다. ⟦호흡은 몸 안에서 일어나는 느린 연소라는 것이다.⟧\n"
  "불꽃은 없지만 산소를 써서 무언가를 태우고, 이산화탄소와 열을 내놓는다. 그렇다면 숨은 이 불에 무엇을 해 주는 걸까?",
  "출처: Smithsonian Magazine, Lavoisier가 기니피그로 호흡이 연소임을 보인 실험"),
 ("숨은 그 불에 산소를 대 주는 통로다. 진짜 연소는 세포에서 일어난다. 그래서 respiration은 두 층을 함께 가리킨다.\n"
  "⟦respiratory system = 산소가 드나드는 길⟧\n"
  "⟦cellular respiration = 세포 속 느린 연소⟧\n"
  "29번의 운동 첫 몇 분이 괴로운 까닭도 여기 있다. 호흡계가 산소를 다 대 주지 못해, 몸은 산소 없이 에너지를 내는 무산소 호흡으로 버틴다. 몸이 데워지면 유산소 호흡으로 바뀐다.\n"
  "폐 없는 미생물도 세포 호흡으로 탄소를 태워 CO2를 내놓는다. 그래서 respire한다.",
  "지문 흐름 요약: 2026년 9월 고1 학평 29번 · 2024년 7월 고3 학평 37번")]
words=[[Pill('이 지문의 키워드 · 2026 9월 고1 29번'),Head([[('숨과 세포',False),(' 사이의 단어',True)]]),
  Word('respiration','re-(다시) + spirare(숨 쉬다)','Respiration gives our cells energy.'),
  Word('respiratory system','호흡계 (폐·기도)','Smoke can harm the respiratory system.'),
  Word('aerobic respiration','유산소 호흡','Aerobic respiration needs oxygen.'),
  Word('anaerobic respiration','무산소 호흡','Sprinting relies on anaerobic respiration.'),
  Word('respire','호흡하다, CO2를 내놓다','Soil bacteria respire carbon dioxide.'),
  
  Text('예문은 학습용으로 새로 쓴 문장이에요.',26,th.soft)],
 [Pill('미니 퀴즈 · 읽고 나서'),Head([[('respire',True),('의 뜻은?',False)]],size=80),
  Card([Text('Fallen leaves do not stay on the forest floor forever. Fungi and bacteria break them down for energy, and as they respire, much of the carbon in the leaves returns to the air as CO2.',34,lh=1.5)],pad=40),
  Text('여기서 respire가 뜻하는 것은?',38,bold=True),
  Option('1','폐로 공기를 들이마신다'),Option('2','양분을 분해해 에너지를 얻고 CO2를 내놓는다'),Option('3','탄소를 땅속에 저장한다'),Option('4','햇빛으로 양분을 만든다'),
  Text('지문은 학습용으로 새로 쓴 글이에요. 댓글로 번호를 남겨 보세요.',26,th.soft),Upside('정답 ② break them down for energy')]]
if __name__=='__main__':
    for f in glob.glob(OUT+'/*.png'): os.remove(f)
    make(th,NO,'추상 개념어 respiratory',OUT,cover,words,PAGES,HL='#F8D3BF',CHIP='수능 추상 개념어')
    n=len(PAGES); last=n+1+len(words)
    for p in glob.glob(OUT+'/*att_*.png'):
        k=int(p.rsplit('_',1)[1].split('.')[0])
        kind='tx' if 2<=k<=n+1 else ('qz' if k==last else 'gl')
        os.replace(p,f'{OUT}/{CODE}_{kind}_{k:02d}.png')
    print(sorted(os.listdir(OUT)))
