import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lingodaily/core/providers.dart';
import 'package:lingodaily/core/theme/app_theme.dart';
import 'package:lingodaily/features/lesson/exercise.dart';
import 'package:lingodaily/features/lesson/views/type_view.dart';
import 'package:lingodaily/l10n/l10n.dart';

import 'helpers/test_app.dart';

/// The accent keys above the typing field once overflowed on a phone
/// (Oppo, 2026-12-01): French has 12 keys, German 4. On the
/// A12 at 1.3x text (about 339 dp) every key must still show and type, and
/// Check must work when the answer was typed with the keys alone.
void main() {
  for (final lang in ['fr', 'de']) {
    testWidgets('$lang: every accent key fits and types at 339 dp, 1.3x', (
      tester,
    ) async {
      tester.view.physicalSize = const Size(339 * 2, 705 * 2);
      tester.view.devicePixelRatio = 2;
      tester.platformDispatcher.textScaleFactorTestValue = 1.3;
      addTearDown(() {
        tester.view.reset();
        tester.platformDispatcher.clearTextScaleFactorTestValue();
      });
      final t = await makeContainer(language: lang);
      addTearDown(t.container.dispose);
      final content = (await tester.runAsync(
        () => t.container.read(contentProvider.future),
      ))!;
      final word = content.allWords.first;
      final answers = <bool>[];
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
                onAnswered: (ok, {reveal}) => answers.add(ok),
              ),
            ),
          ),
        ),
      );
      await tester.pump(const Duration(milliseconds: 200));
      expect(tester.takeException(), isNull);
      final keys = content.pack.specialKeys;
      expect(keys, isNotEmpty);
      for (final k in keys) {
        final key = find.widgetWithText(OutlinedButton, k);
        expect(key, findsOneWidget, reason: k);
        final box = tester.getRect(key);
        expect(box.left, greaterThanOrEqualTo(0), reason: k);
        expect(box.right, lessThanOrEqualTo(339), reason: k);
        await tester.tap(key);
        await tester.pump();
      }
      final typed = tester.widget<TextField>(find.byType(TextField));
      expect(typed.controller!.text, keys.join());
      // Not a password field: ColorOS would show its security keyboard.
      expect(typed.enableSuggestions, isTrue);
      expect(typed.autocorrect, isFalse);
      // Check must work with key letters only.
      await tester.tap(find.text('Check'));
      await tester.pump();
      expect(answers, [false]);
    });
  }
}
