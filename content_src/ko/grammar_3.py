"""Korean grammar, levels 3 and 4 (TOPIK II, lower). See grammar_lib.py."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "g3-01", 3, "Describing nouns: -(으)ㄴ / -는 / -(으)ㄹ",
        "adjective + (으)ㄴ · verb (present) + 는 · verb (past) + (으)ㄴ · verb (future) + (으)ㄹ",
        "A verb or adjective that describes a noun goes before it with a modifier ending. "
        "Adjectives take -(으)ㄴ: 예쁜 꽃 (a pretty flower). Verbs take -는 for the present "
        "(읽는 책, the book I'm reading), -(으)ㄴ for the past (읽은 책) and -(으)ㄹ for the "
        "future (읽을 책). 있다/없다 take -는: 맛있는 음식.",
        [("제가 읽는 책은 재미있어요.", "The book I am reading is interesting."),
         ("어제 본 영화가 슬펐어요.", "The movie I saw yesterday was sad."),
         ("내일 입을 옷을 준비했어요.", "I prepared the clothes I will wear tomorrow.")],
        [mc("'A tall (크다) person'", "큰 사람", "크는 사람", "클 사람"),
         mc("'The friend who came (오다) yesterday'", "어제 온 친구", "어제 오는 친구", "어제 올 친구"),
         order("The food I ate yesterday was delicious.", "어제 먹은 음식이 맛있었어요.")],
    ),
    point(
        "g3-02", 3, "-는데 / -(으)ㄴ데: background and soft contrast",
        "verb + 는데 · adjective + (으)ㄴ데 · noun + 인데",
        "-는데 sets the scene for what follows: 지금 바쁜데 나중에 전화할게요 (I'm busy now, so I'll call "
        "later). It can contrast gently (좋은데 비싸요: it's good but expensive), or end a sentence "
        "to leave it open: 저는 괜찮은데요 (I'm fine, though…).",
        [("날씨가 좋은데 산책할까요?", "The weather is nice; shall we take a walk?"),
         ("한국어를 배우는데 어려워요.", "I am learning Korean, and it is hard."),
         ("이 가방은 예쁜데 너무 비싸요.", "This bag is pretty but too expensive.")],
        [mc("'I am a student, and…' (noun + 인데)", "저는 학생인데", "저는 학생는데", "저는 학생은데"),
         mc("'It is cold (춥다), so…'", "추운데", "춥는데", "춥은데"),
         order("I went to the shop, but it was closed.", "가게에 갔는데 문을 닫았어요.")],
    ),
    point(
        "g3-03", 3, "-(으)려고 and -(으)러: intention and purpose of going",
        "stem + (으)려고 하다 (intend to) · stem + (으)러 가다/오다 (go/come in order to)",
        "-(으)려고 해요 states a plan: 내년에 유학하려고 해요 (I'm planning to study abroad next year). "
        "-(으)러 is used only with movement verbs and tells why you go somewhere: 책을 사러 서점에 "
        "갔어요 (I went to the bookshop to buy a book).",
        [("주말에 등산하려고 해요.", "I'm planning to go hiking at the weekend."),
         ("밥을 먹으러 식당에 가요.", "I'm going to the restaurant to eat."),
         ("친구를 만나러 왔어요.", "I came to meet a friend.")],
        [mc("'I went to the library to study.'", "공부하러 도서관에 갔어요.", "공부하려고 도서관에 갔어요 가요.", "공부해서 도서관에 갔어요."),
         mc("'I intend to buy (사다) a car.'", "차를 사려고 해요.", "차를 사러 해요.", "차를 살려고 해요."),
         order("I came to Korea to learn Korean.", "한국어를 배우러 한국에 왔어요.")],
    ),
    point(
        "g3-04", 3, "-기 때문에: because of",
        "stem + 기 때문에 · noun + 때문에 · sentence-final: -기 때문이에요",
        "-기 때문에 gives a reason in a slightly more formal or written way than -아서: 비가 오기 "
        "때문에 경기가 취소됐어요. A noun takes 때문에 directly: 눈 때문에 (because of the snow). "
        "Like -아서, it cannot be followed by a command.",
        [("시험이 있기 때문에 공부해야 해요.", "Because there is an exam, I have to study."),
         ("교통사고 때문에 늦었어요.", "I was late because of a traffic accident."),
         ("제가 늦은 것은 비 때문이에요.", "The reason I was late is the rain.")],
        [mc("'Because it is expensive (비싸다)'", "비싸기 때문에", "비싸서 때문에", "비싸 때문에"),
         mc("'Because of the weather (noun)'", "날씨 때문에", "날씨기 때문에", "날씨가 때문에"),
         order("I could not go because of work.", "일 때문에 못 갔어요.")],
    ),
    point(
        "g3-05", 3, "-(으)ㄹ 때: when",
        "verb/adjective + (으)ㄹ 때 · past: -았/었을 때 · noun + 때",
        "-(으)ㄹ 때 means 'when' or 'at the time of': 밥을 먹을 때 (when eating), 어렸을 때 (when I "
        "was young). Nouns take 때 directly: 방학 때 (during the holidays), 시험 때.",
        [("밥을 먹을 때 말하지 마세요.", "Don't talk when you are eating."),
         ("어렸을 때 부산에 살았어요.", "When I was young I lived in Busan."),
         ("방학 때 여행을 갈 거예요.", "I'll travel during the holidays.")],
        [mc("'When it rains (오다)'", "비가 올 때", "비가 오 때", "비가 오는 때"),
         mc("'When I was a student (past)'", "학생이었을 때", "학생일 때였어요", "학생 때였을"),
         order("Call me when you have time.", "시간이 있을 때 전화하세요.")],
    ),
    point(
        "g3-06", 3, "-기 전에 and -(으)ㄴ 후에: before, after",
        "stem + 기 전에 (before doing) · stem + (으)ㄴ 후에 / 다음에 (after doing) · noun + 전에/후에",
        "Before an action: 자기 전에 (before sleeping). After an action, the verb takes the past "
        "modifier: 밥을 먹은 후에 (after eating), also 먹은 다음에. With nouns: 수업 전에, 점심 후에.",
        [("자기 전에 책을 읽어요.", "I read before going to sleep."),
         ("수업이 끝난 후에 운동해요.", "I exercise after class ends."),
         ("점심 후에 커피를 마셔요.", "I drink coffee after lunch.")],
        [mc("'Before leaving (떠나다)'", "떠나기 전에", "떠난 전에", "떠나 전에"),
         mc("'After graduating (졸업하다)'", "졸업한 후에", "졸업하기 후에", "졸업하는 후에"),
         order("Wash your hands before eating.", "먹기 전에 손을 씻으세요.")],
    ),
    point(
        "g3-07", 3, "-(으)ㄴ/는 것 같다: it seems",
        "verb + 는 것 같아요 · adjective + (으)ㄴ 것 같아요 · past: -(으)ㄴ 것 같아요 · future: -(으)ㄹ 것 같아요",
        "것 같다 softens a statement into an impression or guess: 비가 오는 것 같아요 (it seems to be "
        "raining), 맛있는 것 같아요 (it seems tasty), 늦을 것 같아요 (I think I'll be late). Koreans "
        "use it often to sound polite about their own opinions.",
        [("밖에 비가 오는 것 같아요.", "It seems to be raining outside."),
         ("이 음식이 좀 짠 것 같아요.", "I think this food is a bit salty."),
         ("내일은 바쁠 것 같아요.", "I think I'll be busy tomorrow.")],
        [mc("'It seems he left (가다, past).'", "간 것 같아요.", "가는 것 같아요.", "갈 것 같아요."),
         mc("'I think it will be expensive.'", "비쌀 것 같아요.", "비싼 것 같아요.", "비싸는 것 같아요."),
         order("I think the movie is interesting.", "영화가 재미있는 것 같아요.")],
    ),
    point(
        "g3-08", 3, "-게 되다: ending up, coming to",
        "stem + 게 되다 (come to, end up, be made to) · -게 됐어요 (past)",
        "-게 되다 shows a change that happens to you rather than one you chose: 한국에서 일하게 "
        "됐어요 (I ended up working in Korea), 좋아하게 됐어요 (I came to like it). It is also a "
        "polite way to announce news.",
        [("한국어를 잘하게 됐어요.", "I came to be good at Korean."),
         ("다음 달에 이사하게 됐어요.", "It's been decided that I move next month."),
         ("친구 덕분에 그 가수를 알게 됐어요.", "Thanks to a friend I got to know that singer.")],
        [mc("'I ended up going (가다).'", "가게 됐어요.", "가 됐어요.", "가서 됐어요."),
         mc("'I came to understand (이해하다).'", "이해하게 됐어요.", "이해 됐어요 하게.", "이해하는 됐어요."),
         order("I ended up living in Seoul.", "서울에서 살게 됐어요.")],
    ),
    point(
        "g3-09", 3, "Reported speech: -다고 / -냐고 / -라고 하다",
        "statement + (ㄴ/는)다고 해요 · question + (느)냐고 해요 · command + (으)라고 해요 · noun + (이)라고",
        "To report what someone said, turn the sentence into plain form and add 고 하다. Statements: "
        "간다고 했어요 (said he goes), 바쁘다고 해요. Questions: 어디 가냐고 물었어요. Commands: 기다리라고 "
        "했어요. 'Is called' is (이)라고 해요: 이것은 김치라고 해요.",
        [("친구가 내일 온다고 했어요.", "My friend said he is coming tomorrow."),
         ("선생님이 숙제를 하라고 하셨어요.", "The teacher told us to do the homework."),
         ("이것을 한국어로 숟가락이라고 해요.", "This is called 'sutgarak' in Korean.")],
        [mc("Report 'It is cold' (춥다):", "춥다고 해요.", "추운다고 해요.", "춥라고 해요."),
         mc("Report the command 'Sit down' (앉다):", "앉으라고 했어요.", "앉다고 했어요.", "앉냐고 했어요."),
         order("He said he likes coffee.", "커피를 좋아한다고 했어요.")],
    ),
    point(
        "g3-10", 3, "-(으)ㄴ 적이 있다: experience",
        "stem + (으)ㄴ 적이 있어요 (have done) · (으)ㄴ 적이 없어요 (have never) · -아/어 본 적이 있다",
        "-(으)ㄴ 적이 있다 talks about an experience: 한국에 간 적이 있어요 (I have been to Korea). "
        "The negative is 적이 없어요. It is often combined with 보다 for 'have tried': 먹어 본 적이 있어요.",
        [("김치를 만든 적이 있어요.", "I have made kimchi before."),
         ("비행기를 탄 적이 없어요.", "I have never been on a plane."),
         ("한복을 입어 본 적이 있어요?", "Have you ever worn hanbok?")],
        [mc("'I have met (만나다) him.'", "만난 적이 있어요.", "만나는 적이 있어요.", "만날 적이 있어요."),
         mc("'I have never read (읽다) that book.'", "읽은 적이 없어요.", "읽는 적이 없어요.", "읽었 적이 없어요."),
         order("I have been to Japan.", "일본에 간 적이 있어요.")],
    ),
    # ---- level 4
    point(
        "g4-01", 4, "The passive: -이/히/리/기 and -되다",
        "verb stem + 이/히/리/기 (보이다, 먹히다, 열리다, 안기다) · 하다 verb → 되다 · -아/어지다",
        "Korean marks the passive with a syllable inside the verb: 보다 → 보이다 (be seen), 먹다 → "
        "먹히다, 열다 → 열리다, 안다 → 안기다. 하다 verbs swap to 되다: 사용하다 → 사용되다. Many "
        "other verbs use -아/어지다: 만들어지다 (be made). The agent takes 에게 or 에 의해.",
        [("창문이 바람에 열렸어요.", "The window was opened by the wind."),
         ("이 건물은 백 년 전에 지어졌어요.", "This building was built a hundred years ago."),
         ("한국어는 세계에서 많이 사용돼요.", "Korean is used a lot around the world.")],
        [mc("Passive of 잡다 (to catch): 'was caught'", "잡혔어요", "잡았어요", "잡기었어요"),
         mc("Passive of 결정하다 (to decide): 'was decided'", "결정됐어요", "결정했어요", "결정히었어요"),
         order("The door was closed.", "문이 닫혔어요.")],
    ),
    point(
        "g4-02", 4, "The causative: making someone do",
        "verb stem + 이/히/리/기/우/구/추 (먹이다, 입히다, 울리다, 웃기다, 깨우다) · -게 하다 · 시키다",
        "To make or let someone do something, Korean adds a causative syllable: 먹다 → 먹이다 (feed), "
        "입다 → 입히다 (dress someone), 깨다 → 깨우다 (wake someone). -게 하다 works with any verb "
        "(공부하게 했어요), and 하다 verbs often use 시키다: 청소시키다.",
        [("엄마가 아이에게 밥을 먹여요.", "The mother feeds the child."),
         ("매일 아침 저를 깨워 주세요.", "Please wake me every morning."),
         ("선생님이 학생들에게 책을 읽게 했어요.", "The teacher had the students read the book.")],
        [mc("Causative of 울다 (to cry): 'made (someone) cry'", "울렸어요", "울었어요", "울기했어요"),
         mc("'Made the children clean (청소하다)'", "아이들에게 청소시켰어요", "아이들이 청소했어요", "아이들에게 청소됐어요"),
         order("I made my friend laugh.", "친구를 웃겼어요.")],
    ),
    point(
        "g4-03", 4, "-던 and -았/었던: remembering the past",
        "stem + 던 + noun (used to, was doing) · stem + 았/었던 + noun (did once, finished)",
        "-던 describes a noun through something that used to happen or was in progress: 자주 가던 "
        "식당 (the restaurant I used to go to), 읽던 책 (the book I was reading). -았/었던 points "
        "to a completed past event: 작년에 갔던 여행 (the trip I took last year).",
        [("어릴 때 살던 집이 아직 있어요.", "The house I lived in as a child is still there."),
         ("읽던 책을 다 읽었어요.", "I finished the book I was reading."),
         ("지난주에 먹었던 식당에 다시 갔어요.", "I went again to the restaurant where I ate last week.")],
        [mc("'The song I used to listen (듣다) to often'", "자주 듣던 노래", "자주 들은 노래", "자주 듣는 노래"),
         mc("'The friend I met (만나다) once last year'", "작년에 만났던 친구", "작년에 만나는 친구", "작년에 만날 친구"),
         order("The cafe we used to go to closed.", "우리가 자주 가던 카페가 문을 닫았어요.")],
    ),
    point(
        "g4-04", 4, "-더라고요 and -더니: what I saw and what followed",
        "stem + 더라고요 (I noticed that…) · stem + 더니 (I saw that…, and then)",
        "-더라고요 reports something you witnessed yourself, often with mild surprise: 그 식당 "
        "맛있더라고요 (I found that restaurant tasty). -더니 links an observation to a result: "
        "아침에 비가 오더니 지금은 맑아요 (it rained in the morning, and now it's clear).",
        [("어제 그 영화를 봤는데 정말 슬프더라고요.", "I watched that movie yesterday, and it was really sad."),
         ("동생이 열심히 공부하더니 시험에 합격했어요.", "My brother studied hard, and then he passed the exam."),
         ("서울은 사람이 정말 많더라고요.", "I noticed Seoul has really many people.")],
        [mc("'I found that it was expensive (비싸다).'", "비싸더라고요.", "비쌌더라고요.", "비싸는더라고요."),
         mc("'It was cold in the morning, and now it's warm.'", "아침에 춥더니 지금은 따뜻해요.", "아침에 추워서 지금은 따뜻해요.", "아침에 춥고 지금은 따뜻해요."),
         order("I found that the food was delicious.", "음식이 맛있더라고요.")],
    ),
    point(
        "g4-05", 4, "-(으)ㄹ 텐데 and -(으)ㄹ 테니까: expectation",
        "stem + (으)ㄹ 텐데 (it will probably…, so / but) · stem + (으)ㄹ 테니까 (I will…, so / it will…, so)",
        "텐데 and 테니까 express a strong expectation. -(으)ㄹ 텐데 adds worry or contrast: 피곤할 텐데 "
        "쉬세요 (you must be tired, so rest). -(으)ㄹ 테니까 gives a reason based on one's will or "
        "expectation: 제가 할 테니까 걱정하지 마세요 (I'll do it, so don't worry).",
        [("길이 막힐 텐데 일찍 출발하세요.", "The roads will be jammed, so leave early."),
         ("제가 준비할 테니까 걱정하지 마세요.", "I will prepare it, so don't worry."),
         ("비가 올 텐데 우산을 가져가세요.", "It will probably rain, so take an umbrella.")],
        [mc("'You must be hungry (배고프다), so eat.'", "배고플 텐데 드세요.", "배고픈 텐데 드세요.", "배고프 텐데 드세요."),
         mc("'I will call (전화하다), so wait.'", "제가 전화할 테니까 기다리세요.", "제가 전화하는 테니까 기다리세요.", "제가 전화해서 기다리세요."),
         order("It will be cold, so wear a coat.", "추울 텐데 코트를 입으세요.")],
    ),
    point(
        "g4-06", 4, "-(으)ㄹ수록: the more… the more",
        "stem + (으)ㄹ수록 · often doubled: -(으)면 -(으)ㄹ수록",
        "-(으)ㄹ수록 means that as one thing increases, so does another: 배울수록 재미있어요 (the more "
        "I learn, the more fun it is). For emphasis the condition is said twice: 보면 볼수록 (the more "
        "you look).",
        [("한국어는 배울수록 재미있어요.", "The more I learn Korean, the more fun it is."),
         ("이 노래는 들으면 들을수록 좋아요.", "The more I listen to this song, the more I like it."),
         ("나이가 들수록 시간이 빨리 가요.", "The older you get, the faster time goes.")],
        [mc("'The more you practise (연습하다)'", "연습할수록", "연습하수록", "연습한수록"),
         mc("'The more you read (읽다), the better.'", "읽을수록 좋아요.", "읽수록 좋아요.", "읽는수록 좋아요."),
         order("The more you eat, the fatter you get.", "먹을수록 살이 쪄요.")],
    ),
    point(
        "g4-07", 4, "-느라고: busy doing, so",
        "verb stem + 느라고 (because I was busy doing…, I couldn't…)",
        "-느라고 explains a negative result by what you were occupied with: 숙제를 하느라고 못 잤어요 "
        "(I couldn't sleep because I was doing homework). Both parts share the same subject, and "
        "the result is usually something not done or done late.",
        [("일하느라고 점심을 못 먹었어요.", "I couldn't eat lunch because I was working."),
         ("친구와 이야기하느라고 버스를 놓쳤어요.", "I missed the bus because I was talking with a friend."),
         ("시험 공부하느라고 바빴어요.", "I was busy studying for the exam.")],
        [mc("'I was late because I was looking for (찾다) my keys.'", "열쇠를 찾느라고 늦었어요.", "열쇠를 찾아서 늦었어요 느라고.", "열쇠를 찾으느라고 늦었어요."),
         mc("Which is a natural use of 느라고?", "게임하느라고 숙제를 못 했어요.", "게임하느라고 숙제를 다 했어요.", "게임하느라고 재미있었어요."),
         order("I couldn't answer because I was driving.", "운전하느라고 전화를 못 받았어요.")],
    ),
    point(
        "g4-08", 4, "-(으)ㄹ 뿐만 아니라: not only… but also",
        "verb/adjective + (으)ㄹ 뿐만 아니라 · noun + 뿐만 아니라 · …도 (also)",
        "This pattern adds a second point to the first: 똑똑할 뿐만 아니라 친절해요 (not only smart "
        "but also kind). Nouns take 뿐만 아니라 directly: 한국어뿐만 아니라 중국어도 해요.",
        [("그 사람은 똑똑할 뿐만 아니라 친절해요.", "That person is not only smart but also kind."),
         ("한국어뿐만 아니라 일본어도 배워요.", "I learn not only Korean but also Japanese."),
         ("이 식당은 맛있을 뿐만 아니라 싸요.", "This restaurant is not only tasty but also cheap.")],
        [mc("'Not only beautiful (예쁘다) but also smart'", "예쁠 뿐만 아니라 똑똑해요", "예쁜 뿐만 아니라 똑똑해요", "예쁘 뿐만 아니라 똑똑해요"),
         mc("'Not only students (noun) but also teachers'", "학생뿐만 아니라 선생님도", "학생을 뿐만 아니라 선생님도", "학생 뿐 아니라도 선생님"),
         order("He not only sings well but also dances well.", "노래를 잘할 뿐만 아니라 춤도 잘 춰요.")],
    ),
    point(
        "g4-09", 4, "-자마자 and -는 바람에: as soon as, because of (unexpectedly)",
        "verb stem + 자마자 (as soon as) · verb stem + 는 바람에 (because of… an unwanted result)",
        "-자마자 links two actions with no gap: 집에 도착하자마자 잤어요 (I slept as soon as I got home). "
        "-는 바람에 gives an unexpected cause with a bad result: 늦잠을 자는 바람에 지각했어요 (I was late "
        "because I overslept).",
        [("집에 오자마자 손을 씻었어요.", "I washed my hands as soon as I came home."),
         ("버스가 늦게 오는 바람에 회의에 늦었어요.", "Because the bus came late, I was late for the meeting."),
         ("소식을 듣자마자 전화했어요.", "I called as soon as I heard the news.")],
        [mc("'As soon as I wake up (일어나다)'", "일어나자마자", "일어나는 자마자", "일어났자마자"),
         mc("'Because it suddenly rained (오다), I got wet.'", "비가 오는 바람에 젖었어요.", "비가 오자마자 젖었어요 바람에.", "비가 온 바람에 젖었어요."),
         order("I fell asleep as soon as I lay down.", "눕자마자 잠이 들었어요.")],
    ),
    point(
        "g4-10", 4, "-(으)ㄴ/는 반면에 and -는 대신에: whereas, instead of",
        "verb + 는 반면에 · adjective + (으)ㄴ 반면에 (whereas) · stem + 는 대신에 (instead of / in return)",
        "반면에 contrasts two sides: 서울은 편리한 반면에 복잡해요 (Seoul is convenient but crowded). "
        "대신에 replaces one thing with another or balances it: 밥 대신에 빵을 먹었어요; 제가 도와주는 "
        "대신에 커피를 사세요 (buy me a coffee in return for my help).",
        [("이 일은 재미있는 반면에 힘들어요.", "This job is fun, but on the other hand it's hard."),
         ("오늘은 운동하는 대신에 쉬었어요.", "Today I rested instead of exercising."),
         ("형은 키가 큰 반면에 동생은 작아요.", "The older brother is tall, whereas the younger one is short.")],
        [mc("'It's cheap (싸다), but on the other hand it's slow.'", "싼 반면에 느려요.", "싸는 반면에 느려요.", "싸 반면에 느려요."),
         mc("'Instead of going (가다)'", "가는 대신에", "간 대신에", "갈 대신에"),
         order("I drank tea instead of coffee.", "커피 대신에 차를 마셨어요.")],
    ),
]
