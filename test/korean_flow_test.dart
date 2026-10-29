import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lingodaily/core/providers.dart';
import 'package:lingodaily/core/theme/app_theme.dart';
import 'package:lingodaily/features/lesson/exercise.dart';
import 'package:lingodaily/features/lesson/exercise_builder.dart';
import 'package:lingodaily/features/lesson/session.dart';
import 'package:lingodaily/features/lesson/views/type_view.dart';
import 'package:lingodaily/features/progress/progress_state.dart';
import 'package:lingodaily/l10n/l10n.dart';
import 'package:lingodaily/languages/language_content.dart';
import 'package:lingodaily/languages/language_tools.dart';
import 'package:lingodaily/languages/models.dart';

import 'helpers/file_bundle.dart';
import 'helpers/test_app.dart';

/// Plays a whole session, answering everything right.
Future<void> playAll(
  ProviderContainer c,
  TestClock time,
  SessionRequest request,
) async {
  final sub = c.listen(sessionProvider(request), (_, _) {});
  final notifier = c.read(sessionProvider(request).notifier);
  var guard = 0;
  while (!c.read(sessionProvider(request)).finished && guard++ < 500) {
    final ex = c.read(sessionProvider(request)).current!;
    time.now = time.now.add(const Duration(seconds: 12));
    if (ex.needsAnswer) notifier.answered(correct: true);
    notifier.next();
  }
  sub.close();
}

void main() {
  late LanguageContent content;
  late ExerciseBuilder builder;

  setUpAll(() async {
    content = await LanguageContent.load('ko', bundle: FileAssetBundle());
    builder = ExerciseBuilder(
      content,
      LanguageTools.forPack(content.pack, content.words.values),
    );
  });

  test('word-order tiles rebuild every Korean sentence they are made from', () {
    var orders = 0;
    for (final level in content.levels.values) {
      for (final lesson in level.lessons) {
        for (final e in builder.forLesson(lesson, seed: lesson.id.hashCode)) {
          if (e is! OrderExercise) continue;
          orders++;
          final joined = e.answerTiles.join(' ');
          final expected = e.fullText
              .replaceAll(RegExp('[“”‘’"\']'), '')
              .replaceAll(RegExp(r'[.,!?…~;:()]'), ' ')
              .trim()
              .split(RegExp(r'\s+'))
              .join(' ');
          expect(joined, expected, reason: '${lesson.id}: ${e.fullText}');
          expect([...e.bank]..sort(), [...e.answerTiles]..sort());
          expect(
            e.answerTiles.length,
            inInclusiveRange(2, 8),
            reason: '${lesson.id}: ${e.fullText}',
          );
          expect(e.answerTiles.every((t) => t.isNotEmpty), isTrue);
        }
      }
    }
    expect(orders, greaterThan(500));
  });

  test(
    'one-syllable words are only linked to sentences that really use them',
    () {
      // Forms that count as the word; anything else in its example list is a false link.
      const forms = {
        '이다': ['이에요', '예요', '입니다', '이다', '이었', '였', '이야', '이라', '인데', '이고'],
        '좋다': ['좋'],
        '크다': ['큰', '커', '크', '컸', '큽'],
        '입다': ['입'],
        '가다': ['가', '갑', '간', '갈', '갔', '가는'],
        '오다': ['오', '와', '왔', '온', '올', '옵'],
        '하다': ['하', '해', '했', '합', '한', '할'],
        '보다': ['보', '봐', '봤', '본', '볼', '봅'],
      };
      for (final e in forms.entries) {
        final w = content.allWords.firstWhere((x) => x.lemma == e.key);
        for (final id in w.exampleIds) {
          final text = content.sentences[id]!.text;
          expect(
            e.value.any(text.contains),
            isTrue,
            reason: '${e.key} linked to "$text"',
          );
        }
      }
    },
  );

  test('every example sentence has a translation and a romanization', () {
    for (final s in content.sentences.values) {
      expect(s.translation.trim(), isNotEmpty, reason: s.text);
      expect(s.romanization.trim(), isNotEmpty, reason: s.text);
      expect(RegExp(r'[가-힣]').hasMatch(s.text), isTrue, reason: s.text);
    }
  });

  test(
    'finishing the first ten Korean lessons saves words, stars and time',
    () async {
      final t = await makeContainer(language: 'ko');
      final c = t.container;
      addTearDown(c.dispose);
      await c.read(contentProvider.future);
      await c.read(progressProvider.future);
      final lessons = [
        for (final u in content.levels.values.first.units)
          for (final l in u.lessons)
            if (l.type == LessonType.vocab) l,
      ].take(10);
      for (final lesson in lessons) {
        final request = SessionRequest.lesson(lesson.id, seed: 5);
        await playAll(c, t.time, request);
        final result = c
            .read(sessionProvider(request).notifier)
            .result(completed: true);
        expect(result.stars, 3, reason: lesson.id);
        expect(result.outcomes, isNotEmpty, reason: lesson.id);
        await c.read(progressProvider.notifier).saveSession(result);
      }
      final p = c.read(progressProvider).value!;
      expect(p.learnedCount, greaterThan(50));
      expect(p.todayLog.lessons, 10);
    },
  );

  group('typing Hangul', () {
    Future<List<(bool, String?)>> pump(WidgetTester tester, Word word) async {
      final t = await makeContainer(language: 'ko');
      addTearDown(t.container.dispose);
      final answers = <(bool, String?)>[];
      await tester.runAsync(() async {
        await t.container.read(contentProvider.future);
      });
      await tester.pumpWidget(
        UncontrolledProviderScope(
          container: t.container,
          child: MaterialApp(
            theme: AppTheme.light(),
            localizationsDelegates: AppLocalizations.localizationsDelegates,
            supportedLocales: AppLocalizations.supportedLocales,
            home: Scaffold(
              body: TypeView(
                exercise: TypeExercise(word: word),
                onAnswered: (ok, {reveal}) => answers.add((ok, reveal)),
              ),
            ),
          ),
        ),
      );
      await tester.runAsync(() => t.container.read(contentProvider.future));
      await tester.pump(const Duration(milliseconds: 200));
      return answers;
    }

    Word word(String lemma) =>
        content.allWords.firstWhere((w) => w.lemma == lemma);

    testWidgets('the right Hangul is accepted, no German letter keys', (
      tester,
    ) async {
      final answers = await pump(tester, word('학교'));
      expect(find.text('ä'), findsNothing);
      expect(find.textContaining('Korean'), findsOneWidget);
      await tester.enterText(find.byType(TextField), '학교');
      await tester.pump();
      await tester.tap(find.text('Check'));
      await tester.pump();
      expect(answers.single.$1, isTrue);
    });

    testWidgets('a wrong spelling is marked wrong and shows the answer', (
      tester,
    ) async {
      final answers = await pump(tester, word('학교'));
      await tester.enterText(find.byType(TextField), '학고');
      await tester.pump();
      await tester.tap(find.text('Check'));
      await tester.pump();
      expect(answers.single, (false, '학교'));
    });

    testWidgets('Skip is offered and counts as a miss', (tester) async {
      final answers = await pump(tester, word('안녕하세요'));
      await tester.tap(find.text('Skip'));
      await tester.pump();
      expect(answers.single, (false, '안녕하세요'));
    });
  });
}
