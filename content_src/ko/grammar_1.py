"""Korean grammar, levels 1 and 2 (TOPIK I). See grammar_lib.py for the helpers.

Examples use the polite 해요 style unless the point is about another style."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "g1-01", 1, "이에요 / 예요: to be",
        "noun + 이에요 (after a consonant) · noun + 예요 (after a vowel)",
        "To say what something or someone is, add 이에요 or 예요 to the noun. Use 이에요 when the "
        "noun ends in a consonant (학생이에요) and 예요 when it ends in a vowel (의사예요). "
        "There is no separate word for 'am', 'is' or 'are', and the same form serves every person.",
        [("저는 학생이에요.", "I am a student."),
         ("이것은 책이에요.", "This is a book."),
         ("민수 씨는 의사예요.", "Minsu is a doctor.")],
        [mc("'I am a teacher.' (선생님)", "저는 선생님이에요.", "저는 선생님예요.", "저는 선생님이야요."),
         mc("Which ending goes with 친구 (friend)?", "친구예요", "친구이에요", "친구에요"),
         order("This is water.", "이것은 물이에요.")],
    ),
    point(
        "g1-02", 1, "은 / 는: the topic marker",
        "noun + 은 (after a consonant) · noun + 는 (after a vowel)",
        "은/는 marks what the sentence is about, often the thing already being talked about: "
        "'as for me…'. It frequently appears on 저 (I) and on the subject of a general statement. "
        "After a consonant use 은, after a vowel 는.",
        [("저는 한국 사람이에요.", "I am Korean."),
         ("오늘은 날씨가 좋아요.", "Today the weather is good."),
         ("이 책은 재미있어요.", "This book is interesting.")],
        [mc("Choose the right particle: 선생님__ 친절해요.", "은", "는", "가"),
         mc("Choose the right particle: 저__ 학생이에요.", "는", "은", "를"),
         order("As for me, I like coffee.", "저는 커피를 좋아해요.")],
    ),
    point(
        "g1-03", 1, "이 / 가: the subject marker",
        "noun + 이 (after a consonant) · noun + 가 (after a vowel)",
        "이/가 marks the subject, especially new information or the answer to 'who' or 'what'. "
        "Compare 저는 (as for me, topic) with 제가 (it is I who, subject). It is also used with "
        "있어요/없어요 (there is / there isn't) and with adjectives.",
        [("날씨가 좋아요.", "The weather is good."),
         ("시간이 없어요.", "There is no time."),
         ("누가 왔어요? 민수가 왔어요.", "Who came? Minsu came.")],
        [mc("Choose the right particle: 돈__ 있어요?", "이", "가", "는"),
         mc("Choose the right particle: 친구__ 왔어요.", "가", "이", "을"),
         order("The weather is cold.", "날씨가 추워요.")],
    ),
    point(
        "g1-04", 1, "을 / 를: the object marker",
        "noun + 을 (after a consonant) · noun + 를 (after a vowel)",
        "The thing the verb acts on takes 을 or 를. Korean word order is subject – object – verb, "
        "so the object comes before the verb: 저는 물을 마셔요 (I water drink). In casual speech "
        "the particle is often dropped, but learn to use it.",
        [("저는 물을 마셔요.", "I drink water."),
         ("친구를 만나요.", "I meet a friend."),
         ("한국어를 공부해요.", "I study Korean.")],
        [mc("Choose the right particle: 밥__ 먹어요.", "을", "를", "이"),
         mc("Choose the right particle: 영화__ 봐요.", "를", "을", "는"),
         order("I read a book.", "저는 책을 읽어요.")],
    ),
    point(
        "g1-05", 1, "Present tense: -아요 / -어요 / -해요",
        "stem + 아요 (last vowel ㅏ/ㅗ) · stem + 어요 (other vowels) · 하다 → 해요",
        "Drop 다 from the dictionary form. If the last vowel of the stem is ㅏ or ㅗ add 아요 "
        "(가다 → 가요, 보다 → 봐요); otherwise add 어요 (먹다 → 먹어요, 마시다 → 마셔요). "
        "하다 becomes 해요. This polite form works for 'I do', 'you do', questions and mild commands.",
        [("저는 학교에 가요.", "I go to school."),
         ("밥을 먹어요.", "I eat rice."),
         ("매일 운동해요.", "I exercise every day.")],
        [mc("What is the polite present form of 마시다 (to drink)?", "마셔요", "마시어요", "마시아요"),
         mc("What is the polite present form of 공부하다 (to study)?", "공부해요", "공부하요", "공부해어요"),
         order("I watch a movie.", "저는 영화를 봐요.")],
    ),
    point(
        "g1-06", 1, "에 and 에서: place and time",
        "place/time + 에 (at, to, on) · place + 에서 (at, in: where an action happens)",
        "에 marks a destination (학교에 가요), a location with 있다/없다 (집에 있어요) and a time "
        "(세 시에). 에서 marks where an action happens (학교에서 공부해요) and 'from' a place. "
        "Time words like 오늘, 내일 and 지금 take no particle.",
        [("저는 집에 있어요.", "I am at home."),
         ("도서관에서 공부해요.", "I study in the library."),
         ("일곱 시에 일어나요.", "I get up at seven.")],
        [mc("Choose the right particle: 식당__ 밥을 먹어요.", "에서", "에", "을"),
         mc("Choose the right particle: 친구가 학교__ 있어요.", "에", "에서", "는"),
         order("I meet a friend at a cafe.", "카페에서 친구를 만나요.")],
    ),
    point(
        "g1-07", 1, "Negation: 안, 아니에요 and 없어요",
        "안 + verb/adjective · noun + 이/가 아니에요 · 없어요 (there isn't / don't have)",
        "Put 안 right before a verb or adjective to say 'not' (안 가요, 안 좋아요). With 하다 verbs "
        "it goes between: 공부 안 해요. 'Is not (a noun)' is 이/가 아니에요. The opposite of 있어요 "
        "(there is / I have) is 없어요.",
        [("저는 커피를 안 마셔요.", "I do not drink coffee."),
         ("이것은 제 책이 아니에요.", "This is not my book."),
         ("시간이 없어요.", "I have no time.")],
        [mc("'I do not eat meat (고기).'", "고기를 안 먹어요.", "고기를 먹어요 안.", "안 고기를 먹어요."),
         mc("'I am not a student.'", "저는 학생이 아니에요.", "저는 학생 안이에요.", "저는 안 학생이에요."),
         order("I do not have money.", "저는 돈이 없어요.")],
    ),
    point(
        "g1-08", 1, "Past tense: -았어요 / -었어요 / -했어요",
        "stem + 았어요 (ㅏ/ㅗ) · stem + 었어요 (others) · 하다 → 했어요",
        "The past is built like the present, with 았/었 before 어요: 가다 → 갔어요, 먹다 → 먹었어요, "
        "공부하다 → 공부했어요. For 'was/were' use 이었어요 after a consonant and 였어요 after a vowel.",
        [("어제 친구를 만났어요.", "Yesterday I met a friend."),
         ("아침을 먹었어요.", "I ate breakfast."),
         ("주말에 영화를 봤어요.", "I watched a movie at the weekend.")],
        [mc("What is the past form of 가다 (to go)?", "갔어요", "가었어요", "갔아요"),
         mc("What is the past form of 공부하다?", "공부했어요", "공부하었어요", "공부핬어요"),
         order("I drank coffee yesterday.", "어제 커피를 마셨어요.")],
    ),
    point(
        "g1-09", 1, "-(으)세요: polite requests and respect",
        "stem + 세요 (after a vowel) · stem + 으세요 (after a consonant)",
        "-(으)세요 does two jobs. As a request it means 'please do': 앉으세요 (please sit), 주세요 "
        "(please give). As a statement or question it shows respect for the subject: 선생님은 "
        "어디에 가세요? Some verbs change: 먹다 → 드세요, 자다 → 주무세요, 있다 → 계세요.",
        [("여기 앉으세요.", "Please sit here."),
         ("물 좀 주세요.", "Please give me some water."),
         ("할머니는 어디에 계세요?", "Where is grandmother?")],
        [mc("'Please read (읽다).'", "읽으세요.", "읽세요.", "읽어세요."),
         mc("Respectful form of 'eat' for an older person:", "드세요", "먹으세요", "먹세요"),
         order("Please speak slowly.", "천천히 말하세요.")],
    ),
    point(
        "g1-10", 1, "Counting: native and Sino-Korean numbers",
        "하나, 둘, 셋… + 개/명/시 · 일, 이, 삼… + 분/원/월/일",
        "Korean has two sets of numbers. Native numbers (하나, 둘, 셋, 넷…) count things and "
        "people with a counter – 사과 두 개 (two apples), 학생 세 명 (three students) – and give "
        "the hour. Sino-Korean numbers (일, 이, 삼…) are used for minutes, money, dates and phone "
        "numbers. Before a counter 하나/둘/셋/넷 become 한/두/세/네.",
        [("사과 세 개 주세요.", "Three apples, please."),
         ("지금 두 시 삼십 분이에요.", "It is two thirty now."),
         ("커피는 사천 원이에요.", "The coffee is four thousand won.")],
        [mc("'Two people (명)'", "두 명", "둘 명", "이 명"),
         mc("'Five minutes'", "오 분", "다섯 분", "다섯 명"),
         order("Please give me one coffee.", "커피 한 잔 주세요.")],
    ),
    # ---- level 2
    point(
        "g2-01", 2, "-고 싶다: wanting to",
        "verb stem + 고 싶어요 · for someone else: 고 싶어 해요",
        "Add 고 싶어요 to a verb stem to say you want to do something: 가고 싶어요 (I want to go). "
        "For a third person use 고 싶어 해요. The object of the wanted action often takes 이/가 "
        "instead of 을/를 in careful speech, but both are heard.",
        [("한국에 가고 싶어요.", "I want to go to Korea."),
         ("뭐 먹고 싶어요?", "What do you want to eat?"),
         ("동생은 피자를 먹고 싶어 해요.", "My younger sibling wants to eat pizza.")],
        [mc("'I want to see a movie.'", "영화를 보고 싶어요.", "영화를 봐 싶어요.", "영화를 보 싶어요."),
         mc("For another person, 'wants to rest (쉬다)':", "쉬고 싶어 해요", "쉬고 싶어요", "쉬어 싶어 해요"),
         order("I want to learn Korean.", "저는 한국어를 배우고 싶어요.")],
    ),
    point(
        "g2-02", 2, "-(으)ㄹ 거예요: the future and guesses",
        "stem + ㄹ 거예요 (after a vowel) · stem + 을 거예요 (after a consonant)",
        "-(으)ㄹ 거예요 says what you will do or what you expect to happen: 내일 갈 거예요 (I will "
        "go tomorrow). With a third person or a non-action it means 'probably': 비가 올 거예요 (it "
        "will probably rain).",
        [("내일 친구를 만날 거예요.", "I will meet a friend tomorrow."),
         ("주말에 뭐 할 거예요?", "What will you do at the weekend?"),
         ("오후에 비가 올 거예요.", "It will probably rain in the afternoon.")],
        [mc("'I will eat (먹다).'", "먹을 거예요.", "먹ㄹ 거예요.", "먹 거예요."),
         mc("'I will go home.'", "집에 갈 거예요.", "집에 가을 거예요.", "집에 갔을 거예요."),
         order("I will study Korean next year.", "내년에 한국어를 공부할 거예요.")],
    ),
    point(
        "g2-03", 2, "-(으)ㄹ 수 있다 / 없다: can and cannot",
        "stem + (으)ㄹ 수 있어요 (can) · stem + (으)ㄹ 수 없어요 (cannot) · 못 + verb",
        "Ability and possibility use -(으)ㄹ 수 있어요; the negative is -(으)ㄹ 수 없어요. A shorter "
        "way to say 'cannot' is 못 before the verb: 못 가요 (I can't go). With 하다 verbs: 수영 못 해요.",
        [("저는 한국어를 읽을 수 있어요.", "I can read Korean."),
         ("오늘은 갈 수 없어요.", "I cannot go today."),
         ("저는 운전을 못 해요.", "I cannot drive.")],
        [mc("'I can swim (수영하다).'", "수영할 수 있어요.", "수영하 수 있어요.", "수영할 수 없어요."),
         mc("Which means 'I cannot eat'?", "못 먹어요.", "안 먹어요.", "먹을 수 있어요."),
         order("I can speak Korean a little.", "저는 한국어를 조금 할 수 있어요.")],
    ),
    point(
        "g2-04", 2, "-고 and -지만: and, but",
        "stem + 고 (and, then) · stem + 지만 (but)",
        "-고 joins two actions or qualities: 싸고 맛있어요 (cheap and tasty), 밥을 먹고 자요 (eat and "
        "then sleep). -지만 contrasts: 비싸지만 좋아요 (expensive but good). Both attach straight to "
        "the stem of any verb or adjective, present or past.",
        [("이 식당은 싸고 맛있어요.", "This restaurant is cheap and delicious."),
         ("숙제를 하고 잤어요.", "I did my homework and then slept."),
         ("한국어는 어렵지만 재미있어요.", "Korean is hard but fun.")],
        [mc("'It is small but pretty (예쁘다).'", "작지만 예뻐요.", "작고 예뻐요.", "작지만 예쁘지만."),
         mc("'I ate and then went out (나가다).'", "먹고 나갔어요.", "먹지만 나갔어요.", "먹어요 고 나갔어요."),
         order("The weather is cold but it is fine.", "날씨는 춥지만 괜찮아요.")],
    ),
    point(
        "g2-05", 2, "-아서 / -어서: because, and then",
        "stem + 아서 (ㅏ/ㅗ) · stem + 어서 (others) · 하다 → 해서",
        "-아서/어서 links a reason to its result: 바빠서 못 가요 (I'm busy, so I can't go). It also "
        "chains actions that belong together: 친구를 만나서 밥을 먹었어요 (I met a friend and ate "
        "with them). The first verb never takes a tense; never use it before a command.",
        [("배가 아파서 병원에 갔어요.", "My stomach hurt, so I went to the hospital."),
         ("늦어서 죄송합니다.", "I am sorry for being late."),
         ("시장에 가서 과일을 샀어요.", "I went to the market and bought fruit.")],
        [mc("'I am tired, so I will rest.' (피곤하다)", "피곤해서 쉴 거예요.", "피곤하서 쉴 거예요.", "피곤했어서 쉴 거예요."),
         mc("Which is correct?", "비가 와서 집에 있었어요.", "비가 왔어서 집에 있었어요.", "비가 오서 집에 있었어요."),
         order("I have no time, so I cannot go.", "시간이 없어서 못 가요.")],
    ),
    point(
        "g2-06", 2, "-(으)니까: so, because (with advice and commands)",
        "stem + 니까 (after a vowel) · stem + 으니까 (after a consonant)",
        "-(으)니까 also gives a reason, but unlike -아서/어서 it may be followed by a command or a "
        "suggestion, and it can carry a tense: 어제 비가 왔으니까 (because it rained yesterday). "
        "Typical use: 추우니까 코트를 입으세요 (it's cold, so wear a coat).",
        [("날씨가 추우니까 코트를 입으세요.", "It is cold, so wear a coat."),
         ("시간이 없으니까 빨리 가요.", "We have no time, so let's go quickly."),
         ("오늘은 바쁘니까 내일 만나요.", "I'm busy today, so let's meet tomorrow.")],
        [mc("Which fits before a command, 'please be quiet'?", "시끄러우니까 조용히 하세요.", "시끄러워서 조용히 하세요.", "시끄럽고 조용히 하세요."),
         mc("'It's late (늦다), so let's go home.'", "늦었으니까 집에 가요.", "늦어서 집에 가요.", "늦으니까요 집에 가요."),
         order("It is expensive, so don't buy it.", "비싸니까 사지 마세요.")],
    ),
    point(
        "g2-07", 2, "-아 / -어 주세요: doing something for someone",
        "stem + 아/어 주세요 (please do for me) · 아/어 줬어요 (did for me) · 드리다 for seniors",
        "Add 주다 to a verb to show that the action is done as a favour: 도와주세요 (please help me), "
        "친구가 사 줬어요 (a friend bought it for me). When the receiver deserves respect, use 드리다 "
        "instead of 주다: 할머니께 읽어 드렸어요.",
        [("창문을 열어 주세요.", "Please open the window."),
         ("친구가 사진을 찍어 줬어요.", "A friend took a photo for me."),
         ("부모님께 선물을 사 드렸어요.", "I bought a present for my parents.")],
        [mc("'Please help me.' (돕다 → 도와)", "도와주세요.", "돕아 주세요.", "도우세요 주세요."),
         mc("Polite 'I will do it for you' to a senior:", "해 드릴게요.", "해 줄게요.", "하 드릴게요."),
         order("Please say it once more.", "다시 한번 말해 주세요.")],
    ),
    point(
        "g2-08", 2, "-(으)면: if, when",
        "stem + 면 (after a vowel) · stem + 으면 (after a consonant)",
        "-(으)면 makes a condition: 시간이 있으면 (if you have time), 봄이 오면 (when spring comes). "
        "The main clause follows. 'If you want' is 원하면; 'if it is a noun' is 이면/면.",
        [("시간이 있으면 같이 가요.", "If you have time, let's go together."),
         ("비가 오면 집에 있을 거예요.", "If it rains, I will stay home."),
         ("돈이 많으면 여행을 할 거예요.", "If I have a lot of money, I will travel.")],
        [mc("'If you eat (먹다) too much'", "너무 많이 먹으면", "너무 많이 먹면", "너무 많이 먹어면"),
         mc("'When spring comes (오다)'", "봄이 오면", "봄이 오으면", "봄이 와면"),
         order("If it is cheap, I will buy it.", "싸면 살 거예요.")],
    ),
    point(
        "g2-09", 2, "-아/어 보다 and -아/어야 하다: try, must",
        "stem + 아/어 보세요 (try it) · 아/어 봤어요 (have tried) · 아/어야 해요 (must)",
        "보다 after a verb means 'try doing': 먹어 보세요 (try eating it), 한국에 가 봤어요 (I have "
        "been to Korea). 하다 after -아/어야 means 'have to': 공부해야 해요 (I must study). The "
        "negative 'need not' is 안 해도 돼요.",
        [("이 김치를 먹어 보세요.", "Try this kimchi."),
         ("제주도에 가 봤어요?", "Have you been to Jeju Island?"),
         ("내일 일찍 일어나야 해요.", "I have to get up early tomorrow.")],
        [mc("'Try listening (듣다 → 들어).'", "들어 보세요.", "듣어 보세요.", "들 보세요."),
         mc("'I must go now.'", "지금 가야 해요.", "지금 가 봐야요.", "지금 가야 봐요."),
         order("I have tried Korean food.", "한국 음식을 먹어 봤어요.")],
    ),
    point(
        "g2-10", 2, "-(으)ㄹ까요? and -(으)ㅂ시다: shall we? let's",
        "stem + (으)ㄹ까요? (shall we / I wonder) · stem + (으)ㅂ시다 (let's) · -아/어요 also works",
        "-(으)ㄹ까요? offers or wonders: 같이 갈까요? (shall we go together?), 비가 올까요? (will it "
        "rain, I wonder?). -(으)ㅂ시다 proposes firmly: 갑시다 (let's go). In everyday polite talk "
        "-아/어요 is softer: 같이 가요 (let's go).",
        [("같이 점심 먹을까요?", "Shall we have lunch together?"),
         ("내일 몇 시에 만날까요?", "What time shall we meet tomorrow?"),
         ("시작합시다!", "Let's begin!")],
        [mc("'Shall we sit (앉다) here?'", "여기 앉을까요?", "여기 앉까요?", "여기 앉아요까?"),
         mc("'Let's go (가다)' in the 읍시다 form:", "갑시다", "가읍시다", "갔시다"),
         order("Shall we watch a movie together?", "같이 영화를 볼까요?")],
    ),
]
