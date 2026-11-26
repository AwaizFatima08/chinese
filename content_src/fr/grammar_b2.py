"""French grammar, level B2. See grammar_lib.py for the helpers."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "f4-01", 4, "The subjunctive after more triggers",
        "il faut que · vouloir que · pour que · avant que · douter que + subjunctive",
        "The subjunctive is used after expressions of necessity, wish, doubt and feeling, and after some conjunctions. "
        "Most forms come from the ils form of the present: que je parle, que tu finisses. "
        "Être, avoir, aller, faire and pouvoir are irregular: que je sois, que j'aie, que j'aille, que je fasse, que je puisse.",
        [("Il faut que tu fasses tes devoirs.", "You must do your homework."),
         ("Je veux que vous veniez demain.", "I want you to come tomorrow."),
         ("Nous partons avant qu'il pleuve.", "We are leaving before it rains."),
         ("Je doute qu'il soit à l'heure.", "I doubt that he will be on time.")],
        [mc("'I want you to help me.'", "Je veux que tu m'aides.", "Je veux que tu m'aidais.", "Je veux que tu m'aider."),
         mc("'We must be on time.'", "Il faut que nous soyons à l'heure.", "Il faut que nous sommes à l'heure.", "Il faut que nous être à l'heure."),
         order("You must do the shopping.", "Il faut que tu fasses les courses.")],
    ),
    point(
        "f4-02", 4, "The pluperfect (plus-que-parfait)",
        "avoir / être in the imparfait + past participle",
        "The pluperfect says that something had already happened before another moment in the past. "
        "Build it like the passé composé, but put avoir or être in the imparfait: j'avais mangé, elle était partie. "
        "The same verbs take être, and the participle agrees with the subject in the same way.",
        [("J'avais déjà mangé quand tu es arrivé.", "I had already eaten when you arrived."),
         ("Elle était partie avant la fin du film.", "She had left before the end of the film."),
         ("Nous avions fini nos devoirs avant le dîner.", "We had finished our homework before dinner."),
         ("Ils s'étaient levés très tôt.", "They had got up very early.")],
        [mc("'I had finished my work.'", "J'avais fini mon travail.", "J'ai fini mon travail.", "J'étais fini mon travail."),
         mc("'She had arrived before us.'", "Elle était arrivée avant nous.", "Elle avait arrivé avant nous.", "Elle était arrivé avant nous."),
         order("He had already left when we arrived.", "Il était déjà parti quand nous sommes arrivés.")],
    ),
    point(
        "f4-03", 4, "The passive voice",
        "être + past participle (+ par + agent)",
        "In the passive, the subject receives the action: Le gâteau est préparé par ma mère. "
        "Use the right tense of être and a past participle that agrees with the subject. "
        "French often avoids the passive and says on instead: Ici, on parle français.",
        [("Ce livre est écrit par un jeune auteur.", "This book is written by a young author."),
         ("La maison a été construite en 1990.", "The house was built in 1990."),
         ("Les enfants seront invités à la fête.", "The children will be invited to the party."),
         ("Le pont a été fermé à cause de la neige.", "The bridge was closed because of the snow.")],
        [mc("'The window was broken by the wind.'", "La fenêtre a été cassée par le vent.", "La fenêtre a été cassé par le vent.", "La fenêtre a cassé par le vent."),
         mc("'The letters are written by hand.'", "Les lettres sont écrites à la main.", "Les lettres sont écrits à la main.", "Les lettres ont écrites à la main."),
         order("The room was cleaned by the staff.", "La chambre a été nettoyée par le personnel.")],
    ),
    point(
        "f4-04", 4, "The present participle and the gérondif",
        "en + nous stem + -ant (en chantant) · irregular: étant, ayant, sachant",
        "To form the participle, take the nous form of the present, remove -ons and add -ant: nous finissons, finissant. "
        "With en in front it is the gérondif and means 'while' or 'by': en marchant, en travaillant. "
        "Both actions must have the same subject.",
        [("Il lit le journal en mangeant.", "He reads the newspaper while eating."),
         ("Nous avons appris le français en regardant des films.", "We learned French by watching films."),
         ("Elle est tombée en descendant l'escalier.", "She fell while going down the stairs."),
         ("En travaillant chaque jour, elle a fait des progrès.", "By working every day, she made progress.")],
        [mc("'She sings while cooking.'", "Elle chante en cuisinant.", "Elle chante en cuisiner.", "Elle chante cuisinant."),
         mc("What is the gérondif of 'finir'?", "en finissant", "en finant", "en finisant"),
         order("I learn by listening to music.", "J'apprends en écoutant de la musique.")],
    ),
    point(
        "f4-05", 4, "The past conditional and unreal past si clauses",
        "si + plus-que-parfait, conditionnel passé (aurais / serais + participle)",
        "Use this pattern for something that did not happen in the past: Si j'avais su, je serais venu. "
        "The si clause takes the pluperfect, and the result clause takes the conditional of avoir or être plus the participle. "
        "Never put the conditional after si.",
        [("Si j'avais su, je serais venu.", "If I had known, I would have come."),
         ("Si tu avais étudié, tu aurais réussi l'examen.", "If you had studied, you would have passed the exam."),
         ("Nous aurions pris le train si nous avions eu le temps.", "We would have taken the train if we had had time."),
         ("Elle serait restée si on l'avait invitée.", "She would have stayed if they had invited her.")],
        [mc("'If I had had time, I would have called you.'", "Si j'avais eu le temps, je t'aurais appelé.", "Si j'aurais eu le temps, je t'aurais appelé.", "Si j'avais le temps, je t'appellerais."),
         mc("'She would have come with us.'", "Elle serait venue avec nous.", "Elle aurait venue avec nous.", "Elle serait venu avec nous."),
         order("If you had come, we would have eaten together.", "Si tu étais venu, nous aurions mangé ensemble.")],
    ),
    point(
        "f4-06", 4, "Relative pronouns: dont, lequel, ce qui, ce que",
        "dont (de + noun) · préposition + lequel / laquelle / lesquels / lesquelles · ce qui · ce que",
        "Dont replaces de + a noun: le livre dont je parle. After other prepositions use lequel, laquelle, lesquels or lesquelles, matching the noun. "
        "When there is no noun to refer to, use ce qui for the subject and ce que for the object: je sais ce qui se passe, dis-moi ce que tu veux.",
        [("Voici le livre dont je te parlais.", "Here is the book I was telling you about."),
         ("La ville dans laquelle j'habite est petite.", "The city I live in is small."),
         ("Je ne comprends pas ce qui se passe.", "I do not understand what is happening."),
         ("Dis-moi ce que tu veux.", "Tell me what you want.")],
        [mc("'The man whose car is red is my uncle.'", "L'homme dont la voiture est rouge est mon oncle.", "L'homme dont sa voiture est rouge est mon oncle.", "L'homme que la voiture est rouge est mon oncle."),
         mc("'I don't know what he wants.'", "Je ne sais pas ce qu'il veut.", "Je ne sais pas ce qui il veut.", "Je ne sais pas quoi il veut."),
         mc("'The table on which I work is big.'", "La table sur laquelle je travaille est grande.", "La table sur lequel je travaille est grande.", "La table sur que je travaille est grande."),
         order("This is the friend I told you about.", "C'est l'ami dont je t'ai parlé.")],
    ),
    point(
        "f4-07", 4, "Pronouns together and stressed pronouns",
        "me / te / nous / vous + le / la / les + lui / leur + y + en",
        "When two pronouns come before the verb, follow this order: me, te, nous, vous first, then le, la, les, then lui, leur, then y, then en. "
        "Je te le donne, but je le lui donne. "
        "Stressed pronouns (moi, toi, lui, elle, nous, vous, eux, elles) are used after prepositions and for emphasis.",
        [("Je te le donne.", "I give it to you."),
         ("Elle le lui explique.", "She explains it to him."),
         ("Je lui en parle.", "I talk to him about it."),
         ("Nous mangeons chez eux.", "We are eating at their place.")],
        [mc("'I give it to them.'", "Je le leur donne.", "Je leur le donne.", "Je les le donne."),
         mc("'We are going with her.'", "Nous partons avec elle.", "Nous partons avec la.", "Nous partons avec elles."),
         mc("'He talks to us about it.'", "Il nous en parle.", "Il en nous parle.", "Il nous y parle."),
         order("She gives it to me.", "Elle me le donne.")],
    ),
    point(
        "f4-08", 4, "Reported speech",
        "dire que · demander si · demander ce que / ce qui",
        "To report what someone said, use que for statements, si for yes/no questions and ce que or ce qui for open questions. "
        "Pronouns change with the speaker: « Je viens » becomes il dit qu'il vient. "
        "After a past reporting verb the tense shifts back: il a dit qu'il avait faim.",
        [("Il dit qu'il est fatigué.", "He says that he is tired."),
         ("Elle demande si tu viens ce soir.", "She asks if you are coming tonight."),
         ("Il m'a dit qu'il avait faim.", "He told me that he was hungry."),
         ("Je lui demande ce qu'il veut.", "I ask him what he wants.")],
        [mc("Paul says: « Je viens demain. »", "Paul dit qu'il vient demain.", "Paul dit que je viens demain.", "Paul dit qu'il vienne demain."),
         mc("'She asks if we are coming.'", "Elle demande si nous venons.", "Elle demande est-ce que nous venons.", "Elle demande si venons-nous."),
         mc("'He asks me what I want.'", "Il me demande ce que je veux.", "Il me demande que je veux.", "Il me demande quoi je veux."),
         order("He says that he is late.", "Il dit qu'il est en retard.")],
    ),
    point(
        "f4-09", 4, "Connectors: cependant, pourtant, alors que, tandis que",
        "cependant / pourtant (however, yet) · alors que / tandis que (whereas, while) + indicative",
        "Cependant and pourtant both mean 'however'; pourtant stresses a surprise, as in 'and yet'. "
        "Alors que and tandis que join two clauses and show a contrast between two facts. "
        "All four are followed by the indicative, not the subjunctive.",
        [("Il a beaucoup travaillé ; cependant, il a échoué.", "He worked a lot; however, he failed."),
         ("Il est très riche, pourtant il vit simplement.", "He is very rich, yet he lives simply."),
         ("Elle aime la mer, alors que son frère préfère la montagne.", "She likes the sea, whereas her brother prefers the mountains."),
         ("Je lis, tandis que mon père regarde la télévision.", "I am reading while my father watches television.")],
        [mc("Which word means 'however'?", "cependant", "parce que", "donc"),
         mc("'My sister likes tea whereas I prefer coffee.'", "Ma sœur aime le thé alors que je préfère le café.", "Ma sœur aime le thé parce que je préfère le café.", "Ma sœur aime le thé donc je préfère le café."),
         mc("Choose the best word: Il pleut, ... nous sortons.", "pourtant", "donc", "car"),
         order("He is tired, yet he keeps working.", "Il est fatigué, pourtant il continue à travailler.")],
    ),
    point(
        "f4-10", 4, "Agreement of the past participle",
        "être: agrees with the subject · avoir: agrees with a direct object placed before the verb",
        "With être, the participle agrees with the subject: elles sont arrivées. "
        "With avoir, it agrees only with a direct object that comes before the verb, such as l', les or que: je l'ai vue, les fleurs que tu as achetées. "
        "If the object comes after the verb, there is no agreement: elle a acheté ces fleurs.",
        [("Elles sont arrivées hier.", "They arrived yesterday."),
         ("Elle a acheté ces fleurs.", "She bought these flowers."),
         ("Les fleurs que tu as achetées sont belles.", "The flowers you bought are beautiful."),
         ("Je l'ai vue au marché.", "I saw her at the market.")],
        [mc("'The girls have left.'", "Les filles sont parties.", "Les filles sont parti.", "Les filles ont parties."),
         mc("'The books that I read were good.'", "Les livres que j'ai lus étaient bons.", "Les livres que j'ai lu étaient bons.", "Les livres que j'ai lues étaient bons."),
         mc("'I saw her yesterday.'", "Je l'ai vue hier.", "Je l'ai vu hier.", "Je l'ai vues hier."),
         order("The photos she took are beautiful.", "Les photos qu'elle a prises sont belles.")],
    ),
]
