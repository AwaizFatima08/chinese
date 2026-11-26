import '../core/util/hangul.dart';
import '../core/util/pinyin.dart';
import 'models.dart';
import 'pinyin_lookup.dart';

/// Language-specific text handling behind one interface: splitting
/// sentences into tiles, romanizing tiles, and judging spoken answers.
abstract class LanguageTools {
  /// Splits [text] into the tiles of a word-order exercise, in order,
  /// without punctuation.
  List<String> segment(String text);

  /// Romanization to print above a tile, or null when the language has none.
  String? romanizeTile(String tile);

  /// Judges what the recogniser heard against the target [word].
  SpeechMatch matchWord({required Word word, required String heard});

  /// How much of [target] was said, from 0 to 1.
  double similarity(String target, String heard);

  /// Tools for the language of [pack], built from its [words].
  static LanguageTools forPack(LanguagePack pack, Iterable<Word> words) =>
      switch (pack.id) {
        'zh' => ChineseTools(PinyinLookup(words)),
        'ko' => KoreanTools(),
        _ => TextTools(words, articles: pack.articles, locale: pack.id),
      };
}

/// Chinese: judged by sound through pinyin, tiles are dictionary words.
class ChineseTools implements LanguageTools {
  ChineseTools(this.lookup);

  final PinyinLookup lookup;

  @override
  List<String> segment(String text) => lookup.segment(text);

  @override
  String? romanizeTile(String tile) {
    final numeric = lookup.numericOf(tile);
    return numeric == null ? null : markPinyin(numeric);
  }

  @override
  SpeechMatch matchWord({required Word word, required String heard}) =>
      lookup.match(
        target: word.text,
        targetNumeric: word.romanizationNumeric,
        heard: heard,
      );

  @override
  double similarity(String target, String heard) =>
      lookup.similarity(target, heard);
}

/// Alphabetic languages (German, French): words are separated by spaces and
/// the recogniser returns text, so answers are judged on normalised spelling.
/// French is judged without accents (the recogniser may drop them) and with
/// elisions split (`l'homme` is `l` and `homme`).
class TextTools implements LanguageTools {
  TextTools(
    Iterable<Word> words, {
    this.articles = const ['der', 'die', 'das'],
    this.locale = 'de',
  }) {
    for (final w in words) {
      // Words that are never capitalised mid-sentence, so a capital at the
      // start of a sentence can be lowered to hide the hint.
      if (w.article == null) {
        final lower = w.lemma.toLowerCase();
        if (lower == w.lemma) _lowercase.add(lower);
      }
    }
  }

  /// The articles that mark gender in this language.
  final List<String> articles;

  /// Language id: `de` or `fr`.
  final String locale;

  bool get _french => locale == 'fr';

  /// Closed-class words a French sentence may start with.
  static const _closedClassFr = {
    'je',
    'j',
    'tu',
    'il',
    'elle',
    'on',
    'nous',
    'vous',
    'ils',
    'elles',
    'le',
    'la',
    'l',
    'les',
    'un',
    'une',
    'des',
    'du',
    'mon',
    'ma',
    'mes',
    'ton',
    'ta',
    'tes',
    'son',
    'sa',
    'ses',
    'notre',
    'nos',
    'votre',
    'vos',
    'leur',
    'leurs',
    'ce',
    'c',
    'cet',
    'cette',
    'ces',
    'qui',
    'que',
    'qu',
    'quoi',
    'où',
    'quand',
    'comment',
    'pourquoi',
    'combien',
    'quel',
    'quelle',
    'quels',
    'quelles',
    'est-ce',
    'si',
    's',
    'et',
    'mais',
    'ou',
    'donc',
    'car',
    'dans',
    'sur',
    'sous',
    'avec',
    'pour',
    'sans',
    'chez',
    'en',
    'à',
    'de',
    'd',
    'au',
    'aux',
    'ne',
    'n',
    'm',
    't',
    'me',
    'te',
    'se',
    'ici',
    'là',
    "aujourd'hui",
    'demain',
    'hier',
    'maintenant',
    'toujours',
    'souvent',
    'jamais',
    'parfois',
    'bientôt',
    'puis',
    'ensuite',
    'alors',
    'aussi',
    'très',
    'beaucoup',
    'peu',
    'trop',
    'plus',
    'moins',
    'tout',
    'tous',
    'toute',
    'toutes',
    'rien',
    'personne',
    'chaque',
    'plusieurs',
    'quelques',
    'après',
    'avant',
    'pendant',
    'depuis',
    'vers',
    'entre',
    'devant',
    'derrière',
    'bien',
    'mal',
    'oui',
    'non',
    'voici',
    'voilà',
    'y',
    'lui',
    'eux',
    'moi',
    'toi',
    'ça',
    'pas',
    'même',
    'autre',
    'autres',
    'cela',
    'ceci',
    'celui',
  };

  /// Closed-class words a German sentence may start with (articles,
  /// pronouns, question words, common adverbs and conjunctions).
  static const _closedClass = {
    'der',
    'die',
    'das',
    'den',
    'dem',
    'des',
    'ein',
    'eine',
    'einen',
    'einem',
    'einer',
    'ich',
    'du',
    'er',
    'es',
    'wir',
    'ihr',
    'man',
    'mein',
    'meine',
    'meinen',
    'meinem',
    'dein',
    'deine',
    'unser',
    'unsere',
    'kein',
    'keine',
    'keinen',
    'wo',
    'wer',
    'was',
    'wie',
    'wann',
    'warum',
    'welche',
    'welcher',
    'woher',
    'wohin',
    'heute',
    'morgen',
    'gestern',
    'jetzt',
    'hier',
    'dort',
    'dann',
    'da',
    'in',
    'im',
    'am',
    'um',
    'mit',
    'bei',
    'nach',
    'vor',
    'auf',
    'an',
    'aus',
    'von',
    'zu',
    'zum',
    'zur',
    'für',
    'wenn',
    'weil',
    'dass',
    'ob',
    'als',
    'obwohl',
    'bevor',
    'nachdem',
    'während',
    'sobald',
    'nicht',
    'nie',
    'selten',
    'kaum',
    'alles',
    'nichts',
    'viele',
    'manche',
  };

  late final Set<String> _lowercaseWords = {
    ..._lowercase,
    ...(_french ? _closedClassFr : _closedClass),
  };
  final Set<String> _lowercase = {};

  static final RegExp _edge = RegExp(
    r'''^[\s"'„“”‚‘’«»()\[\]{}.,;:!?¿¡…–—-]+|[\s"'„“”‚‘’«»()\[\]{}.,;:!?¿¡…–—-]+$''',
  );

  @override
  List<String> segment(String text) {
    final tiles = <String>[];
    for (final raw in text.split(RegExp(r'\s+'))) {
      final t = raw.replaceAll(_edge, '');
      if (t.isNotEmpty) tiles.add(t);
    }
    if (tiles.isNotEmpty) {
      final first = tiles.first;
      final lower = first.toLowerCase();
      final apostrophe = RegExp(r"['’]");
      if (lower != first) {
        if (first.contains(apostrophe)) {
          // j'aime, L'été: only the first letter is lowered, and only when
          // the little word before the apostrophe is a closed-class word.
          final stem = lower.split(apostrophe).first;
          if (_french && _lowercaseWords.contains(stem)) {
            tiles[0] = first[0].toLowerCase() + first.substring(1);
          }
        } else if (_lowercaseWords.contains(lower)) {
          tiles[0] = lower;
        }
      }
    }
    return tiles;
  }

  @override
  String? romanizeTile(String tile) => null;

  static const _digits = {
    '0': 'null',
    '1': 'eins',
    '2': 'zwei',
    '3': 'drei',
    '4': 'vier',
    '5': 'fünf',
    '6': 'sechs',
    '7': 'sieben',
    '8': 'acht',
    '9': 'neun',
    '10': 'zehn',
    '11': 'elf',
    '12': 'zwölf',
    '20': 'zwanzig',
    '100': 'hundert',
  };

  static const _digitsFr = {
    '0': 'zero',
    '1': 'un',
    '2': 'deux',
    '3': 'trois',
    '4': 'quatre',
    '5': 'cinq',
    '6': 'six',
    '7': 'sept',
    '8': 'huit',
    '9': 'neuf',
    '10': 'dix',
    '11': 'onze',
    '12': 'douze',
    '20': 'vingt',
    '100': 'cent',
  };

  static const _accentFrom = 'àâäéèêëîïôöùûüÿç';
  static const _accentTo = 'aaaeeeeiioouuuyc';

  /// French: lower case without accents (the recogniser may drop them),
  /// `œ` as `oe`, apostrophes and hyphens as spaces, digits as words.
  static List<String> tokensFr(String s) {
    final b = StringBuffer();
    for (final ch
        in s.toLowerCase().replaceAll('œ', 'oe').replaceAll('æ', 'ae').runes) {
      final c = String.fromCharCode(ch);
      final i = _accentFrom.indexOf(c);
      b.write(i >= 0 ? _accentTo[i] : c);
    }
    final cleaned = b.toString().replaceAll(RegExp(r'[^a-z0-9\s]'), ' ');
    return [
      for (final t in cleaned.split(RegExp(r'\s+')))
        if (t.isNotEmpty) _digitsFr[t] ?? t,
    ];
  }

  List<String> _tokens(String s) => _french ? tokensFr(s) : tokens(s);

  /// Lower-case, `ß` as `ss`, no punctuation; digits as words.
  static List<String> tokens(String s) {
    final cleaned = s
        .toLowerCase()
        .replaceAll('ß', 'ss')
        .replaceAll(RegExp(r'[^a-zäöü0-9\s]'), ' ');
    return [
      for (final t in cleaned.split(RegExp(r'\s+')))
        if (t.isNotEmpty) _digits[t] ?? t,
    ];
  }

  /// Edit distance between two strings.
  static int distance(String a, String b) {
    if (a == b) return 0;
    var prev = List<int>.generate(b.length + 1, (i) => i);
    for (var i = 1; i <= a.length; i++) {
      final cur = List<int>.filled(b.length + 1, 0)..[0] = i;
      for (var j = 1; j <= b.length; j++) {
        final cost = a[i - 1] == b[j - 1] ? 0 : 1;
        cur[j] = [
          prev[j] + 1,
          cur[j - 1] + 1,
          prev[j - 1] + cost,
        ].reduce((x, y) => x < y ? x : y);
      }
      prev = cur;
    }
    return prev[b.length];
  }

  /// Tokens match when equal, or one letter apart for longer words.
  static bool _sameToken(String a, String b) {
    if (a == b) return true;
    if (a == 'ein' && b == 'eins' || a == 'eins' && b == 'ein') return true;
    return a.length >= 5 && b.length >= 5 && distance(a, b) <= 1;
  }

  @override
  SpeechMatch matchWord({required Word word, required String heard}) {
    final target = _tokens(word.lemma);
    final said = _tokens(heard);
    if (target.isEmpty || said.isEmpty) return SpeechMatch.miss;
    for (var start = 0; start + target.length <= said.length; start++) {
      var all = true;
      for (var k = 0; k < target.length; k++) {
        if (said[start + k] != target[k]) {
          all = false;
          break;
        }
      }
      if (!all) continue;
      final article = word.article;
      if (article != null && start > 0) {
        final before = said[start - 1];
        if (articles.contains(before) && before != article) {
          return SpeechMatch.close;
        }
      }
      return SpeechMatch.exact;
    }
    // A near miss on a single word: one letter off is still "close".
    if (target.length == 1) {
      for (final h in said) {
        if (_sameToken(h, target.first)) return SpeechMatch.close;
        if (target.first.length >= 4 && distance(h, target.first) <= 1) {
          return SpeechMatch.close;
        }
      }
    }
    return SpeechMatch.miss;
  }

  @override
  double similarity(String target, String heard) {
    final t = _tokens(target);
    final h = _tokens(heard);
    if (t.isEmpty || h.isEmpty) return 0;
    var prev = List<int>.filled(h.length + 1, 0);
    for (var i = 1; i <= t.length; i++) {
      final cur = List<int>.filled(h.length + 1, 0);
      for (var j = 1; j <= h.length; j++) {
        cur[j] = _sameToken(t[i - 1], h[j - 1])
            ? prev[j - 1] + 1
            : (prev[j] > cur[j - 1] ? prev[j] : cur[j - 1]);
      }
      prev = cur;
    }
    return prev[h.length] / t.length;
  }
}

/// Korean: words are spaced (with their particles attached), the recogniser
/// returns Hangul, and answers are judged by jamo so a single wrong letter
/// inside a syllable still counts as close.
class KoreanTools implements LanguageTools {
  static final RegExp _edge = RegExp(
    r"""^[\s"'“”‘’()\[\]{}.,;:!?…~-]+|[\s"'“”‘’()\[\]{}.,;:!?…~-]+$""",
  );

  @override
  List<String> segment(String text) {
    final tiles = <String>[];
    for (final raw in text.split(RegExp(r'\s+'))) {
      // Quotes inside a token (무소유’라는) are dropped so a tile is just the word.
      final t = raw.replaceAll(RegExp('[“”‘’"\']'), '').replaceAll(_edge, '');
      if (t.isNotEmpty) tiles.add(t);
    }
    return tiles;
  }

  @override
  String? romanizeTile(String tile) =>
      tile.runes.any((r) => decomposeHangul(r) != null)
      ? romanizeHangul(tile)
      : null;

  /// Hangul tokens only, punctuation removed.
  static List<String> tokens(String s) => [
    for (final t
        in s.replaceAll(RegExp(r'[^가-힣\s]'), ' ').split(RegExp(r'\s+')))
      if (t.isNotEmpty) t,
  ];

  /// Edit distance over jamo; two syllables that differ in one letter are 1 apart.
  static int jamoDistance(String a, String b) {
    final x = jamo(a);
    final y = jamo(b);
    var prev = List<int>.generate(y.length + 1, (i) => i);
    for (var i = 1; i <= x.length; i++) {
      final cur = List<int>.filled(y.length + 1, 0)..[0] = i;
      for (var j = 1; j <= y.length; j++) {
        final cost = x[i - 1] == y[j - 1] ? 0 : 1;
        cur[j] = [
          prev[j] + 1,
          cur[j - 1] + 1,
          prev[j - 1] + cost,
        ].reduce((p, q) => p < q ? p : q);
      }
      prev = cur;
    }
    return prev[y.length];
  }

  /// The dictionary form without 다, so 먹다 also accepts 먹어요 / 먹었어요.
  static String stem(String lemma) => lemma.length >= 2 && lemma.endsWith('다')
      ? lemma.substring(0, lemma.length - 1)
      : lemma;

  static bool _sameToken(String a, String b) {
    if (a == b) return true;
    final allow = a.length >= 2 && b.length >= 2 ? 1 : 0;
    return jamoDistance(a, b) <= allow;
  }

  @override
  SpeechMatch matchWord({required Word word, required String heard}) {
    final target = tokens(word.lemma);
    final said = tokens(heard);
    if (target.isEmpty || said.isEmpty) return SpeechMatch.miss;
    final joined = said.join(' ');
    if (joined.contains(target.join(' '))) return SpeechMatch.exact;
    final s = stem(word.lemma);
    if (s != word.lemma && said.any((t) => t.startsWith(s))) {
      return SpeechMatch.exact;
    }
    if (target.length == 1) {
      for (final h in said) {
        if (_sameToken(h, target.first)) return SpeechMatch.close;
        if (s.length >= 2 &&
            h.length >= s.length &&
            jamoDistance(h.substring(0, s.length), s) <= 1) {
          return SpeechMatch.close;
        }
      }
    }
    return SpeechMatch.miss;
  }

  @override
  double similarity(String target, String heard) {
    final t = tokens(target);
    final h = tokens(heard);
    if (t.isEmpty || h.isEmpty) return 0;
    var prev = List<int>.filled(h.length + 1, 0);
    for (var i = 1; i <= t.length; i++) {
      final cur = List<int>.filled(h.length + 1, 0);
      for (var j = 1; j <= h.length; j++) {
        cur[j] = _sameToken(t[i - 1], h[j - 1])
            ? prev[j - 1] + 1
            : (prev[j] > cur[j - 1] ? prev[j] : cur[j - 1]);
      }
      prev = cur;
    }
    return prev[h.length] / t.length;
  }
}
