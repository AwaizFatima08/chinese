"""Korean grammar, levels 5 and 6 (TOPIK II, upper). See grammar_lib.py.

These patterns belong to formal, written and professional Korean, so the examples
mix the polite 해요 style with the formal 합니다 style and plain written forms."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "g5-01", 5, "-(으)ㅁ에 따라 and -에 따르면: according to",
        "verb/adjective + (으)ㅁ에 따라 (as… changes) · noun + 에 따라 (depending on) · noun + 에 따르면 (according to)",
        "-(으)ㅁ에 따라 shows a result that follows a change: 기온이 오름에 따라 (as the temperature "
        "rises). 에 따라 after a noun means 'depending on': 나이에 따라 다르다. 에 따르면 quotes a source: "
        "뉴스에 따르면 (according to the news).",
        [("기술이 발전함에 따라 생활이 편리해졌어요.", "As technology has developed, life has become convenient."),
         ("가격은 지역에 따라 달라요.", "Prices differ depending on the region."),
         ("보도에 따르면 내일 폭설이 온다고 합니다.", "According to reports, heavy snow is coming tomorrow.")],
        [mc("'As the population increases (증가하다)'", "인구가 증가함에 따라", "인구가 증가하기에 따라", "인구가 증가는 따라"),
         mc("'According to the survey (조사)'", "조사에 따르면", "조사에 따라서면", "조사가 따르면"),
         order("The results differ depending on the method.", "방법에 따라 결과가 달라요.")],
    ),
    point(
        "g5-02", 5, "-(으)로 인해 and -(으)로 말미암아: due to",
        "noun + (으)로 인해(서) (due to, caused by) · noun + (으)로 말미암아 (literary)",
        "These formal expressions name a cause, usually of a problem: 폭우로 인해 도로가 막혔습니다 "
        "(roads were blocked due to heavy rain). 말미암아 is more literary. Before a noun the form "
        "is (으)로 인한: 사고로 인한 피해 (damage caused by the accident).",
        [("태풍으로 인해 비행기가 취소되었습니다.", "Flights were cancelled due to the typhoon."),
         ("경제 위기로 말미암아 많은 회사가 문을 닫았다.", "Many companies closed owing to the economic crisis."),
         ("스트레스로 인한 질병이 늘고 있어요.", "Illnesses caused by stress are increasing.")],
        [mc("'Due to the accident (사고)'", "사고로 인해", "사고에 인해", "사고를 인해"),
         mc("'Damage caused by the fire (화재)', before a noun:", "화재로 인한 피해", "화재로 인해 피해", "화재 인한 피해"),
         order("Classes were cancelled due to the snow.", "눈으로 인해 수업이 취소되었어요.")],
    ),
    point(
        "g5-03", 5, "-건대 and -(으)ㄴ바: formal framing of a statement",
        "verb of thinking/saying + 건대 (I think/believe that…) · stem + (으)ㄴ바 (as was… / as it is…)",
        "These appear in speeches, essays and formal letters. 생각하건대 / 바라건대 introduce an "
        "opinion or a wish with weight: 바라건대 모두 건강하시기를 (I hope you all stay healthy). "
        "-(으)ㄴ바 connects a known fact to what follows: 앞서 말씀드린바 (as I said earlier).",
        [("바라건대 모두 안전하게 돌아오시기를 바랍니다.", "I hope everyone returns safely."),
         ("제가 생각하건대 이 계획은 무리입니다.", "In my view, this plan is unrealistic."),
         ("앞서 설명한바 이 제도는 내년에 시행됩니다.", "As explained earlier, this system takes effect next year.")],
        [mc("Which is a natural formal opening of an opinion?", "생각하건대 이 방법이 낫습니다.", "생각하는데 건대 이 방법이 낫습니다.", "생각하건대요 이 방법이 낫습니다."),
         mc("'As was decided (결정하다) at the meeting'", "회의에서 결정된바", "회의에서 결정하건대", "회의에서 결정는바"),
         order("I hope that you will succeed.", "바라건대 성공하시기를 바랍니다.")],
    ),
    point(
        "g5-04", 5, "-(으)ㄹ지라도 and -더라도: even if",
        "stem + (으)ㄹ지라도 (even if, formal) · stem + 더라도 (even if, even though)",
        "Both concede a condition that will not change the outcome: 비가 오더라도 갈 거예요 (even if "
        "it rains I'll go). -(으)ㄹ지라도 is more formal and emphatic, often with 아무리: 아무리 힘들지라도 "
        "포기하지 않겠습니다.",
        [("아무리 바쁘더라도 운동은 해야 해요.", "Even if you're busy, you should exercise."),
         ("실패할지라도 도전하겠습니다.", "Even if I fail, I will take the challenge."),
         ("비싸더라도 품질이 좋은 것을 사세요.", "Even if it's expensive, buy the one with good quality.")],
        [mc("'Even if it is hard (어렵다), formal'", "어려울지라도", "어렵을지라도", "어려우지라도"),
         mc("'Even if you don't like (싫다) it'", "싫더라도", "싫어더라도", "싫을더라도"),
         order("Even if it rains, we will leave.", "비가 오더라도 출발할 거예요.")],
    ),
    point(
        "g5-05", 5, "-기 마련이다 and -는 법이다: it is only natural",
        "stem + 기 마련이다 (is bound to) · verb + 는 법이다 · adjective + (으)ㄴ 법이다 (that's how it is)",
        "These state a general truth or something that naturally follows: 노력하면 성공하기 마련이다 "
        "(if you work hard you are bound to succeed), 급하면 실수하는 법이에요 (when you hurry, you "
        "naturally make mistakes). They give advice a proverb-like tone.",
        [("시간이 지나면 잊히기 마련이에요.", "With time, things are bound to be forgotten."),
         ("급하게 먹으면 체하는 법이에요.", "If you eat in a hurry, you naturally get indigestion."),
         ("노력하는 사람은 결국 성공하기 마련입니다.", "A person who works hard is bound to succeed in the end.")],
        [mc("'Prices are bound to rise (오르다).'", "물가는 오르기 마련이에요.", "물가는 오른 마련이에요.", "물가는 오르는 마련이에요."),
         mc("'Children naturally grow (크다).'", "아이들은 크는 법이에요.", "아이들은 큰 법이에요.", "아이들은 크기 법이에요."),
         order("Everyone makes mistakes; that's how it is.", "누구나 실수하기 마련이에요.")],
    ),
    point(
        "g5-06", 5, "-(으)ㄹ 리가 없다 and -(으)ㄹ 만하다: no way, worth doing",
        "stem + (으)ㄹ 리가 없다 (there's no way that…) · stem + (으)ㄹ 만하다 (worth doing, acceptable)",
        "-(으)ㄹ 리가 없어요 rejects a possibility: 그 사람이 거짓말할 리가 없어요 (there's no way he lied). "
        "-(으)ㄹ 만하다 says something is worth doing or good enough: 이 책은 읽을 만해요 (this book is "
        "worth reading), 먹을 만해요 (it's edible / decent).",
        [("민수가 약속을 잊을 리가 없어요.", "There's no way Minsu forgot the appointment."),
         ("이 영화는 한번 볼 만해요.", "This movie is worth seeing once."),
         ("이 가격이면 살 만해요.", "At this price it's worth buying.")],
        [mc("'There's no way it's true (사실이다).'", "사실일 리가 없어요.", "사실이 리가 없어요.", "사실인 리가 없어요."),
         mc("'The food is worth eating / decent.'", "음식이 먹을 만해요.", "음식이 먹는 만해요.", "음식이 먹을 리가 있어요."),
         order("There's no way he is at home now.", "지금 집에 있을 리가 없어요.")],
    ),
    point(
        "g5-07", 5, "-다시피: as you know, almost",
        "verb of knowing/seeing + 다시피 (as you know/see) · verb + 다시피 하다 (practically, almost)",
        "아시다시피 / 보시다시피 bring in shared knowledge: 아시다시피 내일은 공휴일입니다 (as you know, "
        "tomorrow is a holiday). With 하다 it means 'practically': 매일 야근하다시피 해요 (I practically "
        "work late every day).",
        [("아시다시피 회의는 세 시에 시작합니다.", "As you know, the meeting starts at three."),
         ("보시다시피 매출이 크게 늘었습니다.", "As you can see, sales have grown a lot."),
         ("요즘 회사에서 살다시피 해요.", "These days I practically live at the office.")],
        [mc("'As you know (알다, honorific)'", "아시다시피", "알다시피요", "아시는다시피"),
         mc("'I practically didn't sleep (못 자다).'", "못 자다시피 했어요.", "못 자는다시피 했어요.", "못 잔다시피 했어요."),
         order("As you can see, the room is small.", "보시다시피 방이 작습니다.")],
    ),
    point(
        "g5-08", 5, "-(으)ㄴ/는 데다가: on top of that",
        "verb + 는 데다가 · adjective + (으)ㄴ 데다가 · noun + 인 데다가 (in addition to)",
        "데다가 piles one fact on another of the same kind: 비가 오는 데다가 바람까지 불어요 (it's raining, "
        "and on top of that the wind is blowing). The second clause often has 까지 or 도 for 'even'.",
        [("이 집은 넓은 데다가 교통도 편리해요.", "This house is spacious, and on top of that transport is convenient."),
         ("감기에 걸린 데다가 열까지 나요.", "I caught a cold, and on top of that I have a fever."),
         ("그는 학생인 데다가 아르바이트도 해요.", "He is a student, and besides that he works part-time.")],
        [mc("'It's cheap (싸다), and on top of that it's good.'", "싼 데다가 좋아요.", "싸는 데다가 좋아요.", "싸 데다가 좋아요."),
         mc("'It snowed (오다, past), and on top of that it was cold.'", "눈이 온 데다가 추웠어요.", "눈이 오는 데다가 추웠어요.", "눈이 올 데다가 추웠어요."),
         order("He is kind, and on top of that he is funny.", "친절한 데다가 재미있어요.")],
    ),
    point(
        "g5-09", 5, "-(으)ㄹ 따름이다 and -(으)ㄹ 뿐이다: nothing but",
        "stem + (으)ㄹ 뿐이다 (only, merely) · stem + (으)ㄹ 따름이다 (formal: merely, I can only)",
        "Both limit a statement to one thing: 저는 최선을 다할 뿐입니다 (I will simply do my best). "
        "-(으)ㄹ 따름이다 is formal and humble, common in speeches and apologies: 죄송할 따름입니다 "
        "(I can only apologise).",
        [("저는 사실을 말했을 뿐이에요.", "I merely told the truth."),
         ("도와드리지 못해 죄송할 따름입니다.", "I can only apologise for not being able to help."),
         ("결과를 기다릴 뿐입니다.", "There is nothing to do but wait for the result.")],
        [mc("'I only did (하다) my job.' (past)", "제 일을 했을 뿐이에요.", "제 일을 할 뿐이에요.", "제 일을 하는 뿐이에요."),
         mc("Formal 'I am simply grateful (감사하다).'", "감사할 따름입니다.", "감사한 따름입니다.", "감사하는 따름입니다."),
         order("I am only telling you what I heard.", "들은 것을 말할 뿐이에요.")],
    ),
    point(
        "g5-10", 5, "-고자 and -(으)려면: in order to, if you intend to",
        "verb stem + 고자 (하다) (in order to, formal) · verb stem + (으)려면 (if you want to)",
        "-고자 is the formal counterpart of -(으)려고: 문제를 해결하고자 회의를 열었습니다 (we held a meeting "
        "to solve the problem). -(으)려면 states a goal and what it requires: 한국어를 잘하려면 매일 "
        "연습해야 해요 (if you want to be good at Korean, you must practise every day).",
        [("고객의 의견을 듣고자 설문 조사를 했습니다.", "We ran a survey in order to hear customers' opinions."),
         ("건강해지려면 운동을 하세요.", "If you want to get healthy, exercise."),
         ("시험에 합격하려면 계획이 필요해요.", "If you want to pass the exam, you need a plan.")],
        [mc("'In order to improve (개선하다) the service' (formal)", "서비스를 개선하고자", "서비스를 개선하려면", "서비스를 개선하고서"),
         mc("'If you want to go (가다) to Busan'", "부산에 가려면", "부산에 가고자", "부산에 갈려면"),
         order("If you want to learn quickly, read a lot.", "빨리 배우려면 많이 읽으세요.")],
    ),
    # ---- level 6
    point(
        "g6-01", 6, "-되: granting one thing, limiting another",
        "verb stem + 되 (you may…, but / although…, yet)",
        "-되 allows or admits something and then sets a condition or contrast, in a formal, written "
        "tone: 사용하되 조심하십시오 (you may use it, but be careful). It attaches directly to the stem "
        "and is common in rules and instructions.",
        [("자유롭게 발언하되 다른 사람을 존중하십시오.", "Speak freely, but respect others."),
         ("약은 복용하되 하루 두 번을 넘기지 마세요.", "Take the medicine, but do not exceed twice a day."),
         ("노력은 하되 결과에 집착하지 않겠습니다.", "I will make the effort, yet not cling to the result.")],
        [mc("'You may take photos (찍다), but no flash.'", "사진은 찍되 플래시는 사용하지 마세요.", "사진은 찍으되 플래시는 사용하지 마세요.", "사진은 찍는되 플래시는 사용하지 마세요."),
         mc("Which tone does -되 belong to?", "Formal rules and instructions", "Casual chat between friends", "Baby talk"),
         order("Drink, but do not drink too much.", "마시되 너무 많이 마시지 마세요.")],
    ),
    point(
        "g6-02", 6, "-(으)ㄹ망정: even though (admitting a weakness)",
        "stem + (으)ㄹ망정 (though… may be the case, nevertheless)",
        "-(으)ㄹ망정 admits a shortcoming and then asserts something stronger: 가난할망정 남의 것을 "
        "탐내지 않는다 (poor though I may be, I don't covet others' things). It is literary and "
        "carries a tone of pride or resolve.",
        [("비록 작은 회사일망정 직원들은 자부심이 큽니다.", "Though it may be a small company, the staff take great pride in it."),
         ("굶을망정 거짓말은 하지 않겠다.", "I would rather starve than lie."),
         ("시간이 걸릴망정 포기하지는 않을 겁니다.", "Even if it takes time, I will not give up.")],
        [mc("'Though I may be young (어리다)'", "어릴망정", "어리는망정", "어린망정"),
         mc("Which best captures the mood of -(으)ㄹ망정?", "Admitting a weakness, then asserting resolve", "Asking politely for permission", "Reporting what someone said"),
         order("Even if I lose, I will play fairly.", "질망정 정정당당하게 하겠습니다.")],
    ),
    point(
        "g6-03", 6, "-거니와 and -(으)ㄹ뿐더러: not only that, moreover",
        "stem + 거니와 (…and what's more) · stem + (으)ㄹ뿐더러 (not only… but also)",
        "Both add a further, often stronger, point in formal writing. -거니와 acknowledges the first "
        "point and moves on: 값도 싸거니와 품질도 좋다. -(으)ㄹ뿐더러 is a tighter form of -(으)ㄹ 뿐만 아니라: "
        "그 선수는 빠를뿐더러 힘도 세다.",
        [("이 제품은 디자인이 좋거니와 가격도 합리적이다.", "This product has a good design, and moreover the price is reasonable."),
         ("그는 성실할뿐더러 능력도 뛰어나다.", "He is not only diligent but also very capable."),
         ("날씨도 춥거니와 바람까지 거세다.", "The weather is cold, and what's more the wind is fierce.")],
        [mc("'Not only is it far (멀다), it is also dangerous.'", "멀뿐더러 위험하다.", "멀을뿐더러 위험하다.", "먼뿐더러 위험하다."),
         mc("'The food is tasty (맛있다), and moreover…'", "음식이 맛있거니와", "음식이 맛있는거니와", "음식이 맛있을거니와"),
         order("He is smart, and moreover he is humble.", "그는 똑똑하거니와 겸손하다.")],
    ),
    point(
        "g6-04", 6, "-느니: rather than",
        "verb stem + 느니 (차라리) … (rather than A, B)",
        "-느니 rejects one option in favour of another: 기다리느니 차라리 걸어가겠다 (rather than wait, "
        "I'd walk). 차라리 (rather) often follows. Only verbs take -느니; the alternative is usually "
        "stated with a verb of will (-겠다, -(으)ㄹ 것이다).",
        [("그 사람에게 부탁하느니 제가 직접 하겠어요.", "Rather than ask that person, I'll do it myself."),
         ("굶느니 차라리 라면이라도 먹겠다.", "Rather than go hungry, I'd at least eat instant noodles."),
         ("거짓말을 하느니 침묵하는 편이 낫다.", "It is better to stay silent than to lie.")],
        [mc("'Rather than buy (사다) it, I'll borrow it.'", "사느니 빌리겠어요.", "사니 빌리겠어요.", "산느니 빌리겠어요."),
         mc("Which word often follows -느니?", "차라리", "비록", "아마"),
         order("Rather than take the bus, I'll walk.", "버스를 타느니 걸어가겠어요.")],
    ),
    point(
        "g6-05", 6, "-(으)ㄹ 바에야: if it comes to that",
        "verb stem + (으)ㄹ 바에야 (차라리) … (if you are going to A anyway, then better B)",
        "-(으)ㄹ 바에야 says that since the first option is poor, a drastic alternative is better: "
        "대충 할 바에야 안 하는 게 낫다 (if you're going to do it carelessly, you'd better not do it). "
        "It is stronger and more emotional than -느니.",
        [("포기할 바에야 처음부터 시작하지 말았어야 했다.", "If you were going to give up, you should not have started."),
         ("이렇게 살 바에야 차라리 고향으로 돌아가겠다.", "If this is how I'm to live, I'd rather go back to my hometown."),
         ("싸구려를 살 바에야 돈을 더 모으는 게 낫다.", "Rather than buy something cheap, it's better to save more.")],
        [mc("'If I'm going to be late (늦다) anyway'", "늦을 바에야", "늦는 바에야", "늦 바에야"),
         mc("Compared with -느니, -(으)ㄹ 바에야 is:", "stronger and more emotional", "more casual and friendly", "used only for questions"),
         order("If you're going to lie, you'd better say nothing.", "거짓말을 할 바에야 아무 말도 하지 마세요.")],
    ),
    point(
        "g6-06", 6, "-기 나름이다 and -기에 달려 있다: it depends on",
        "verb stem + 기 나름이다 (depends on how one does it) · noun/verb + 기에 달려 있다 (depends on)",
        "-기 나름이다 says the result depends on the manner: 모든 일은 생각하기 나름이에요 (everything "
        "depends on how you think about it). 에 달려 있다 names what something hinges on: 성공은 노력에 "
        "달려 있다; with a verb, -기에 달려 있다.",
        [("행복은 마음먹기 나름이에요.", "Happiness depends on how you set your mind."),
         ("결과는 준비하기에 달려 있습니다.", "The result depends on the preparation."),
         ("같은 재료라도 요리하기 나름이에요.", "Even with the same ingredients, it depends on how you cook.")],
        [mc("'It depends on how you use (사용하다) it.'", "사용하기 나름이에요.", "사용하는 나름이에요.", "사용할 나름이에요."),
         mc("'Success depends on effort (노력).'", "성공은 노력에 달려 있어요.", "성공은 노력기에 달려 있어요.", "성공은 노력을 달려 있어요."),
         order("Everything depends on how you think.", "모든 것은 생각하기 나름이에요.")],
    ),
    point(
        "g6-07", 6, "-(으)ㄴ들 and -(으)ㄴ즉: even if, in which case (literary)",
        "noun/stem + (으)ㄴ들 (even if… what difference?) · stem + (으)ㄴ즉 (since / in that case)",
        "-(으)ㄴ들 doubts that a condition would change anything: 돈이 많은들 행복하겠는가 (even if one had "
        "much money, would one be happy?). -(으)ㄴ즉 is an old-fashioned 'since / in which case' found "
        "in essays and proverbs: 말인즉 옳다 (what he says is right).",
        [("아무리 설명한들 그는 이해하지 못할 것이다.", "However much one explains, he will not understand."),
         ("지금 후회한들 무슨 소용이 있겠어요?", "Even if you regret it now, what use is it?"),
         ("듣고 본즉 그 말이 사실이었다.", "Having heard and seen it, what he said turned out to be true.")],
        [mc("'Even if you go (가다), what good is it?'", "간들 무슨 소용이 있겠어요?", "가는들 무슨 소용이 있겠어요?", "갈들 무슨 소용이 있겠어요?"),
         mc("Which register uses -(으)ㄴ즉?", "Literary and proverbial", "Text messages", "Children's speech"),
         order("Even if I try, it will not change.", "노력한들 달라지지 않을 거예요.")],
    ),
    point(
        "g6-08", 6, "-(으)ㅁ으로써: by means of",
        "verb stem + (으)ㅁ으로써 (by doing) · noun + (으)로써 (by means of, as)",
        "-(으)ㅁ으로써 states the means by which a result is reached, in formal writing: 대화함으로써 "
        "문제를 해결했다 (we solved the problem by talking). Nouns take (으)로써: 협력으로써 (through "
        "cooperation). It also makes nouns from verbs: 배움 (learning), 삶 (life).",
        [("꾸준히 연습함으로써 실력이 늘었다.", "My skills improved by practising steadily."),
         ("이 법은 시행됨으로써 많은 것이 바뀔 것이다.", "By being enforced, this law will change many things."),
         ("대화로써 갈등을 풀어야 합니다.", "Conflicts should be resolved through dialogue.")],
        [mc("'By reading (읽다) a lot'", "많이 읽음으로써", "많이 읽기로써", "많이 읽는으로써"),
         mc("'By means of cooperation (협력, noun)'", "협력으로써", "협력함으로써", "협력에 으로써"),
         order("By saving money, I bought a house.", "돈을 모음으로써 집을 샀어요.")],
    ),
    point(
        "g6-09", 6, "Written style: -(으)ㄴ다 / -는다 and -(으)ㅁ",
        "verb + ㄴ다/는다 (present, plain) · adjective + 다 · past 았/었다 · noun + (이)다 · -(으)ㅁ endings in notes",
        "Newspapers, books and reports use the plain written style, with no 요 or 습니다: 비가 온다 "
        "(it rains), 날씨가 춥다, 학생이다, 갔다. Short notes and headlines end in -(으)ㅁ: 회의 있음 "
        "(there is a meeting), 확인 바람 (please confirm). Recognise it even if you rarely speak it.",
        [("정부는 내년부터 새 제도를 시행한다.", "The government will implement the new system from next year."),
         ("그는 어제 서울에 도착했다.", "He arrived in Seoul yesterday."),
         ("오후 세 시 회의 있음.", "Meeting at 3 p.m. (note).")],
        [mc("Plain written present of 먹다 (to eat):", "먹는다", "먹은다", "먹다요"),
         mc("Plain written present of 가다 (to go):", "간다", "가는다", "가다"),
         order("The weather is cold today. (written)", "오늘 날씨가 춥다.")],
    ),
    point(
        "g6-10", 6, "Honorific and humble vocabulary",
        "드리다 (give, humble) · 여쭙다 (ask, humble) · 뵙다 (meet, humble) · 계시다 · 잡수시다 / 드시다 · 주무시다 · 말씀",
        "Beyond -(으)세요, Korean has separate words that raise the listener or lower the speaker. "
        "Humble: 드리다 (give), 여쭙다 (ask), 뵙다 (meet), 모시다 (accompany). Honorific subject verbs: "
        "계시다 (be), 드시다/잡수시다 (eat), 주무시다 (sleep), 돌아가시다 (pass away); nouns: 말씀 (words), "
        "댁 (home), 연세 (age), 성함 (name). Particles: 께서 (subject), 께 (to).",
        [("할아버지께서는 지금 주무세요.", "Grandfather is sleeping now."),
         ("선생님께 질문을 여쭤보고 싶습니다.", "I would like to ask the teacher a question."),
         ("내일 사장님을 뵙기로 했어요.", "I arranged to meet the president tomorrow.")],
        [mc("Humble form of 'give' when giving to a senior:", "드리다", "주다", "받다"),
         mc("Honorific for 'name' (이름):", "성함", "연세", "말씀"),
         order("Please eat, Grandmother.", "할머니, 드세요.")],
    ),
]
