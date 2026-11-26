"""French grammar, level A2. See grammar_lib.py for the helpers."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "f2-01", 2, "Partitive articles: du, de la, des and de",
        "du (masc.) · de la (fem.) · de l' (vowel) · des (plural)  ·  after a negative or a quantity: de / d'",
        "Use the partitive for an amount you cannot count, or an unspecified number: 'some bread', 'some water', 'some apples'. "
        "In English we often leave 'some' out, but French needs the article. After a negative (pas de) and after words of "
        "quantity (beaucoup de, un peu de) it becomes just de, or d' before a vowel.",
        [("Je mange du pain.", "I eat (some) bread."),
         ("Elle boit de l'eau.", "She drinks (some) water."),
         ("Nous achetons des pommes.", "We buy (some) apples."),
         ("Je ne mange pas de viande.", "I do not eat meat.")],
        [mc("'I drink some milk.' (le lait)", "Je bois du lait.", "Je bois de la lait.", "Je bois de lait."),
         mc("'I don't want any coffee.'", "Je ne veux pas de café.", "Je ne veux pas du café.", "Je ne veux pas de le café."),
         mc("'There is a lot of traffic.'", "Il y a beaucoup de circulation.", "Il y a beaucoup de la circulation.", "Il y a beaucoup du circulation."),
         order("She eats some rice.", "Elle mange du riz.")],
    ),
    point(
        "f2-02", 2, "Verbs in -ir and -re",
        "finir: je finis · tu finis · il finit · nous finissons · vous finissez · ils finissent  ·  vendre: je vends · tu vends · il vend · nous vendons · vous vendez · ils vendent",
        "Many verbs end in -ir (finir, choisir) or -re (vendre, attendre, répondre). For -ir verbs like finir, the plural adds -iss-: "
        "nous finissons, ils finissent. For -re verbs remove -re and add -s, -s, nothing, -ons, -ez, -ent. "
        "Note that il vend has no ending at all.",
        [("Je finis mon travail à six heures.", "I finish my work at six o'clock."),
         ("Nous choisissons un cadeau.", "We are choosing a present."),
         ("Il vend des légumes au marché.", "He sells vegetables at the market."),
         ("Elles attendent le bus.", "They are waiting for the bus.")],
        [mc("'We finish at five.'", "Nous finissons à cinq heures.", "Nous finons à cinq heures.", "Nous finissez à cinq heures."),
         mc("'He waits for his sister.'", "Il attend sa sœur.", "Il attende sa sœur.", "Il attends sa sœur."),
         mc("'You (plural) choose the red one.'", "Vous choisissez le rouge.", "Vous choisisez le rouge.", "Vous choisissent le rouge."),
         order("They sell fruit.", "Ils vendent des fruits.")],
    ),
    point(
        "f2-03", 2, "vouloir, pouvoir, devoir and polite requests",
        "je veux · je peux · je dois  ·  nous voulons · nous pouvons · nous devons  ·  ils veulent · ils peuvent · ils doivent  ·  je voudrais",
        "vouloir (to want), pouvoir (can) and devoir (must) are irregular but extremely useful. They are followed by an infinitive: "
        "je veux partir, je peux venir, je dois travailler. To ask politely, use je voudrais ('I would like') instead of je veux, "
        "and add s'il vous plaît.",
        [("Je veux apprendre le français.", "I want to learn French."),
         ("Pouvez-vous répéter, s'il vous plaît ?", "Can you repeat, please?"),
         ("Nous devons partir à huit heures.", "We must leave at eight o'clock."),
         ("Je voudrais un café, s'il vous plaît.", "I would like a coffee, please.")],
        [mc("Which is the polite way to order tea?", "Je voudrais un thé, s'il vous plaît.", "Je veux un thé.", "Je voulez un thé, s'il vous plaît."),
         mc("'They must leave.'", "Ils doivent partir.", "Ils doit partir.", "Ils dovent partir."),
         mc("'You (formal) can come tomorrow.'", "Vous pouvez venir demain.", "Vous pouvons venir demain.", "Vous peut venir demain."),
         order("We can speak French.", "Nous pouvons parler français.")],
    ),
    point(
        "f2-04", 2, "The passé composé with avoir",
        "avoir (present) + past participle  ·  -er → é · -ir → i · -re → u",
        "The passé composé says what happened and is finished. Take the present of avoir and add the past participle: "
        "j'ai mangé, tu as fini, nous avons vendu. A few participles are irregular: fait (faire), pris (prendre), eu (avoir), vu (voir). "
        "In a negative sentence, ne … pas goes around avoir.",
        [("J'ai mangé une pizza hier.", "I ate a pizza yesterday."),
         ("Tu as fini ton travail.", "You have finished your work."),
         ("Nous avons regardé un film.", "We watched a film."),
         ("Elle n'a pas pris le bus.", "She did not take the bus.")],
        [mc("'I played football yesterday.'", "J'ai joué au football hier.", "Je joue au football hier.", "Je suis joué au football hier."),
         mc("What is the past participle of 'finir'?", "fini", "finé", "finu"),
         mc("'We did not eat.'", "Nous n'avons pas mangé.", "Nous avons pas mangé.", "Nous n'avons mangé pas."),
         order("We bought bread.", "Nous avons acheté du pain.")],
    ),
    point(
        "f2-05", 2, "The passé composé with être",
        "être (present) + past participle, which agrees with the subject",
        "Some verbs of movement and change use être instead of avoir: aller, venir, arriver, partir, entrer, sortir, rester, "
        "tomber, monter, descendre. With être the participle agrees with the subject like an adjective: add -e for a woman, "
        "-s for several people. Reflexive verbs also use être.",
        [("Je suis allé au marché.", "I went to the market. (a man speaking)"),
         ("Elle est arrivée à neuf heures.", "She arrived at nine o'clock."),
         ("Nous sommes partis hier soir.", "We left yesterday evening. (men or a mixed group)"),
         ("Elles sont restées à la maison.", "They stayed at home. (women)")],
        [mc("'She went to Lahore.'", "Elle est allée à Lahore.", "Elle a allé à Lahore.", "Elle est allé à Lahore."),
         mc("'We arrived late.' (a group of men)", "Nous sommes arrivés tard.", "Nous avons arrivé tard.", "Nous sommes arrivé tard."),
         mc("Which verb takes être in the passé composé?", "partir", "manger", "finir"),
         order("He stayed at home.", "Il est resté à la maison.")],
    ),
    point(
        "f2-06", 2, "The near future: aller + infinitive",
        "aller (present) + infinitive: je vais · tu vas · il va · nous allons · vous allez · ils vont",
        "To talk about something that is going to happen soon, use the present of aller followed by an infinitive. "
        "It works just like 'going to' in English. In a negative sentence, ne … pas goes around aller.",
        [("Je vais visiter Paris en été.", "I am going to visit Paris in summer."),
         ("Il va pleuvoir demain.", "It is going to rain tomorrow."),
         ("Nous allons manger au restaurant.", "We are going to eat at the restaurant."),
         ("Elle ne va pas venir.", "She is not going to come.")],
        [mc("'We are going to travel.'", "Nous allons voyager.", "Nous allons voyageons.", "Nous avons voyager."),
         mc("'I am not going to work tomorrow.'", "Je ne vais pas travailler demain.", "Je ne pas vais travailler demain.", "Je vais ne pas travailler demain."),
         mc("'They are going to sleep.'", "Ils vont dormir.", "Ils va dormir.", "Ils vont dorment."),
         order("She is going to call her mother.", "Elle va appeler sa mère.")],
    ),
    point(
        "f2-07", 2, "Reflexive verbs",
        "se lever: je me lève · tu te lèves · il se lève · nous nous levons · vous vous levez · ils se lèvent",
        "A reflexive verb has an extra pronoun (me, te, se, nous, vous, se) that comes before the verb. Many daily-routine verbs are "
        "reflexive: se lever, se coucher, se réveiller, s'appeler, se promener. Before a vowel, me/te/se become m'/t'/s'. "
        "In the passé composé they use être.",
        [("Je me lève à sept heures.", "I get up at seven o'clock."),
         ("Elle s'appelle Sara.", "Her name is Sara."),
         ("Nous nous couchons tard.", "We go to bed late."),
         ("Ils se promènent dans le parc.", "They are walking in the park.")],
        [mc("'My name is Ali.'", "Je m'appelle Ali.", "Je appelle Ali.", "Je me appelle Ali."),
         mc("'You (informal) wake up early.'", "Tu te réveilles tôt.", "Tu se réveilles tôt.", "Tu réveilles te tôt."),
         mc("'She gets up at six.'", "Elle se lève à six heures.", "Elle lève à six heures.", "Elle me lève à six heures."),
         order("We get up at seven.", "Nous nous levons à sept heures.")],
    ),
    point(
        "f2-08", 2, "Pointing: ce, cet, cette, ces",
        "ce (masc.) · cet (masc. before a vowel or silent h) · cette (fem.) · ces (plural)",
        "These words mean 'this' or 'that' and 'these' or 'those', and they agree with the noun. Use ce before a masculine noun, "
        "cet before a masculine noun that begins with a vowel, cette before a feminine noun, ces before any plural. "
        "To stress the difference you can add -ci (here) or -là (there) after the noun.",
        [("Ce livre est intéressant.", "This book is interesting."),
         ("Cet homme est mon voisin.", "This man is my neighbour."),
         ("Cette maison est grande.", "This house is big."),
         ("Ces fleurs sont belles.", "These flowers are beautiful.")],
        [mc("'this woman'", "cette femme", "ce femme", "cet femme"),
         mc("Which word goes with 'hôtel'?", "cet", "ce", "cette"),
         mc("'these students'", "ces étudiants", "ce étudiants", "cette étudiants"),
         order("This cake is good.", "Ce gâteau est bon.")],
    ),
    point(
        "f2-09", 2, "Object pronouns: le, la, les",
        "le / la / l' / les go before the verb",
        "Instead of repeating a noun that is the direct object, use a pronoun: le (him, it, masculine), la (her, it, feminine), "
        "l' (before a vowel), les (them). Unlike English, the pronoun goes before the verb. With a near future, put it before the infinitive. "
        "In a negative sentence it stays right next to the verb, inside ne … pas.",
        [("Je le vois tous les jours.", "I see him every day."),
         ("Elle les achète au marché.", "She buys them at the market."),
         ("Nous allons la visiter demain.", "We are going to visit it tomorrow."),
         ("Je ne le mange pas.", "I do not eat it.")],
        [mc("'I see it.' (the book, le livre)", "Je le vois.", "Je vois le.", "Je la vois."),
         mc("'She eats them.' (the apples)", "Elle les mange.", "Elle mange les.", "Elle leur mange."),
         mc("'I don't know her.'", "Je ne la connais pas.", "Je ne connais pas la.", "Je la ne connais pas."),
         order("We are going to see them.", "Nous allons les voir.")],
    ),
    point(
        "f2-10", 2, "Comparing: plus, moins, aussi … que",
        "plus + adjective + que (more) · moins + adjective + que (less) · aussi + adjective + que (as … as)",
        "Put plus, moins or aussi before the adjective and que after it. The adjective still agrees with the first noun. "
        "Be careful with 'good': the comparison of bon is meilleur (better), not plus bon. "
        "Before a vowel que becomes qu'.",
        [("Karachi est plus grande que Lahore.", "Karachi is bigger than Lahore."),
         ("Ce livre est moins cher que ce stylo.", "This book is less expensive than this pen."),
         ("Mon frère est aussi grand que moi.", "My brother is as tall as me."),
         ("Cette glace est meilleure que ce gâteau.", "This ice cream is better than this cake.")],
        [mc("'Ali is taller than Omar.'", "Ali est plus grand qu'Omar.", "Ali est plus grand que Omar.", "Ali est plus grand de Omar."),
         mc("'This tea is better than that coffee.'", "Ce thé est meilleur que ce café.", "Ce thé est plus bon que ce café.", "Ce thé est mieux que ce café."),
         mc("'The house is as big as the garden.'", "La maison est aussi grande que le jardin.", "La maison est aussi grand que le jardin.", "La maison est aussi grande comme le jardin."),
         order("She is as tall as me.", "Elle est aussi grande que moi.")],
    ),
    point(
        "f2-11", 2, "Commands: the imperative",
        "tu-form · nous-form · vous-form of the present, without the pronoun",
        "To give an order, an invitation or advice, take the present tense and drop the subject: Mange ! Mangeons ! Mangez ! "
        "For -er verbs the tu form loses its final -s: tu manges becomes Mange. To forbid something, put ne … pas around the verb. "
        "The verb être is irregular: sois, soyons, soyez.",
        [("Écoute, s'il te plaît.", "Listen, please."),
         ("Parlez plus lentement, s'il vous plaît.", "Speak more slowly, please."),
         ("Allons au cinéma !", "Let's go to the cinema!"),
         ("N'oublie pas ton livre.", "Do not forget your book.")],
        [mc("'Eat your soup!' (to a friend)", "Mange ta soupe !", "Manges ta soupe !", "Mangez ta soupe !"),
         mc("'Let's go to the park!'", "Allons au parc !", "Allez au parc !", "Allons à le parc !"),
         mc("'Be patient!' (to a friend)", "Sois patient !", "Es patient !", "Soyes patient !"),
         order("Open the door. (to your teacher)", "Ouvrez la porte.")],
    ),
    point(
        "f2-12", 2, "Saying when: depuis, pendant, il y a",
        "depuis (since, for: still going on) · pendant (for: a finished period) · il y a (ago)",
        "Use depuis with the present tense for something that started in the past and is still true: J'habite ici depuis deux ans. "
        "Use pendant for how long something lasted, usually in the passé composé. Use il y a before a time to say 'ago'. "
        "Learners often confuse depuis and il y a.",
        [("J'habite ici depuis deux ans.", "I have lived here for two years."),
         ("J'ai étudié pendant trois heures.", "I studied for three hours."),
         ("Il est parti il y a une semaine.", "He left a week ago."),
         ("Elle travaille depuis ce matin.", "She has been working since this morning.")],
        [mc("'I have been learning French for a year.'", "J'apprends le français depuis un an.", "J'apprends le français pendant un an.", "J'apprends le français il y a un an."),
         mc("'She arrived two days ago.'", "Elle est arrivée il y a deux jours.", "Elle est arrivée depuis deux jours.", "Elle est arrivée pendant deux jours."),
         mc("'We waited for an hour.'", "Nous avons attendu pendant une heure.", "Nous avons attendu depuis une heure.", "Nous avons attendu il y a une heure."),
         order("He lived here for three years.", "Il a habité ici pendant trois ans.")],
    ),
]
