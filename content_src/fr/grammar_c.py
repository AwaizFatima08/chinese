"""French grammar, levels C1 (5) and C2 (6). See grammar_lib.py for the helpers."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "f5-01", 5, "The past subjunctive",
        "que + subjunctive of avoir / être + past participle: que j'aie fini · que tu sois venu",
        "Use the past subjunctive after the same triggers as the present subjunctive (regret, doubt, "
        "bien que, il faut que) when the action is already finished. The present subjunctive means "
        "'at the same time or later'; the past subjunctive means 'before'. Choose avoir or être as in the passé composé.",
        [("Je suis content que tu aies réussi.", "I am glad that you passed."),
         ("Elle regrette que nous n'ayons pas pu venir.", "She is sorry that we could not come."),
         ("Il faut que nous ayons fini avant midi.", "We must have finished before noon."),
         ("Bien qu'il soit parti tôt, il est arrivé en retard.", "Although he left early, he arrived late.")],
        [mc("'I am glad that you passed the exam.'", "Je suis content que tu aies réussi l'examen.",
            "Je suis content que tu as réussi l'examen.", "Je suis content que tu réussisses l'examen."),
         mc("'She doubts that we arrived on time.'", "Elle doute que nous soyons arrivés à l'heure.",
            "Elle doute que nous avons arrivé à l'heure.", "Elle doute que nous sommes arrivés à l'heure."),
         order("I regret that she could not come.", "Je regrette qu'elle n'ait pas pu venir.")],
    ),
    point(
        "f5-02", 5, "The passé simple (for reading)",
        "parler → il parla, ils parlèrent · finir → il finit, ils finirent · être → il fut · avoir → il eut · faire → il fit",
        "The passé simple is the past tense of novels, history books and fairy tales. People do not use it in "
        "speech, so you only need to recognise it, mostly in the 3rd person. -er verbs take -a / -èrent; "
        "most other verbs take -it / -irent; a few are irregular (fut, eut, fit).",
        [("Elle ouvrit la fenêtre et regarda la rue.", "She opened the window and looked at the street."),
         ("Ils arrivèrent à Paris le soir.", "They arrived in Paris in the evening."),
         ("Il fut très surpris.", "He was very surprised."),
         ("Le roi fit construire un grand château.", "The king had a large castle built.")],
        [mc("Which form means 'she spoke' in a novel?", "Elle parla.", "Elle parlit.", "Elle parlât."),
         mc("Which is the passé simple of 'ils finissent'?", "Ils finirent.", "Ils finissèrent.", "Ils finissaient."),
         order("She opened the door and went in.", "Elle ouvrit la porte et entra.")],
    ),
    point(
        "f5-03", 5, "Concession and purpose: bien que, afin que, à moins que",
        "bien que / quoique / afin que / pour que / à moins que + subjunctive",
        "Bien que and quoique mean 'although'; afin que and pour que mean 'so that'; à moins que means 'unless'. "
        "All of them need the subjunctive. After à moins que, formal writing adds a small ne that is not negative: "
        "à moins qu'il ne pleuve. If the subject stays the same, use afin de + infinitive instead.",
        [("Bien qu'il soit fatigué, il continue à travailler.", "Although he is tired, he keeps working."),
         ("Je t'explique afin que tu comprennes.", "I am explaining so that you understand."),
         ("Nous irons à la plage, à moins qu'il ne pleuve.", "We will go to the beach unless it rains."),
         ("Quoiqu'elle ait peu de temps, elle nous aide.", "Although she has little time, she helps us.")],
        [mc("'Although it is cold, we are going out.'", "Bien qu'il fasse froid, nous sortons.",
            "Bien qu'il fait froid, nous sortons.", "Bien qu'il faisait froid, nous sortons."),
         mc("'I speak slowly so that you understand.'", "Je parle lentement afin que tu comprennes.",
            "Je parle lentement afin que tu comprends.", "Je parle lentement afin de tu comprendre."),
         order("We will go out unless it rains.", "Nous sortirons à moins qu'il ne pleuve.")],
    ),
    point(
        "f5-04", 5, "Formal written style: nominalisation",
        "verb → noun: augmenter → l'augmentation · arriver → l'arrivée · décider → la décision",
        "Formal French, such as reports and newspapers, often turns a verb into a noun. 'Prices are rising' "
        "becomes 'the rise in prices'. The noun becomes the subject, and the sentence feels shorter and more serious. "
        "Learn the noun together with its verb.",
        [("L'augmentation des prix inquiète les familles.", "The rise in prices worries families."),
         ("L'arrivée du directeur a surpris tout le monde.", "The director's arrival surprised everyone."),
         ("La découverte de ce médicament a changé la médecine.", "The discovery of this medicine changed medicine."),
         ("Nous demandons la réduction des coûts.", "We are asking for a reduction in costs.")],
        [mc("Which is the more formal, written version of 'Les prix augmentent, donc les gens sont inquiets' ?",
            "L'augmentation des prix inquiète les gens.", "Les prix augmentent et les gens s'inquiètent.",
            "Parce que les prix augmentent, les gens ont peur."),
         mc("Which noun means 'arrival'?", "l'arrivée", "l'arrivement", "l'arrivation"),
         order("The reduction of costs worries the company.", "La réduction des coûts inquiète l'entreprise.")],
    ),
    point(
        "f5-05", 5, "Highlighting with c'est … qui / que",
        "c'est + word + qui (subject) · c'est + word + que (object, time, place)",
        "To stress one part of a sentence, put it between c'est and qui or que. Use qui when the highlighted word "
        "is the subject, and que for an object, a time or a place. With qui the verb agrees with the highlighted "
        "word: c'est moi qui ai fermé la porte. Use ce sont before a plural noun.",
        [("C'est Marie qui a téléphoné.", "It is Marie who called."),
         ("C'est ce livre que je cherche.", "It is this book that I am looking for."),
         ("C'est moi qui ai fermé la porte.", "It is I who closed the door."),
         ("C'est demain que nous partons.", "It is tomorrow that we leave.")],
        [mc("'It is Paul who is leaving tomorrow.'", "C'est Paul qui part demain.",
            "C'est Paul que part demain.", "C'est Paul qui il part demain."),
         mc("'It is this song that I like.'", "C'est cette chanson que j'aime.",
            "C'est cette chanson qui j'aime.", "Ce sont cette chanson que j'aime."),
         order("It is my sister who lives in Lyon.", "C'est ma sœur qui habite à Lyon.")],
    ),
    point(
        "f5-06", 5, "The future perfect (futur antérieur)",
        "future of avoir / être + past participle: j'aurai fini · elle sera partie",
        "The futur antérieur shows an action that will already be finished before another future moment. It often "
        "follows quand, dès que or lorsque and is paired with a simple future. It can also express a guess about the "
        "past: il aura oublié = he has probably forgotten.",
        [("Quand j'aurai fini, je t'appellerai.", "When I have finished, I will call you."),
         ("Elle sera partie avant midi.", "She will have left before noon."),
         ("Quand elle aura lu ce livre, elle te le prêtera.", "When she has read this book, she will lend it to you."),
         ("Il aura oublié son téléphone.", "He has probably forgotten his phone.")],
        [mc("'When I have finished, I will call you.'", "Quand j'aurai fini, je t'appellerai.",
            "Quand j'avais fini, je t'appellerai.", "Quand j'aurais fini, je t'appellerai."),
         mc("'They will have arrived by tonight.'", "Ils seront arrivés avant ce soir.",
            "Ils auront arrivé avant ce soir.", "Ils seraient arrivés avant ce soir."),
         order("As soon as we have arrived, we will eat.", "Dès que nous serons arrivés, nous mangerons.")],
    ),
    point(
        "f5-07", 5, "Sequence of tenses in reported speech",
        "main verb in the past: présent → imparfait · passé composé → plus-que-parfait · futur → conditionnel",
        "When the introducing verb is in the past (il a dit que, elle pensait que), the verb that follows moves one "
        "step back in time. Time words change too: demain becomes le lendemain, hier becomes la veille, "
        "aujourd'hui becomes ce jour-là.",
        [("Elle a dit qu'elle était fatiguée.", "She said that she was tired."),
         ("Il m'a répondu qu'il avait déjà mangé.", "He answered me that he had already eaten."),
         ("Ils ont annoncé qu'ils viendraient le lendemain.", "They announced that they would come the next day."),
         ("Tu as promis que tu m'appellerais.", "You promised that you would call me.")],
        [mc("She said: 'I am tired.'", "Elle a dit qu'elle était fatiguée.",
            "Elle a dit qu'elle avait été fatiguée.", "Elle a dit qu'elle serait fatiguée."),
         mc("'He said that he would come the next day.'", "Il a dit qu'il viendrait le lendemain.",
            "Il a dit qu'il viendra le lendemain.", "Il a dit qu'il venait le lendemain."),
         order("He told me that he had already eaten.", "Il m'a dit qu'il avait déjà mangé.")],
    ),
    point(
        "f5-08", 5, "Infinitive constructions: après avoir, avant de, sans",
        "après avoir / être + participle · avant de + infinitive · sans + infinitive",
        "French often avoids a full clause by using an infinitive when both actions have the same subject. After "
        "après use avoir or être plus the past participle. After avant de and sans use the plain infinitive. Never "
        "say après + infinitive alone or avant + infinitive.",
        [("Après avoir mangé, nous sommes sortis.", "After eating, we went out."),
         ("Après être arrivée, elle a téléphoné à sa mère.", "After arriving, she called her mother."),
         ("Avant de partir, ferme la fenêtre.", "Before leaving, close the window."),
         ("Il est parti sans dire au revoir.", "He left without saying goodbye.")],
        [mc("'After finishing work, I went home.'", "Après avoir fini le travail, je suis rentré.",
            "Après finir le travail, je suis rentré.", "Après de finir le travail, je suis rentré."),
         mc("'Before leaving, call me.'", "Avant de partir, appelle-moi.",
            "Avant partir, appelle-moi.", "Avant que partir, appelle-moi."),
         order("She left without saying a word.", "Elle est partie sans dire un mot.")],
    ),
    point(
        "f6-01", 6, "Dislocation and emphasis",
        "Ce film, je l'ai vu · Elle est gentille, ta cousine · Des livres, j'en ai",
        "In spoken French, and in lively writing, you often put a word first or last and repeat it with a pronoun. "
        "This sets the topic and adds emphasis. The pronoun must match the word: le, la, les for a definite object, "
        "en for des or du, and elle or il for a subject placed at the end.",
        [("Cette chanson, je l'adore.", "I love this song."),
         ("Elle est gentille, ta cousine.", "She is kind, your cousin."),
         ("Moi, je préfère le thé.", "Me, I prefer tea."),
         ("Des livres, j'en ai beaucoup.", "Books, I have a lot of them.")],
        [mc("'I have already read this book', with the book placed first.", "Ce livre, je l'ai déjà lu.",
            "Ce livre, j'ai déjà lu.", "Ce livre, je lui ai déjà lu."),
         mc("'I have lots of books.' Choose the pronoun: Des livres, ... beaucoup.", "j'en ai", "je les ai", "j'y ai"),
         order("This film, I have already seen it.", "Ce film, je l'ai déjà vu.")],
    ),
    point(
        "f6-02", 6, "Register: tu or vous, formal and familiar",
        "tu = friends, family, children · vous = strangers, work, one person with respect, or several people",
        "Choosing tu or vous shows your relationship. Use vous with strangers, older people and in most jobs, and "
        "always with several people. Use tu with friends, family and children. The whole sentence changes with the "
        "register: Salut, ça va ? is familiar, Bonjour, comment allez-vous ? is formal. If unsure, start with vous.",
        [("Tu viens avec nous ce soir ?", "Are you coming with us tonight?"),
         ("Excusez-moi, pouvez-vous répéter ?", "Excuse me, can you repeat that?"),
         ("Salut, ça va ?", "Hi, how are you?"),
         ("Bonjour madame, comment allez-vous ?", "Good morning, madam, how are you?")],
        [mc("You meet your new manager. Which greeting fits?", "Bonjour monsieur, comment allez-vous ?",
            "Salut monsieur, comment vas-tu ?", "Bonjour monsieur, comment vas-tu ?"),
         mc("Which word is informal for 'job' or 'work'?", "le boulot", "le travail", "l'emploi"),
         order("Could you help me carry these suitcases?", "Pourriez-vous m'aider à porter ces valises ?")],
    ),
    point(
        "f6-03", 6, "Hedging and nuance",
        "il me semble que · je dirais que · plutôt · un peu · le conditional of doubt",
        "Native speakers soften opinions to sound polite and careful. Use il me semble que, j'ai l'impression que "
        "or je dirais que, and small words such as plutôt, un peu and non ? at the end. The conditional also marks "
        "news that is not confirmed: il y aurait = there are said to be.",
        [("J'ai l'impression que tu es fatigué.", "I get the impression that you are tired."),
         ("Je dirais que c'est un peu cher.", "I would say that it is a bit expensive."),
         ("Ce film est plutôt long, non ?", "This film is rather long, isn't it?"),
         ("Selon la radio, il y aurait du verglas ce soir.", "According to the radio, there may be black ice tonight.")],
        [mc("Which is the softest way to say 'It is too expensive'?", "Je dirais que c'est un peu trop cher.",
            "C'est trop cher.", "C'est beaucoup trop cher !"),
         mc("Which sentence reports a rumour, not a fact?", "Il y aurait du monde à la fête.",
            "Il y a du monde à la fête.", "Il y avait du monde à la fête."),
         order("It seems to me that you are right.", "Il me semble que tu as raison.")],
    ),
    point(
        "f6-04", 6, "Fixed expressions and idioms",
        "il pleut des cordes · poser un lapin · coûter les yeux de la tête · avoir le cafard",
        "Idioms cannot be translated word for word, so learn each one as a block. They are common in conversation "
        "and in the press. Most keep a fixed form: you can change the verb tense or the person, but not the "
        "nouns inside.",
        [("Il pleut des cordes.", "It is pouring with rain."),
         ("Elle m'a posé un lapin.", "She stood me up."),
         ("Ce sac coûte les yeux de la tête.", "This bag costs a fortune."),
         ("J'ai le cafard aujourd'hui.", "I feel down today.")],
        [mc("Which expression means 'It is raining heavily'?", "Il pleut des cordes.",
            "Il pleut des chiens.", "Il pleut des chats et des chiens."),
         mc("What does 'avoir le cafard' mean?", "To feel sad", "To be afraid of insects", "To be very hungry"),
         order("This bag costs a fortune.", "Ce sac coûte les yeux de la tête.")],
    ),
    point(
        "f6-05", 6, "Word building: prefixes and suffixes",
        "re- again · in- / im- / il- / ir- not · -eur person who · -erie shop or place · -able can be",
        "Prefixes and suffixes let you guess new words. re- means again (refaire). in- means not, but it becomes "
        "im- before b, m, p (impossible), il- before l (illisible) and ir- before r (irréel). The ending -eur makes "
        "a person (chanteur) and -erie names a shop (boulangerie).",
        [("Cette règle est inutile.", "This rule is useless."),
         ("Elle a refait son travail.", "She redid her work."),
         ("Nous allons à la boulangerie.", "We are going to the bakery."),
         ("Ce texte est illisible.", "This text is illegible.")],
        [mc("What is the opposite of 'possible'?", "impossible", "inpossible", "dispossible"),
         mc("A shop where you buy bread:", "une boulangerie", "un boulanger", "une boulangère"),
         order("I have to redo my work.", "Je dois refaire mon travail.")],
    ),
    point(
        "f6-06", 6, "Indicative or subjunctive? Choosing the mood",
        "certainty → indicative · doubt, wish, emotion, necessity → subjunctive",
        "Ask yourself: is the speaker presenting a fact, or a doubt, wish or feeling? Facts and certainty take the "
        "indicative (je sais que, il est évident que, je pense que). Doubt and negation of opinion take the "
        "subjunctive (je doute que, je ne pense pas que). Strict grammar also puts après que in the indicative.",
        [("Je sais qu'elle est ici.", "I know that she is here."),
         ("Je doute qu'il soit là.", "I doubt that he is there."),
         ("Je ne pense pas que ce soit vrai.", "I do not think that it is true."),
         ("Après qu'il est parti, nous avons mangé.", "After he left, we ate.")],
        [mc("'It is obvious that she is right.'", "Il est évident qu'elle a raison.",
            "Il est évident qu'elle ait raison.", "Il est évident qu'elle aurait raison."),
         mc("'I do not think that it is true.'", "Je ne pense pas que ce soit vrai.",
            "Je ne pense pas que c'est vrai.", "Je ne pense pas que ce sera vrai."),
         order("I doubt that he is there.", "Je doute qu'il soit là.")],
    ),
]
