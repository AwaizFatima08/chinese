/// Hangul helpers: syllable decomposition and Revised Romanization.
///
/// The romanization here works from spelling with the common sound changes
/// (nasalisation, ㄹ assimilation, ㅎ aspiration, palatalisation). Dictionary
/// words carry a better romanization built from their pronunciation; this is
/// for sentence tiles and other text without one.
library;

const _initials = [
  'g',
  'kk',
  'n',
  'd',
  'tt',
  'r',
  'm',
  'b',
  'pp',
  's',
  'ss',
  '',
  'j',
  'jj',
  'ch',
  'k',
  't',
  'p',
  'h',
];
const _medials = [
  'a',
  'ae',
  'ya',
  'yae',
  'eo',
  'e',
  'yeo',
  'ye',
  'o',
  'wa',
  'wae',
  'oe',
  'yo',
  'u',
  'wo',
  'we',
  'wi',
  'yu',
  'eu',
  'ui',
  'i',
];
const _finals = [
  '',
  'k',
  'k',
  'k',
  'n',
  'n',
  'n',
  't',
  'l',
  'k',
  'm',
  'l',
  'l',
  'l',
  'p',
  'l',
  'm',
  'p',
  'p',
  't',
  't',
  'ng',
  't',
  't',
  'k',
  't',
  'p',
  't',
];
const _finalAsInitial = [
  '',
  'g',
  'kk',
  'ks',
  'n',
  'nj',
  'nh',
  'd',
  'r',
  'lg',
  'lm',
  'lb',
  'ls',
  'lt',
  'lp',
  'lh',
  'm',
  'b',
  'bs',
  's',
  'ss',
  'ng',
  'j',
  'ch',
  'k',
  't',
  'p',
  'h',
];
const _nasalOf = {
  1: 21, 2: 21, 3: 21, 24: 21, 9: 21, // ㄱ-type finals → ㅇ
  7: 4, 19: 4, 20: 4, 22: 4, 23: 4, 25: 4, 27: 4, // ㄷ-type finals → ㄴ
  17: 16, 26: 16, 18: 16, // ㅂ-type finals → ㅁ
};
const _aspirate = {0: 15, 3: 16, 7: 17, 12: 14};
const _finalAspirate = {1: 15, 7: 16, 17: 17, 22: 14};

/// (initial, medial, final) indices of a precomposed syllable, or null.
(int, int, int)? decomposeHangul(int rune) {
  final code = rune - 0xAC00;
  if (code < 0 || code > 11171) return null;
  return (code ~/ 588, (code % 588) ~/ 28, code % 28);
}

int _compose(int ini, int med, int fin) => 0xAC00 + ini * 588 + med * 28 + fin;

bool isHangul(String s) =>
    s.isNotEmpty && s.runes.every((r) => decomposeHangul(r) != null);

List<int> _assimilate(List<int> runes) {
  final out = [...runes];
  for (var i = 0; i < out.length - 1; i++) {
    final a = decomposeHangul(out[i]);
    final b = decomposeHangul(out[i + 1]);
    if (a == null || b == null) continue;
    var (ai, am, af) = a;
    var (bi, bm, bf) = b;
    if (af != 0 && (bi == 2 || bi == 6) && _nasalOf.containsKey(af)) {
      af = _nasalOf[af]!;
    } else if (af != 0 && bi == 5) {
      if (af == 4) {
        af = 8;
      } else if (af == 16 || af == 21) {
        bi = 2;
      } else if (af != 8 && _nasalOf.containsKey(af)) {
        af = _nasalOf[af]!;
        bi = 2;
      }
    } else if (af == 27) {
      if (bi == 11) {
        af = 0;
      } else if (_aspirate.containsKey(bi)) {
        bi = _aspirate[bi]!;
        af = 0;
      }
    } else if (bi == 18 && _finalAspirate.containsKey(af)) {
      bi = _finalAspirate[af]!;
      af = 0;
    } else if (af == 8 && bi == 2) {
      bi = 5;
    } else if (bi == 11 && bm == 20 && (af == 7 || af == 25)) {
      bi = af == 25 ? 14 : 12;
      af = 0;
    }
    out[i] = _compose(ai, am, af);
    out[i + 1] = _compose(bi, bm, bf);
  }
  return out;
}

/// Revised Romanization of [text]; non-Hangul characters pass through.
String romanizeHangul(String text) {
  final runes = _assimilate(text.runes.toList());
  final out = StringBuffer();
  for (var i = 0; i < runes.length; i++) {
    final d = decomposeHangul(runes[i]);
    if (d == null) {
      out.write(String.fromCharCode(runes[i]));
      continue;
    }
    final (ini, med, fin) = d;
    final prev = i > 0 ? decomposeHangul(runes[i - 1]) : null;
    final next = i + 1 < runes.length ? decomposeHangul(runes[i + 1]) : null;
    final initial = ini == 5 && prev != null && prev.$3 == 8
        ? 'l'
        : _initials[ini];
    out.write(initial);
    out.write(_medials[med]);
    if (fin != 0) {
      out.write(
        next != null && next.$1 == 11 ? _finalAsInitial[fin] : _finals[fin],
      );
    }
  }
  return out.toString();
}

/// Jamo of [s] in order, so that two words can be compared letter by letter.
List<int> jamo(String s) {
  final out = <int>[];
  for (final r in s.runes) {
    final d = decomposeHangul(r);
    if (d == null) {
      out.add(r);
    } else {
      out.addAll([d.$1, 100 + d.$2, 200 + d.$3]);
    }
  }
  return out;
}
