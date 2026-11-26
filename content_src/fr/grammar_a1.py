"""French grammar, level A1. See grammar_lib.py for the helpers."""
from grammar_lib import point, mc, order

POINTS = [
    point(
        "f1-01", 1, "The verb être (to be)",
        "je suis · tu es · il/elle est · nous sommes · vous êtes · ils/elles sont",
        "être is the most important irregular verb. Use it to say who or what you are, where you come "
        "from and how you feel. It does not follow the regular endings, so learn the six forms by heart. "
        "The pronouns are not optional: you must always say je, tu, il and so on.",
        [("Je suis étudiant.", "I am a student."),
         ("Où es-tu ?", "Where are you?"),
         ("Nous sommes de Karachi.", "We are from Karachi.")],
        [mc("How do you say 'You are tired' to a friend?", "Tu es fatigué.", "Tu est fatigué.", "Tu suis fatigué."),
         mc("Choose the correct sentence: 'They are at home.'", "Ils sont à la maison.", "Ils est à la maison.", "Ils êtes à la maison."),
         order("We are happy.", "Nous sommes heureux.")],
    ),
    point(
        "f1-02", 1, "The verb avoir (to have)",
        "j'ai · tu as · il/elle a · nous avons · vous avez · ils/elles ont",
        "avoir means 'to have'. It is also used for age: French says 'I have twenty years', not 'I am "
        "twenty'. Use it too for feelings like hunger: avoir faim. Before a vowel, je becomes j'.",
        [("J'ai deux frères.", "I have two brothers."),
         ("Tu as faim ?", "Are you hungry?"),
         ("Elle a vingt ans.", "She is twenty years old."),
         ("Nous avons une voiture.", "We have a car.")],
        [mc("'She has a dog.'", "Elle a un chien.", "Elle est un chien.", "Elle as un chien."),
         mc("'I am twenty years old.'", "J'ai vingt ans.", "Je suis vingt ans.", "Je ai vingt ans."),
         order("They have a house.", "Ils ont une maison.")],
    ),
    point(
        "f1-03", 1, "Gender of nouns: un and une",
        "un (masculine) · une (feminine)",
        "Every French noun is masculine or feminine, and the small word before it shows which. Learn each "
        "noun together with its article. In this app un is blue and une is red. Words ending in -tion or "
        "-e are often feminine, but there are many exceptions.",
        [("Je cherche un stylo.", "I am looking for a pen."),
         ("Elle mange une pomme.", "She is eating an apple."),
         ("Il y a un train à huit heures.", "There is a train at eight o'clock."),
         ("Nous avons une grande table.", "We have a big table.")],
        [mc("Which article goes with 'maison'?", "une", "un", "des"),
         mc("'I have a sister.'", "J'ai une sœur.", "J'ai un sœur.", "J'ai une frère."),
         order("He has a car.", "Il a une voiture.")],
    ),
    point(
        "f1-04", 1, "The articles le, la, l' and les",
        "le (masculine) · la (feminine) · l' (before a vowel) · les (plural)",
        "French uses 'the' much more than English. Use le with masculine nouns, la with feminine ones and "
        "les with any plural. Before a vowel or a silent h, le and la both become l', so you cannot see "
        "the gender: l'école, l'ami.",
        [("Le garçon mange.", "The boy is eating."),
         ("La fille lit un livre.", "The girl is reading a book."),
         ("L'école est grande.", "The school is big."),
         ("Les enfants jouent.", "The children are playing.")],
        [mc("'The school'", "l'école", "la école", "le école"),
         mc("'The children'", "les enfants", "le enfants", "la enfants"),
         order("The girl is at home.", "La fille est à la maison.")],
    ),
    point(
        "f1-05", 1, "Plural of nouns and adjectives",
        "add -s · -eau → -eaux · -al → -aux · -s, -x, -z stay the same",
        "Most nouns and adjectives take -s in the plural, but this -s is not pronounced, so you hear the "
        "difference only in the article: le chat, les chats. Words in -eau add -x, words in -al change to "
        "-aux, and words that already end in -s, -x or -z do not change.",
        [("Les livres sont rouges.", "The books are red."),
         ("J'ai deux amis.", "I have two friends."),
         ("Les chevaux sont grands.", "The horses are big."),
         ("Les gâteaux sont bons.", "The cakes are good.")],
        [mc("What is the plural of 'un gâteau'?", "des gâteaux", "des gâteaus", "des gâteau"),
         mc("What is the plural of 'le journal'?", "les journaux", "les journals", "les journales"),
         order("The cats are small.", "Les chats sont petits.")],
    ),
    point(
        "f1-06", 1, "Regular -er verbs in the present",
        "stem + e / es / e / ons / ez / ent",
        "Most French verbs end in -er. Remove -er and add the ending for the person: je parle, tu parles, "
        "il parle, nous parlons, vous parlez, ils parlent. The same form means 'I speak' and 'I am "
        "speaking'. Before a vowel or a silent h, je becomes j': j'aime, j'habite.",
        [("Je parle français.", "I speak French."),
         ("Tu aimes le café.", "You like coffee."),
         ("Nous habitons à Lahore.", "We live in Lahore."),
         ("Elle travaille à Paris.", "She works in Paris.")],
        [mc("'You (informal) speak English.'", "Tu parles anglais.", "Tu parle anglais.", "Tu parlons anglais."),
         mc("'We live in Karachi.'", "Nous habitons à Karachi.", "Nous habitez à Karachi.", "Nous habite à Karachi."),
         order("They are working in Lyon.", "Ils travaillent à Lyon.")],
    ),
    point(
        "f1-07", 1, "Adjectives: agreement and position",
        "feminine: + e · plural: + s · most adjectives come after the noun",
        "An adjective agrees with its noun: add -e for a feminine word and -s for a plural one. Most "
        "adjectives come after the noun (une voiture rouge). A few short, common ones come before it: "
        "petit, grand, bon, beau, joli, jeune, vieux, nouveau.",
        [("Elle est petite.", "She is small."),
         ("Un grand livre est sur la table.", "A big book is on the table."),
         ("C'est une voiture rouge.", "It is a red car."),
         ("Les filles sont contentes.", "The girls are happy.")],
        [mc("'A small house'", "une petite maison", "un petit maison", "une petit maison"),
         mc("'The girls are tired.'", "Les filles sont fatiguées.", "Les filles sont fatigués.", "Les filles sont fatigué."),
         order("It is a blue book.", "C'est un livre bleu.")],
    ),
    point(
        "f1-08", 1, "Saying no: ne … pas",
        "ne + verb + pas  ·  n' before a vowel",
        "To make a sentence negative, put ne before the verb and pas after it: the verb is in the "
        "middle. Before a vowel or a silent h, ne becomes n'. In everyday speech people often drop ne, "
        "but you should write it.",
        [("Je ne suis pas fatigué.", "I am not tired."),
         ("Il n'aime pas le thé.", "He does not like tea."),
         ("Elle n'a pas faim.", "She is not hungry."),
         ("Nous ne travaillons pas aujourd'hui.", "We are not working today.")],
        [mc("'I do not speak German.'", "Je ne parle pas allemand.", "Je ne pas parle allemand.", "Je parle ne pas allemand."),
         mc("'She does not live here.'", "Elle n'habite pas ici.", "Elle ne habite pas ici.", "Elle n'habite ici pas."),
         order("We do not work.", "Nous ne travaillons pas.")],
    ),
    point(
        "f1-09", 1, "Asking questions",
        "Tu viens ?  ·  Est-ce que tu viens ?  ·  Viens-tu ?  ·  Où habites-tu ?",
        "There are three ways to ask a yes/no question: raise your voice (Tu parles français ?), put "
        "est-ce que in front of the statement, or swap the verb and subject with a hyphen (Parlez-vous "
        "français ?). Question words such as où, quand, pourquoi and comment come first.",
        [("Tu parles français ?", "Do you speak French?"),
         ("Est-ce que vous parlez anglais ?", "Do you speak English?"),
         ("Où habites-tu ?", "Where do you live?"),
         ("Où est la gare ?", "Where is the station?")],
        [mc("'Do you live here?' (use est-ce que)", "Est-ce que tu habites ici ?", "Est-ce que habites-tu ici ?", "Est-ce tu habites ici ?"),
         mc("'Where is the station?'", "Où est la gare ?", "Où la gare est ?", "Est où la gare ?"),
         order("Do you like coffee? (use est-ce que)", "Est-ce que tu aimes le café ?")],
    ),
    point(
        "f1-10", 1, "The verbs aller and faire",
        "aller: vais · vas · va · allons · allez · vont  /  faire: fais · fais · fait · faisons · faites · font",
        "aller means 'to go' and faire means 'to do' or 'to make'. Both are irregular, so learn the "
        "forms. faire is also used for the weather: il fait chaud (it is hot), il fait froid (it is cold).",
        [("Je vais à l'école.", "I go to school."),
         ("Nous allons à Paris.", "We are going to Paris."),
         ("Je fais la cuisine.", "I do the cooking."),
         ("Il fait chaud.", "It is hot.")],
        [mc("'You (plural) go to Lahore.'", "Vous allez à Lahore.", "Vous allons à Lahore.", "Vous vais à Lahore."),
         mc("'We do the cooking.'", "Nous faisons la cuisine.", "Nous faisez la cuisine.", "Nous fais la cuisine."),
         order("They go to school.", "Ils vont à l'école.")],
    ),
    point(
        "f1-11", 1, "Places and the contractions au, aux, du, des",
        "à + le = au · à + les = aux · de + le = du · de + les = des",
        "à means 'to' or 'at' and de means 'from' or 'of'. With le and les they join into one word: au, "
        "aux, du, des. With la and l' nothing changes: à la gare, de l'école. Never write à le or de le.",
        [("Je vais au marché.", "I am going to the market."),
         ("Nous donnons un livre aux enfants.", "We give a book to the children."),
         ("Il rentre du cinéma.", "He is coming home from the cinema."),
         ("Elle arrive de la gare.", "She is arriving from the station.")],
        [mc("'I am going to the market.' (le marché)", "Je vais au marché.", "Je vais à le marché.", "Je vais du marché."),
         mc("'We are coming home from the cinema.' (le cinéma)", "Nous rentrons du cinéma.", "Nous rentrons de le cinéma.", "Nous rentrons au cinéma."),
         order("He speaks to the children.", "Il parle aux enfants.")],
    ),
    point(
        "f1-12", 1, "Possessive words: mon, ma, mes …",
        "mon/ma/mes · ton/ta/tes · son/sa/ses · notre/nos · votre/vos · leur/leurs",
        "The possessive agrees with the thing owned, not with the owner. So son père and sa mère can both "
        "mean 'his' or 'her'. Use mon, ton, son with masculine nouns and also before a vowel (mon amie), "
        "and ma, ta, sa with other feminine nouns. Plurals are mes, tes, ses, nos, vos, leurs.",
        [("C'est mon frère.", "He is my brother."),
         ("Voici ma sœur.", "Here is my sister."),
         ("Ce sont mes amis.", "They are my friends."),
         ("Où sont vos enfants ?", "Where are your children?")],
        [mc("'my sister'", "ma sœur", "mon sœur", "mes sœur"),
         mc("'Her mother is a doctor.'", "Sa mère est médecin.", "Son mère est médecin.", "Ses mère est médecin."),
         order("Our house is big.", "Notre maison est grande.")],
    ),
]
