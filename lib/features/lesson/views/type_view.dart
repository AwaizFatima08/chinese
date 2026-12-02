import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../core/providers.dart';

import '../../../core/theme/app_theme.dart';
import '../../../core/widgets/speak_button.dart';
import '../../../core/widgets/tone_text.dart';
import '../../../l10n/l10n.dart';
import '../exercise.dart';
import 'view_support.dart';

/// Comparison form: case-insensitive, extra spaces ignored, and the
/// transliterations ae/oe/ue/ss accepted for ä/ö/ü/ß.
String foldGerman(String s) => s
    .trim()
    .toLowerCase()
    .replaceAll(RegExp(r'\s+'), ' ')
    .replaceAll('ä', 'ae')
    .replaceAll('ö', 'oe')
    .replaceAll('ü', 'ue')
    .replaceAll('ß', 'ss');

const _accentFrom = 'àâäéèêëîïôöùûüÿçœæ';
const _accentTo = 'aaaeeeeiioouuuyc';

/// Comparison form for French: as [fold], and a missing accent is accepted
/// (the learner is told to mind it). œ and æ become oe and ae.
String foldAccents(String s) {
  final b = StringBuffer();
  for (final ch in s.trim().toLowerCase().replaceAll('’', "'").runes) {
    final c = String.fromCharCode(ch);
    final i = _accentFrom.indexOf(c);
    if (c == 'œ') {
      b.write('oe');
    } else if (c == 'æ') {
      b.write('ae');
    } else if (i >= 0 && i < _accentTo.length) {
      b.write(_accentTo[i]);
    } else {
      b.write(c);
    }
  }
  return b.toString().replaceAll(RegExp(r'\s+'), ' ');
}

/// Spelling practice: hear a word and type it.
class TypeView extends ConsumerStatefulWidget {
  const TypeView({super.key, required this.exercise, required this.onAnswered});

  final TypeExercise exercise;
  final AnswerCallback onAnswered;

  @override
  ConsumerState<TypeView> createState() => _TypeViewState();
}

class _TypeViewState extends ConsumerState<TypeView> {
  final TextEditingController _controller = TextEditingController();
  final FocusNode _focus = FocusNode();
  bool _checked = false;
  bool _correct = false;

  /// Letters a phone keyboard makes awkward (German umlauts, French
  /// accents), as listed by the pack.
  List<String> get _special =>
      ref.read(contentProvider).value?.pack.specialKeys ?? const [];

  String get _foldMode =>
      ref.read(contentProvider).value?.pack.typingFold ?? '';

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      unawaited(teach(ref, widget.exercise.word.text));
    });
  }

  @override
  void dispose() {
    _controller.dispose();
    _focus.dispose();
    super.dispose();
  }

  String _compare(String s) =>
      _foldMode == 'accents' ? foldAccents(s) : foldGerman(s);

  /// The typed text equals the word letter for letter (case aside), so no
  /// accent was missed.
  bool get _exactAccents =>
      _controller.text.trim().toLowerCase().replaceAll('’', "'") ==
      widget.exercise.word.text.toLowerCase();

  void _insert(String letter) {
    final value = _controller.value;
    final sel = value.selection;
    final start = sel.isValid ? sel.start : value.text.length;
    final end = sel.isValid ? sel.end : value.text.length;
    final text = value.text.replaceRange(start, end, letter);
    // setState too: onChanged only fires for the keyboard, and Check is
    // enabled from the text (a word can be all key letters).
    setState(
      () => _controller.value = TextEditingValue(
        text: text,
        selection: TextSelection.collapsed(offset: start + letter.length),
      ),
    );
  }

  void _skip() {
    final word = widget.exercise.word;
    _focus.unfocus();
    setState(() {
      _checked = true;
      _correct = false;
    });
    widget.onAnswered(false, reveal: word.text);
  }

  void _check() {
    final word = widget.exercise.word;
    final ok = _compare(_controller.text) == _compare(word.text);
    _focus.unfocus();
    setState(() {
      _checked = true;
      _correct = ok;
    });
    answerHaptic(ref, correct: ok);
    widget.onAnswered(ok, reveal: word.text);
  }

  @override
  Widget build(BuildContext context) {
    final l = context.l10n;
    final scheme = context.scheme;
    final word = widget.exercise.word;
    final hangul = ref.read(contentProvider).value?.pack.script == 'hangul';
    final canCheck = _controller.text.trim().isNotEmpty && !_checked;
    final accentSlip =
        _checked && _correct && _foldMode == 'accents' && !_exactAccents;
    final capitalSlip =
        _checked &&
        _correct &&
        word.article != null &&
        _foldMode == 'de' &&
        _controller.text.trim().isNotEmpty &&
        _controller.text.trim().split(' ').last[0] ==
            _controller.text.trim().split(' ').last[0].toLowerCase();
    return ListView(
      padding: const EdgeInsets.fromLTRB(20, 8, 20, 24),
      children: [
        Text(
          l.exTypeTitle,
          textAlign: TextAlign.center,
          style: context.text.titleMedium?.copyWith(
            color: scheme.onSurfaceVariant,
          ),
        ),
        const SizedBox(height: 8),
        Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            SpeakButton(text: word.text, size: 60, label: l.exListenNormal),
            const SizedBox(width: 24),
            SpeakButton(
              text: word.text,
              slow: true,
              size: 48,
              label: l.exListenSlow,
            ),
          ],
        ),
        const SizedBox(height: 12),
        Text(
          word.primaryMeaning,
          textAlign: TextAlign.center,
          style: context.text.titleMedium?.copyWith(
            fontWeight: FontWeight.w700,
          ),
        ),
        const SizedBox(height: 20),
        // Wraps: French has 12 keys, more than one row on a small phone.
        Wrap(
          alignment: WrapAlignment.center,
          spacing: 8,
          runSpacing: 8,
          children: [
            for (final c in _special)
              OutlinedButton(
                onPressed: _checked ? null : () => _insert(c),
                style: OutlinedButton.styleFrom(
                  minimumSize: const Size(52, 48),
                  padding: EdgeInsets.zero,
                ),
                child: Text(c, style: const TextStyle(fontSize: 22)),
              ),
          ],
        ),
        const SizedBox(height: 10),
        TextField(
          controller: _controller,
          focusNode: _focus,
          enabled: !_checked,
          autocorrect: false,
          // Must stay true: Flutter sends enableSuggestions: false to Android
          // as a visible-password field, and ColorOS (Oppo, Realme, OnePlus)
          // then swaps in its own security keyboard with no Korean or Chinese
          // input (seen on an Oppo, 2026-12-02).
          enableSuggestions: true,
          textCapitalization: TextCapitalization.none,
          textInputAction: TextInputAction.done,
          onChanged: (_) => setState(() {}),
          onSubmitted: (_) {
            if (canCheck) _check();
          },
          inputFormatters: [
            FilteringTextInputFormatter.deny(RegExp(r'[\n\t]')),
          ],
          style: const TextStyle(fontSize: 26),
          textAlign: TextAlign.center,
          decoration: InputDecoration(
            hintText: l.exTypeField,
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
            filled: true,
          ),
        ),
        if (hangul && !_checked) ...[
          const SizedBox(height: 8),
          Text(
            l.exTypeKorean,
            textAlign: TextAlign.center,
            style: context.text.bodySmall?.copyWith(
              color: scheme.onSurfaceVariant,
            ),
          ),
        ],
        const SizedBox(height: 20),
        if (_checked) ...[
          Center(
            child: Column(
              children: [
                ScriptText(
                  word.text,
                  article: word.article,
                  style: const TextStyle(fontSize: 30),
                ),
                if (word.note.isNotEmpty)
                  Text(word.note, style: context.text.bodyMedium),
                if (accentSlip)
                  Padding(
                    padding: const EdgeInsets.only(top: 6),
                    child: Text(
                      l.exTypeAccents,
                      textAlign: TextAlign.center,
                      style: context.text.bodyMedium,
                    ),
                  ),
                if (capitalSlip)
                  Padding(
                    padding: const EdgeInsets.only(top: 6),
                    child: Text(l.exTypeHint, style: context.text.bodyMedium),
                  ),
              ],
            ),
          ),
        ] else ...[
          FilledButton(
            onPressed: canCheck ? _check : null,
            child: Text(l.lessonCheck),
          ),
          if (hangul) TextButton(onPressed: _skip, child: Text(l.commonSkip)),
        ],
      ],
    );
  }
}
