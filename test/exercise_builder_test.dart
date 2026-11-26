import 'package:flutter_test/flutter_test.dart';
import 'package:lingodaily/features/lesson/exercise.dart';
import 'package:lingodaily/features/lesson/exercise_builder.dart';
import 'package:lingodaily/languages/language_content.dart';
import 'package:lingodaily/languages/models.dart';
import 'package:lingodaily/languages/language_tools.dart';
import 'package:lingodaily/languages/pinyin_lookup.dart';
import 'package:lingodaily/core/util/hangul.dart';

import 'helpers/file_bundle.dart';

/// Rough seconds a learner spends on each kind of step.
int seconds(Exercise e) => switch (e) {
  IntroExercise() => 18,
  ChoiceExercise() => 9,
  SpeakExercise() => 20,
  WriteExercise() => 55,
  TypeExercise() => 30,
  SentenceChoiceExercise() => 20,
  OrderExercise() => 28,
  ShadowExercise() => 22,
  GrammarExplainExercise() => 60,
  GrammarChoiceExercise() => 14,
};

void main() {
  for (final lang in ['zh', 'de', 'ko', 'fr']) {
    group('pack $lang', () => packTests(lang));
  }
  germanTests();
  koreanTests();
  frenchTests();
}

void germanTests() {
  group('German specifics', () {
    late LanguageContent content;
    late ExerciseBuilder builder;

    setUpAll(() async {
      content = await LanguageContent.load('de', bundle: FileAssetBundle());
      builder = ExerciseBuilder(
        content,
        LanguageTools.forPack(content.pack, content.words.values),
      );
    });

    test('nouns carry article, lemma and plural note', () {
      final nouns = content.allWords.where((w) => w.article != null);
      expect(nouns.length, greaterThan(2500));
      for (final w in nouns.take(300)) {
        expect(w.text, '${w.article} ${w.lemma}');
        expect(const {'der', 'die', 'das'}, contains(w.article));
      }
      final withPlural = nouns.where((w) => w.note.startsWith('Plural: die '));
      expect(withPlural.length, greaterThan(nouns.length * 0.8));
    });

    test('every word has a meaning; no German pack word has romanization', () {
      for (final w in content.allWords) {
        expect(w.meanings, isNotEmpty, reason: w.text);
        expect(w.romanization, isEmpty);
      }
    });

    test('vocabulary lessons practise articles and spelling, not strokes', () {
      var articles = 0;
      var typed = 0;
      var strokes = 0;
      for (final lesson in content.levelByNumber(1)!.lessons) {
        if (lesson.type != LessonType.vocab) continue;
        final ex = builder.forLesson(lesson, seed: 7);
        articles += ex
            .whereType<ChoiceExercise>()
            .where((e) => e.kind == ChoiceKind.article)
            .length;
        typed += ex.whereType<TypeExercise>().length;
        strokes += ex.whereType<WriteExercise>().length;
        expect(
          ex.whereType<ChoiceExercise>().where(
            (e) => e.kind == ChoiceKind.listenRomanization,
          ),
          isEmpty,
        );
      }
      expect(articles, greaterThan(40));
      expect(typed, greaterThan(100));
      expect(strokes, 0);
    });

    test('article questions have der, die, das and one right answer', () {
      final lesson = content
          .levelByNumber(2)!
          .lessons
          .firstWhere((l) => l.type == LessonType.vocab);
      final ex = builder
          .forLesson(lesson, seed: 3)
          .whereType<ChoiceExercise>()
          .where((e) => e.kind == ChoiceKind.article);
      for (final e in ex) {
        expect(e.options, ['der', 'die', 'das']);
        expect(e.options[e.answerIndex], e.word.article);
      }
    });
  });
}

void frenchTests() {
  group('French specifics', () {
    late LanguageContent content;
    late ExerciseBuilder builder;

    setUpAll(() async {
      content = await LanguageContent.load('fr', bundle: FileAssetBundle());
      builder = ExerciseBuilder(
        content,
        LanguageTools.forPack(content.pack, content.words.values),
      );
    });

    test('the pack declares its articles, accent keys and accent folding', () {
      expect(content.pack.articles, ['un', 'une']);
      expect(content.pack.specialKeys, contains('é'));
      expect(content.pack.specialKeys, contains('ç'));
      expect(content.pack.typingFold, 'accents');
      expect(content.pack.ttsLocale, 'fr-FR');
      expect(content.pack.hasRomanization, isFalse);
    });

    test('nouns carry un or une, the lemma and a note for odd plurals', () {
      final nouns = content.allWords.where((w) => w.article != null);
      expect(nouns.length, greaterThan(2800));
      for (final w in nouns) {
        expect(w.text, '${w.article} ${w.lemma}');
        expect(const {'un', 'une'}, contains(w.article));
      }
      expect(
        nouns.where((w) => w.note.startsWith('Plural: les ')).length,
        greaterThan(30),
      );
      final maison = content.allWords.firstWhere((w) => w.lemma == 'maison');
      expect(maison.text, 'une maison');
      final chat = content.allWords.firstWhere((w) => w.lemma == 'chat');
      expect(chat.text, 'un chat');
    });

    test(
      'every word has a meaning, no romanization, and level 1 has examples',
      () {
        for (final w in content.allWords) {
          expect(w.meanings, isNotEmpty, reason: w.text);
          expect(w.meanings.first.trim(), isNotEmpty, reason: w.text);
          expect(w.romanization, isEmpty);
        }
        final a1 = content.allWords.where((w) => w.level == 1);
        final withExample = a1.where((w) => w.exampleIds.isNotEmpty).length;
        expect(withExample, greaterThan(a1.length * 0.97));
      },
    );

    test('vocabulary lessons practise articles and spelling, not strokes', () {
      var articles = 0;
      var typed = 0;
      var strokes = 0;
      for (final lesson in content.levelByNumber(1)!.lessons) {
        if (lesson.type != LessonType.vocab) continue;
        final ex = builder.forLesson(lesson, seed: 7);
        articles += ex
            .whereType<ChoiceExercise>()
            .where((e) => e.kind == ChoiceKind.article)
            .length;
        typed += ex.whereType<TypeExercise>().length;
        strokes += ex.whereType<WriteExercise>().length;
      }
      expect(articles, greaterThan(30));
      expect(typed, greaterThan(80));
      expect(strokes, 0);
    });

    test('article questions offer un and une with one right answer', () {
      // the first A2 lesson holds numbers and phrases; take one with nouns
      final lesson = content
          .levelByNumber(2)!
          .lessons
          .where((l) => l.type == LessonType.vocab)
          .firstWhere(
            (l) => l.wordIds.any((id) => content.words[id]!.article != null),
          );
      final ex = builder
          .forLesson(lesson, seed: 3)
          .whereType<ChoiceExercise>()
          .where((e) => e.kind == ChoiceKind.article);
      expect(ex, isNotEmpty);
      for (final e in ex) {
        expect(e.options, ['un', 'une']);
        expect(e.options[e.answerIndex], e.word.article);
      }
    });

    test('grammar points have 3 or 4 examples, quizzes and order tiles', () {
      expect(content.grammar.length, 60);
      for (final g in content.grammar.values) {
        expect(g.examples.length, inInclusiveRange(3, 4), reason: g.id);
        expect(g.id, startsWith('f'));
      }
    });
  });
}

void packTests(String lang) {
  late LanguageContent content;
  late ExerciseBuilder builder;

  setUpAll(() async {
    content = await LanguageContent.load(lang, bundle: FileAssetBundle());
    builder = ExerciseBuilder(
      content,
      LanguageTools.forPack(content.pack, content.words.values),
    );
  });

  test('content loads with the expected shape', () {
    expect(content.pack.levels.length, 6);
    if (lang == 'zh') {
      expect(content.words.length, greaterThan(4900));
      expect(content.grammar.length, 62);
      expect(content.levels['hsk1']!.lessons.length, 34);
    } else {
      expect(content.words.length, greaterThan(lang == 'ko' ? 7000 : 5500));
      expect(content.grammar.length, 60);
      expect(content.levelByNumber(1)!.info.id, lang == 'ko' ? 't1' : 'a1');
    }
  });

  test(
    'every lesson of every level builds valid exercises within 15 minutes',
    () {
      final over = <String>[];
      var lessons = 0;
      final byType = <LessonType, List<int>>{};
      for (final level in content.levels.values) {
        for (final lesson in level.lessons) {
          lessons++;
          final ex = builder.forLesson(lesson, seed: lesson.id.hashCode);
          expect(ex, isNotEmpty, reason: lesson.id);
          for (final e in ex) {
            if (e is ChoiceExercise) {
              // gender questions offer the articles only (French: un, une)
              expect(
                e.options.length,
                greaterThanOrEqualTo(e.kind == ChoiceKind.article ? 2 : 3),
                reason: '${lesson.id} ${e.kind} ${e.word.text}',
              );
              expect(
                e.options.toSet().length,
                e.options.length,
                reason: '${lesson.id} ${e.kind} ${e.word.text} ${e.options}',
              );
              expect(e.answerIndex, inInclusiveRange(0, e.options.length - 1));
            }
            if (e is SentenceChoiceExercise) {
              expect(e.options[e.answerIndex], e.sentence.translation);
              expect(e.options.length, greaterThanOrEqualTo(3));
            }
            if (e is OrderExercise) {
              expect(e.bank.toList()..sort(), e.answerTiles.toList()..sort());
            }
            if (e is GrammarChoiceExercise) {
              expect(e.answerIndex, isNonNegative);
            }
          }
          final total = ex.fold<int>(0, (a, e) => a + seconds(e));
          byType.putIfAbsent(lesson.type, () => []).add(total);
          if (total > 15 * 60) over.add('${lesson.id}: ${total ~/ 60} min');
        }
      }
      for (final e in byType.entries) {
        final list = e.value..sort();
        // ignore: avoid_print
        print(
          '${e.key.name}: n=${list.length} min=${list.first ~/ 60}m '
          'median=${list[list.length ~/ 2] ~/ 60}m max=${list.last ~/ 60}m',
        );
      }
      // ignore: avoid_print
      print('$lessons lessons, over 15 min: $over');
      expect(over, isEmpty);
    },
  );

  test('same seed gives the same lesson', () {
    final lesson = content.levelByNumber(1)!.lessons.first;
    String sig(List<Exercise> l) => l.map((e) => e.runtimeType).join(',');
    expect(
      sig(builder.forLesson(lesson, seed: 5)),
      sig(builder.forLesson(lesson, seed: 5)),
    );
  });

  test('review builds a choice per word', () {
    final ex = builder.forReview([1, 2, 3, 4, 5], seed: 1);
    expect(ex.whereType<ChoiceExercise>().length, 5);
  });
}

void koreanTests() {
  group('Korean specifics', () {
    late LanguageContent content;
    late ExerciseBuilder builder;

    setUpAll(() async {
      content = await LanguageContent.load('ko', bundle: FileAssetBundle());
      builder = ExerciseBuilder(
        content,
        LanguageTools.forPack(content.pack, content.words.values),
      );
    });

    test('every word is Hangul with a romanization and a meaning', () {
      expect(content.allWords.length, greaterThan(7000));
      for (final w in content.allWords) {
        expect(RegExp(r'^[가-힣 ]+$').hasMatch(w.text), isTrue, reason: w.text);
        expect(w.romanization, isNotEmpty, reason: w.text);
        expect(w.meanings, isNotEmpty, reason: w.text);
        expect(w.meanings.first, isNot(startsWith('(')), reason: w.text);
      }
    });

    test('romanization follows the Revised Romanization sound rules', () {
      expect(romanizeHangul('한국어'), 'hangugeo');
      expect(romanizeHangul('감사합니다'), 'gamsahamnida');
      expect(romanizeHangul('같이'), 'gachi');
      expect(romanizeHangul('독립'), 'dongnip');
      expect(romanizeHangul('좋아요'), 'joayo');
      expect(romanizeHangul('설날'), 'seollal');
    });

    test('no question offers two options that mean the same thing', () {
      String key(String m) => m
          .toLowerCase()
          .replaceAll(RegExp(r'\([^)]*\)'), '')
          .replaceAll(RegExp(r'\s+'), ' ')
          .trim();
      final thanks = content.allWords.firstWhere((w) => w.lemma == '감사합니다');
      for (var seed = 0; seed < 40; seed++) {
        final steps = builder.forReview([thanks.id], seed: seed);
        for (final c in steps.whereType<ChoiceExercise>()) {
          if (c.kind == ChoiceKind.meaningWord ||
              c.kind == ChoiceKind.listenWord) {
            continue;
          }
          final keys = c.options.map(key).toList();
          expect(keys.toSet().length, keys.length, reason: '${c.options}');
        }
      }
    });

    test('speech is judged by jamo with the dictionary form accepted', () {
      final tools = KoreanTools();
      final word = content.allWords.firstWhere((w) => w.lemma == '먹다');
      expect(tools.matchWord(word: word, heard: '먹다'), SpeechMatch.exact);
      expect(tools.matchWord(word: word, heard: '먹어요'), SpeechMatch.exact);
      expect(tools.matchWord(word: word, heard: '학교'), SpeechMatch.miss);
      final school = content.allWords.firstWhere((w) => w.lemma == '학교');
      expect(tools.matchWord(word: school, heard: '학교에 가요'), SpeechMatch.exact);
      expect(tools.matchWord(word: school, heard: '학고'), SpeechMatch.close);
      expect(tools.similarity('저는 학생이에요', '저는 학생이에요'), 1);
      expect(tools.similarity('저는 학생이에요', '저는'), closeTo(0.5, 0.01));
      expect(tools.segment('저는 학교에 가요.'), ['저는', '학교에', '가요']);
      expect(tools.romanizeTile('학교에'), 'hakgyoe');
    });

    test(
      'vocabulary lessons include Hangul typing, no articles or strokes',
      () {
        final level = content.levels.values.first;
        final lesson = level.units.first.lessons.first;
        final steps = builder.forLesson(lesson, seed: 1);
        expect(steps.whereType<TypeExercise>(), isNotEmpty);
        expect(steps.whereType<WriteExercise>(), isEmpty);
        expect(
          steps.whereType<ChoiceExercise>().where(
            (c) => c.kind == ChoiceKind.article,
          ),
          isEmpty,
        );
      },
    );
  });
}
