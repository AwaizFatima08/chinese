"""French grammar, level B1. See grammar_lib.py for the helpers."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "f3-01", 3, "The imperfect (imparfait)",
        "nous-form minus -ons + ais · ais · ait · ions · iez · aient  ·  être: j'étais",
        "The imperfect describes the past as a background: how things were, what you used to do, "
        "what was going on. To form it, take the nous form of the present, remove -ons and add the endings: "
        "nous parlons becomes je parlais. Only être is different: j'étais.",
        [("Quand j'étais petit, j'habitais à Lahore.", "When I was little, I lived in Lahore."),
         ("Il pleuvait tous les jours.", "It rained every day."),
         ("Nous mangions ensemble le dimanche.", "We used to eat together on Sundays."),
         ("Elle était très contente.", "She was very happy.")],
        [mc("'When I was a child, I played outside.'",
            "Quand j'étais enfant, je jouais dehors.",
            "Quand j'étais enfant, je jouait dehors.",
            "Quand j'étais enfant, je joue dehors."),
         mc("'We used to live in Paris.'",
            "Nous habitions à Paris.",
            "Nous habitiens à Paris.",
            "Nous habitons à Paris."),
         order("She was very tired.", "Elle était très fatiguée.")],
    ),
    point(
        "f3-02", 3, "Passé composé or imparfait?",
        "passé composé = event that happened  ·  imparfait = background, habit, description",
        "Use the passé composé for a single action that happened and is finished. Use the imparfait for the "
        "scene around it: the weather, how people felt, what was going on or what used to happen. "
        "Often the two meet in one sentence: a long background and a short event.",
        [("Il pleuvait quand je suis sorti.", "It was raining when I went out."),
         ("Hier, j'ai mangé une pizza.", "Yesterday I ate a pizza."),
         ("Elle dormait quand le téléphone a sonné.", "She was sleeping when the phone rang."),
         ("Quand j'étais petit, je regardais la télé le soir.", "When I was little, I watched TV in the evening.")],
        [mc("Choose the right verb: 'Hier, nous ... au cinéma.' (we went)",
            "sommes allés", "allions", "allons"),
         mc("Choose the right verb: 'Quand je suis arrivé, il ... beau.' (the weather was nice)",
            "faisait", "a fait", "fait"),
         order("I was cooking when he arrived.", "Je cuisinais quand il est arrivé.")],
    ),
    point(
        "f3-03", 3, "Indirect object pronouns: lui, leur, me, te",
        "me · te · lui · nous · vous · leur  (before the verb)",
        "Many verbs take à + a person: parler à, donner à, téléphoner à, dire à. "
        "Replace the à + person with me, te, lui (him or her), nous, vous or leur (them). "
        "The pronoun goes before the verb. Lui is used for both he and she.",
        [("Je lui parle tous les jours.", "I talk to him (or her) every day."),
         ("Elle nous donne un cadeau.", "She gives us a present."),
         ("Je leur téléphone ce soir.", "I am phoning them tonight."),
         ("Il te dit la vérité.", "He tells you the truth.")],
        [mc("'I am talking to my sister.'",
            "Je lui parle.", "Je la parle.", "Je parle lui."),
         mc("'We give them a book.'",
            "Nous leur donnons un livre.", "Nous les donnons un livre.", "Nous donnons leur un livre."),
         order("She gives me a book.", "Elle me donne un livre.")],
    ),
    point(
        "f3-04", 3, "The pronouns y and en",
        "y = à / dans / chez + place or thing  ·  en = de + thing, or a quantity",
        "Y replaces a place with à, dans or chez: j'y vais means I go there. En replaces something with de, "
        "or a quantity: j'en veux means I want some. Both go before the verb. "
        "With a number, keep the number: j'en ai deux.",
        [("Tu vas à la poste ? Oui, j'y vais.", "Are you going to the post office? Yes, I am going there."),
         ("Elle y habite depuis deux ans.", "She has lived there for two years."),
         ("Tu veux du café ? Oui, j'en veux.", "Do you want some coffee? Yes, I want some."),
         ("J'en ai deux.", "I have two of them.")],
        [mc("'I am going there tomorrow.'",
            "J'y vais demain.", "Je vais y demain.", "J'en vais demain."),
         mc("'Do you want some bread? Yes, I want some.'",
            "Oui, j'en veux.", "Oui, j'y veux.", "Oui, je veux en."),
         order("She lives there with her family.", "Elle y habite avec sa famille.")],
    ),
    point(
        "f3-05", 3, "The simple future",
        "infinitive + ai · as · a · ons · ez · ont  ·  irregular stems: ser-, aur-, ir-, fer-, pourr-, verr-",
        "The simple future says what will happen. Take the infinitive (drop the final -e of -re verbs) and add "
        "the endings -ai, -as, -a, -ons, -ez, -ont (like avoir): je parlerai, nous finirons. A few common verbs have a special stem: "
        "être becomes ser-, avoir becomes aur-, aller becomes ir-, faire becomes fer-, pouvoir becomes pourr-.",
        [("Demain, je travaillerai à la maison.", "Tomorrow I will work at home."),
         ("Nous irons à Lyon en juillet.", "We will go to Lyon in July."),
         ("Il fera beau ce week-end.", "The weather will be nice this weekend."),
         ("Tu seras content de le voir.", "You will be glad to see him.")],
        [mc("'We will go to Paris.'",
            "Nous irons à Paris.", "Nous allerons à Paris.", "Nous irions à Paris."),
         mc("'She will have time.'",
            "Elle aura le temps.", "Elle avra le temps.", "Elle aurait le temps."),
         order("We will eat at the restaurant.", "Nous mangerons au restaurant.")],
    ),
    point(
        "f3-06", 3, "The conditional: polite requests and wishes",
        "future stem + ais · ais · ait · ions · iez · aient",
        "The conditional uses the same stem as the future with the endings of the imperfect. "
        "It makes requests polite and expresses wishes and advice: je voudrais (I would like), "
        "j'aimerais (I would love to), tu devrais (you should), pourriez-vous (could you).",
        [("Je voudrais un café, s'il vous plaît.", "I would like a coffee, please."),
         ("Pourriez-vous m'aider ?", "Could you help me?"),
         ("J'aimerais visiter Paris.", "I would love to visit Paris."),
         ("Tu devrais dormir un peu.", "You should sleep a little.")],
        [mc("How do you politely ask for water?",
            "Je voudrais de l'eau, s'il vous plaît.",
            "Je veux de l'eau.",
            "Je voudrait de l'eau, s'il vous plaît."),
         mc("'You should rest.'",
            "Tu devrais te reposer.", "Tu devras te reposer.", "Tu devais te reposer."),
         order("I would love to travel in France.", "J'aimerais voyager en France.")],
    ),
    point(
        "f3-07", 3, "Relative pronouns: qui, que, où",
        "qui = subject  ·  que (qu') = object  ·  où = place or time",
        "A relative pronoun joins two ideas. Qui replaces the subject and is followed by a verb: "
        "l'ami qui habite ici. Que replaces the object and is followed by a subject: le livre que je lis. "
        "Où replaces a place or a time: la ville où je travaille.",
        [("J'ai un ami qui habite à Lyon.", "I have a friend who lives in Lyon."),
         ("Le film que j'ai vu hier était drôle.", "The film that I saw yesterday was funny."),
         ("La ville où je travaille est grande.", "The city where I work is big."),
         ("C'est le restaurant où nous mangeons souvent.", "This is the restaurant where we often eat.")],
        [mc("'The woman who lives here is kind.'",
            "La femme qui habite ici est gentille.",
            "La femme que habite ici est gentille.",
            "La femme où habite ici est gentille."),
         mc("'The book that I am reading is long.'",
            "Le livre que je lis est long.",
            "Le livre qui je lis est long.",
            "Le livre où je lis est long."),
         order("This is the city where I live.", "C'est la ville où j'habite.")],
    ),
    point(
        "f3-08", 3, "Adverbs in -ment and the superlative",
        "feminine adjective + -ment  ·  le / la / les plus (moins) + adjective",
        "Most adverbs are made from the feminine adjective plus -ment: lent, lente, lentement. "
        "The superlative says the most or the least: le plus grand, la moins chère. "
        "Two forms are irregular: bon becomes le meilleur (the best), and bien becomes le mieux.",
        [("Elle parle lentement.", "She speaks slowly."),
         ("Heureusement, il fait beau.", "Luckily, the weather is nice."),
         ("Karachi est la plus grande ville du Pakistan.", "Karachi is the biggest city in Pakistan."),
         ("C'est le meilleur gâteau de la ville.", "It is the best cake in the town.")],
        [mc("How do you form the adverb from 'lent' (slow)?",
            "lentement", "lentment", "lentiment"),
         mc("'She is the tallest girl in the class.'",
            "Elle est la plus grande de la classe.",
            "Elle est le plus grande de la classe.",
            "Elle est la plus grand de la classe."),
         order("This is the best cake.", "C'est le meilleur gâteau.")],
    ),
    point(
        "f3-09", 3, "si clauses",
        "si + présent → futur  ·  si + imparfait → conditionnel",
        "After si (if), never use the future or the conditional. For something real or likely, use "
        "si + present, then the future: s'il pleut, je resterai. For something unlikely or imaginary, "
        "use si + imperfect, then the conditional: si j'avais le temps, je voyagerais. "
        "Si becomes s' before il and ils.",
        [("S'il pleut, nous resterons à la maison.", "If it rains, we will stay at home."),
         ("Si tu veux, on peut partir.", "If you want, we can leave."),
         ("Si j'avais plus de temps, je voyagerais.", "If I had more time, I would travel."),
         ("Si elle était ici, elle nous aiderait.", "If she were here, she would help us.")],
        [mc("'If it rains tomorrow, I will stay home.'",
            "S'il pleut demain, je resterai à la maison.",
            "S'il pleuvra demain, je resterai à la maison.",
            "S'il pleuvrait demain, je resterai à la maison."),
         mc("'If I were rich, I would travel.'",
            "Si j'étais riche, je voyagerais.",
            "Si je serais riche, je voyagerais.",
            "Si j'étais riche, je voyageais."),
         order("I will be happy if you come.", "Je serai content si tu viens.")],
    ),
    point(
        "f3-10", 3, "Negation: ne … jamais, plus, rien, personne",
        "ne + verb + jamais (never) · plus (no more) · rien (nothing) · personne (nobody)",
        "Like ne … pas, these negatives wrap around the verb: ne before it, the second word after it. "
        "In the passé composé they wrap around the auxiliary: je n'ai rien mangé. "
        "The exception is personne, which comes after the participle: je n'ai vu personne. "
        "Never add pas to them.",
        [("Il ne boit jamais de café.", "He never drinks coffee."),
         ("Nous n'avons plus de pain.", "We have no more bread."),
         ("Elle ne dit rien.", "She says nothing."),
         ("Je n'ai vu personne dans la rue.", "I saw nobody in the street.")],
        [mc("'I never watch TV.'",
            "Je ne regarde jamais la télé.",
            "Je regarde ne jamais la télé.",
            "Je ne regarde pas jamais la télé."),
         mc("'There is no more milk.'",
            "Il n'y a plus de lait.",
            "Il n'y a plus du lait.",
            "Il y a ne plus de lait."),
         order("She never eats fish.", "Elle ne mange jamais de poisson.")],
    ),
    point(
        "f3-11", 3, "Verbs followed by à or de + infinitive",
        "verb + à + infinitive  ·  verb + de + infinitive  ·  vouloir, pouvoir, aimer + infinitive",
        "Some verbs need a small word before a second verb, and you must learn which one. "
        "À: apprendre à, commencer à, continuer à, aider à. "
        "De: décider de, essayer de, arrêter de, finir de, oublier de. "
        "Vouloir, pouvoir, devoir and aimer need nothing.",
        [("J'apprends à nager.", "I am learning to swim."),
         ("Il commence à pleuvoir.", "It is starting to rain."),
         ("J'ai décidé de partir.", "I have decided to leave."),
         ("Elle a oublié de fermer la porte.", "She forgot to close the door.")],
        [mc("'I am learning to cook.'",
            "J'apprends à cuisiner.", "J'apprends de cuisiner.", "J'apprends cuisiner."),
         mc("'He has stopped working.'",
            "Il a arrêté de travailler.", "Il a arrêté à travailler.", "Il a arrêté travailler."),
         order("We are trying to understand this sentence.", "Nous essayons de comprendre cette phrase.")],
    ),
    point(
        "f3-12", 3, "First steps with the subjunctive",
        "il faut que · je veux que · je suis content que + subjunctive  ·  ils-stem + e · es · e · ions · iez · ent",
        "The subjunctive is a verb form used after expressions of necessity, wish or feeling: il faut que, "
        "je veux que, je suis content que. For most verbs, take the ils form, remove -ent and add the endings: "
        "ils finissent becomes que nous finissions. Irregular: être (que je sois), avoir (que j'aie), "
        "aller (que j'aille), faire (que je fasse). If both verbs have the same subject, use the infinitive instead.",
        [("Il faut que tu viennes demain.", "You must come tomorrow."),
         ("Je veux que tu sois à l'heure.", "I want you to be on time."),
         ("Il faut que nous finissions avant midi.", "We must finish before noon."),
         ("Elle est contente que nous soyons là.", "She is glad that we are here.")],
        [mc("'You must come tomorrow.'",
            "Il faut que tu viennes demain.",
            "Il faut que tu viens demain.",
            "Il faut que tu viendras demain."),
         mc("'I want you to be on time.'",
            "Je veux que tu sois à l'heure.",
            "Je veux que tu es à l'heure.",
            "Je veux que tu seras à l'heure."),
         order("We must finish today.", "Il faut que nous finissions aujourd'hui.")],
    ),
]
