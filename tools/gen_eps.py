# EP.003~010 데이터 생성: python3 tools/gen_eps.py  (이후 node tools/build.js episodes/epNNN/ep.json)
import json, os
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    la,lb=sorted((lum(a),lum(b)),reverse=True); return (la+.05)/(lb+.05)
# (answer option, wrong1, wrong2) option=(v,m,ex_en,ko) ; answer option uses (v,m,ko)
def Q(sit,gloss,en,pos,key,exen,exko,ans,w1,w2):
    opts=[{"v":w[0],"m":w[1],"ex":w[2],"ko":w[3]} for w in (w1,w2)]
    opts.insert(pos,{"v":ans[0],"m":ans[1],"ko":exko})
    return {"sit":sit,"gloss":gloss,"en":en,"ans":pos,"key":key,"opts":opts,"ex":[exen,exko]}
E=[]
E.append(("003","참고 견디고 이겨내기","참고, 견디고,<br><em>이겨내는</em> 말은?",
 {"bg":"#121212","accent":"#FE5105","paper":"#FDF9EA"},[
 Q("이 소음, 더는<br>못 참겠어!","싫은 상황을 계속 견뎌야 할 때","I can't <u></u> this<br>noise anymore.",0,"puts up with",
   "I don't know how she puts up with him.","그녀가 그를 어떻게 참아주는지 모르겠어.",
   ("put up with","~을 참다, 견디다"),("hold back","(감정·눈물을) 참다","She couldn't hold back her tears.","그녀는 눈물을 참을 수 없었어."),("give in","굴복하다, 마지못해 동의하다","He finally gave in after hours of arguing.","몇 시간 언쟁 끝에 그는 결국 굴복했어.")),
 Q("수술 잘 됐어,<br>곧 회복하실 거야.","큰 병·위기를 이겨내고 회복할 때","The doctor says<br>she'll <u></u>.",1,"pulled through",
   "He pulled through after a long illness.","그는 오랜 투병 끝에 회복했어.",
   ("pull through","(중병·위기를) 이겨내다"),("pull over","(차를) 길가에 세우다","The officer signaled the driver to pull over.","경찰관이 운전자에게 차를 세우라고 신호했어."),("pull off","(어려운 일을) 해내다","Nobody thought we could do it, but we pulled it off.","아무도 해낼 거라 생각 못 했는데 우리가 해냈어.")),
 Q("화나도 속으로만<br>꾹꾹 누르지 마.","감정을 억누르고 쌓아둘 때","Don't <u></u> your<br>feelings like that.",2,"bottle up",
   "It's not healthy to bottle up your anger.","화를 속으로 꾹꾹 누르는 건 건강에 안 좋아.",
   ("bottle up","(감정을) 속으로 억누르다"),("chill out","긴장을 풀다, 진정하다","Let's just order pizza and chill out tonight.","오늘 밤엔 피자 시켜 먹고 그냥 쉬자."),("freak out","기겁하다, 패닉에 빠지다","Don't freak out, it's just a spider.","기겁하지 마, 그냥 거미야."))]))
E.append(("004","만남과 약속","사람을 만나고<br><em>약속</em> 잡는 말은?",
 {"bg":"#4A388E","accent":"#FFBF48","paper":"#CDC6E4"},[
 Q("쇼핑몰에서 옛 친구를<br>우연히 마주쳤어!","예상 못 하게 사람을 만났을 때","I <u></u> an old<br>friend at the mall.",0,"ran into",
   "I ran into my old teacher on the subway.","지하철에서 옛 선생님을 우연히 마주쳤어.",
   ("run into","우연히 마주치다"),("get together","(모여서) 만나다","Let's get together this weekend.","이번 주말에 만나자."),("hang out","어울려 놀다","We usually hang out at my place.","우리는 보통 우리 집에서 놀아.")),
 Q("오랜만이다!<br>밀린 얘기 하자.","오랜만에 만나 근황을 나눌 때","Let's grab coffee<br>and <u></u>.",1,"catch up",
   "Let's catch up over lunch sometime.","언제 점심 먹으면서 밀린 얘기 하자.",
   ("catch up","밀린 근황을 나누다"),("keep up with","~을 따라가다, 뒤처지지 않다","It's hard to keep up with new trends.","새로운 트렌드를 따라가기 어려워."),("make up","화해하다 / 지어내다","They argued, but they made up quickly.","그들은 다퉜지만 금방 화해했어.")),
 Q("미안, 너무 피곤해서<br>오늘 약속은 빠질게.","약속을 갑자기 빠질 때","Sorry to <u></u> you<br>guys, but I'm tired.",2,"bailed on",
   "He bailed on our plans at the last minute.","그는 막판에 우리 약속을 펑크 냈어.",
   ("bail on","(약속에서) 쏙 빠지다"),("tag along","슬쩍 따라가다","Mind if I tag along to the grocery store?","나 슈퍼 가는 데 따라가도 돼?"),("hit up","가볍게 연락하다","Hit me up when you're free this weekend!","이번 주말에 시간 되면 연락해!"))]))
E.append(("005","일이 되고 안 되고","일이 <em>풀리고</em><br>안 풀릴 때 말은?",
 {"bg":"#3A0F34","accent":"#C9A0A7","paper":"#F3E6E8"},[
 Q("여행 계획이 막판에<br>무산됐어.","계획·거래가 수포로 돌아갔을 때","Our plans <u></u><br>at the last minute.",2,"fell through",
   "The deal fell through at the last minute.","그 거래는 막판에 무산됐어.",
   ("fall through","무산되다, 수포로 돌아가다"),("fall behind","(진도·일정에서) 뒤처지다","If you miss class, you'll fall behind.","수업에 빠지면 진도가 뒤처질 거야."),("fall apart","산산조각 나다, 무너지다","My old sneakers are falling apart.","내 낡은 운동화가 너덜너덜해지고 있어.")),
 Q("아무도 못 할 거라 했는데<br>그녀가 해냈어!","어려운 일을 결국 해냈을 때","Nobody thought she<br>could <u></u> the party.",0,"pulled off",
   "He pulled off an amazing comeback.","그는 놀라운 역전극을 해냈어.",
   ("pull off","(어려운 일을) 해내다"),("take off","이륙하다 / (옷을) 벗다","The plane took off on time.","비행기는 정시에 이륙했어."),("show off","잘난 척하다, 뽐내다","Stop showing off your new watch!","새 시계 좀 그만 뽐내!")),
 Q("네 노력은 언젠가<br>꼭 결실을 맺을 거야.","노력이 좋은 결과로 돌아올 때","All your hard work<br>will <u></u> someday.",1,"paid off",
   "Her patience finally paid off.","그녀의 인내가 마침내 결실을 맺었어.",
   ("pay off","결실을 맺다 / 빚을 다 갚다"),("pay back","(돈을) 갚다","I'll pay you back next Friday.","다음 주 금요일에 돈 갚을게."),("save up","돈을 모으다, 저축하다","I'm saving up for a trip to Europe.","유럽 여행 가려고 돈 모으고 있어."))]))
E.append(("006","시작과 마무리","일을 <em>시작</em>하고<br>마무리하는 말은?",
 {"bg":"#0B0B0B","accent":"#FF2DA8","paper":"#D4FF3F"},[
 Q("시간이 얼마 없네요,<br>여기서 마무리합시다.","회의·일을 끝맺을 때","We're out of time,<br>so let's <u></u> here.",1,"wrap up",
   "Let's wrap up the project by Friday.","금요일까지 프로젝트를 마무리하자.",
   ("wrap up","마무리하다"),("kick off","(회의·프로젝트를) 시작하다","Let's kick off the meeting by reviewing Q3 numbers.","3분기 수치 검토로 회의를 시작합시다."),("set up","설치하다 / 설립하다","Can you help me set up the projector?","프로젝터 설치하는 것 좀 도와줄래?")),
 Q("자, 이제 본론으로<br>들어가 봅시다.","본격적으로 일에 착수할 때","Let's <u></u><br>business.",2,"get down to",
   "Let's get down to the details.","세부 사항부터 본격적으로 시작해 보자.",
   ("get down to","본론으로 들어가다, 본격 착수하다"),("get around to","(미루던 일을) 마침내 할 시간을 내다","I finally got around to replying to your email.","드디어 네 이메일에 답장할 시간을 냈어."),("come down with","(가벼운 병에) 걸리다","I think I'm coming down with a cold.","나 감기 걸리려나 봐.")),
 Q("대비책 좀<br>생각해 내야 해요.","아이디어·해결책을 떠올릴 때","We need to <u></u><br>a backup plan.",0,"came up with",
   "She came up with a brilliant idea.","그녀가 기발한 아이디어를 떠올렸어.",
   ("come up with","(아이디어·해결책을) 떠올리다"),("come across","우연히 발견하다","I came across an old photo while cleaning.","청소하다가 오래된 사진을 우연히 발견했어."),("come over","(집에) 놀러 오다","Why don't you come over for dinner?","저녁 먹으러 우리 집에 놀러 올래?"))]))
E.append(("007","줄이고 없애고 아끼기","줄이고 <em>없애고</em><br>아껴두는 말은?",
 {"bg":"#1F3B2E","accent":"#CBB3E8","paper":"#E8DCC6"},[
 Q("플라스틱 쓰는 걸<br>좀 줄여야 해.","양·횟수를 줄일 때","We should <u></u><br>plastic bags.",0,"cut down on",
   "I'm trying to cut down on sugar.","설탕 섭취를 줄이려고 노력 중이야.",
   ("cut down on","~의 양·횟수를 줄이다"),("brush up on","(녹슨 실력을) 다시 닦다","I need to brush up on my Spanish.","스페인어 실력을 다시 닦아야 해."),("read up on","자료를 찾아 읽고 공부하다","I should read up on the company before the interview.","면접 전에 그 회사에 대해 읽고 공부해 둬야겠어.")),
 Q("프린터 용지가<br>다 떨어졌어.","재고가 바닥났을 때","We've <u></u><br>printer paper.",1,"ran out of",
   "We ran out of milk this morning.","오늘 아침에 우유가 다 떨어졌어.",
   ("run out of","~이 다 떨어지다, 바닥나다"),("get rid of","~을 없애다, 치우다","We need to get rid of this old sofa.","이 낡은 소파를 치워야 해."),("do away with","~을 폐지하다, 없애다","Many companies have done away with dress codes.","많은 회사가 복장 규정을 없앴어.")),
 Q("하루 30분은 독서용으로<br>따로 떼어 둬.","시간·돈을 따로 챙겨둘 때","Try to <u></u> 30 minutes<br>a day for reading.",2,"set aside",
   "I set aside some money every month.","나는 매달 돈을 조금씩 따로 떼어 둬.",
   ("set aside","(시간·돈을) 따로 떼어두다"),("set off","출발하다 / (경보를) 울리다","We set off early to avoid morning traffic.","아침 교통체증을 피하려고 일찍 출발했어."),("set back","지연시키다 / (비용이) 들게 하다","The repair set me back $500.","수리비로 500달러가 깨졌어."))]))
E.append(("008","비즈니스 소통","회사에서 쓰는<br><em>소통</em> 구동사는?",
 {"bg":"#250104","accent":"#CDF73D","paper":"#FBE9E4"},[
 Q("확인해 보고<br>다시 연락드릴게요.","나중에 다시 연락하겠다고 할 때","Let me check and<br><u></u> you.",1,"get back to",
   "I'll get back to you by tomorrow.","내일까지 다시 연락드릴게요.",
   ("get back to","나중에 다시 연락하다"),("back out of","(약속·거래에서) 발을 빼다","They backed out of the deal at the last minute.","그들은 막판에 그 거래에서 발을 뺐어."),("hold onto","꽉 잡다, 간직하다","Hold onto your receipt for a refund.","환불받으려면 영수증 잘 간직해.")),
 Q("어제 보낸 메일 건으로<br>다시 확인차 전화드렸어요.","보낸 건에 대해 후속 조치를 취할 때","I'm calling to <u></u><br>my email from yesterday.",2,"following up on",
   "I'm following up on the invoice I sent.","보낸 청구서 관련해서 다시 확인차 연락드려요.",
   ("follow up on","~에 대해 후속 조치를 취하다"),("sign off on","~을 최종 승인하다","The director hasn't signed off on the budget yet.","이사님이 아직 예산을 최종 승인하지 않았어."),("step down","(직위에서) 물러나다","The CEO announced he will step down next month.","CEO가 다음 달 사임한다고 발표했어.")),
 Q("우리 전략의 핵심 요점을<br>설명해 드리겠습니다.","계획·아이디어를 자세히 설명할 때","Let me <u></u> the main<br>points of our strategy.",0,"lay out",
   "Let me lay out the plan step by step.","계획을 단계별로 상세히 설명해 드릴게요.",
   ("lay out","배치하다 / (계획을) 상세히 설명하다"),("lay off","(직원을) 정리해고하다","The company had to lay off 200 workers.","회사는 직원 200명을 정리해고해야 했어."),("hand over","(업무·권한을) 인계하다","I'll hand over all the files before my last day.","마지막 근무일 전에 파일을 전부 인계할게요."))]))
E.append(("009","감정과 구어체 슬랭","원어민이 <em>감정</em>을<br>말하는 방식은?",
 {"bg":"#111217","accent":"#EF233C","paper":"#DFE5EB"},[
 Q("엄마가 이 난장판 보면<br>뚜껑 열릴 거야.","분노가 폭발해 버럭 화낼 때","My mom will <u></u><br>when she sees this mess.",0,"flipped out",
   "He flipped out when he saw the bill.","그는 청구서를 보고 뚜껑이 열렸어.",
   ("flip out","뚜껑 열리다, 버럭 화내다"),("zone out","멍때리다","Sorry, I totally zoned out.","미안, 내가 완전 멍때렸어."),("pig out","엄청나게 먹다, 폭식하다","We pigged out on tacos and ice cream last night.","어젯밤에 타코랑 아이스크림을 엄청 먹어 댔어.")),
 Q("기겁하지 마,<br>차 찌그러진 건 이미 고쳤어.","놀라서 패닉에 빠질 때","Don't <u></u>, I already<br>fixed the dent.",1,"freak out",
   "Don't freak out, it's just a spider.","기겁하지 마, 그냥 거미야.",
   ("freak out","기겁하다, 패닉에 빠지다"),("doze off","깜빡 졸다","I dozed off during the boring lecture.","지루한 강의 중에 깜빡 졸았어."),("rip off","바가지를 씌우다","That tourist trap totally ripped us off.","그 관광지 식당이 우리한테 완전 바가지를 씌웠어.")),
 Q("연설 준비를 못 해서<br>그냥 즉흥으로 할래.","준비 없이 즉흥으로 해낼 때","I didn't prepare a speech,<br>so I'll just <u></u>.",2,"wing it",
   "I didn't study, so I'll just wing it.","공부를 안 해서 그냥 즉흥으로 해볼래.",
   ("wing it","준비 없이 즉흥으로 해내다"),("butt in","(대화에) 함부로 끼어들다","Stop butting in—this doesn't concern you.","끼어들지 마, 너랑 상관없는 일이야."),("lash out","화풀이하다, 쏘아붙이다","He was stressed and lashed out at his coworkers.","그는 스트레스를 받아서 동료들에게 화풀이했어."))]))
E.append(("010","여행·쇼핑·돈","여행·쇼핑·돈<br><em>생활 구동사</em>는?",
 {"bg":"#6D0317","accent":"#F4EB06","paper":"#FFE6EC"},[
 Q("도쿄에서 하룻밤<br>경유할 거야.","여행 중 잠시 들러 경유할 때","We're <u></u> in Tokyo<br>on our way to LA.",0,"stopping over",
   "We're stopping over in Dubai for a night.","우리는 두바이에 하룻밤 경유해.",
   ("stop over","(여행 중) 잠시 들르다, 경유하다"),("get in","(기차·비행기가) 도착하다","What time does your flight get in?","네 비행기 몇 시에 도착해?"),("pull up","(차가) 멈춰 서다","A taxi pulled up in front of the hotel.","택시 한 대가 호텔 앞에 멈춰 섰어.")),
 Q("차 사기 전에는<br>여러 곳 비교해 봐야 해.","여러 가게를 돌며 가격을 비교할 때","It's smart to <u></u><br>before buying a car.",1,"shop around",
   "You should shop around for the best price.","가장 좋은 가격을 찾으려면 여러 곳을 둘러봐야 해.",
   ("shop around","여러 곳을 둘러보며 가격을 비교하다"),("try on","(옷·신발을) 입어보다","Can I try this jacket on?","이 재킷 입어 봐도 돼요?"),("sell out","매진되다","Concert tickets sold out in five minutes.","콘서트 표가 5분 만에 매진됐어.")),
 Q("다 같이 돈을 모아서<br>사라 선물을 샀어.","돈을 조금씩 보탤 때","Everyone <u></u> to buy<br>a gift for Sarah.",2,"chipped in",
   "We all chipped in for the party.","우리 모두 파티 비용을 조금씩 보탰어.",
   ("chip in","돈을 조금씩 보태다"),("run up","(청구서·빚을) 쌓다","He ran up a huge credit card bill last month.","그는 지난달에 신용카드 요금을 엄청 쌓았어."),("work off","(칼로리·스트레스를) 운동으로 풀다","I went for a run to work off that huge burger.","그 큰 버거를 빼려고 달리기하러 갔어."))]))
for no,theme,title,pal,qs in E:
    p={**pal,"ink":pal["bg"]}
    chk=(cr(p["accent"],p["bg"]),cr(p["paper"],p["bg"]),cr("#FFFFFF",p["bg"]))
    print(no,"accent/bg %.1f paper/bg %.1f white/bg %.1f"%chk)
    d={"no":no,"theme":theme,"coverTitle":title,"coverSub":"구동사 3택 퀴즈 · 3문제","palette":p,"q":qs}
    os.makedirs(f"episodes/ep{no}",exist_ok=True)
    json.dump(d,open(f"episodes/ep{no}/ep.json","w"),ensure_ascii=False,indent=1)
