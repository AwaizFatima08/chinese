import 'package:flutter_test/flutter_test.dart';
import 'package:lingodaily/features/lesson/views/type_view.dart';
import 'package:lingodaily/languages/language_content.dart';
import 'package:lingodaily/languages/language_tools.dart';
import 'package:lingodaily/languages/models.dart';
import 'package:lingodaily/languages/pinyin_lookup.dart';

import 'helpers/file_bundle.dart';

void main() {
  late LanguageContent content;
  late LanguageTools tools;

  Word word(String text) => content.allWords.firstWhere((w) => w.text == text);

  setUpAll(() async {
    content = await LanguageContent.load('fr', bundle: FileAssetBundle());
    tools = LanguageTools.forPack(content.pack, content.words.values);
  });

  group('matching a spoken word', () {
    test('a noun is accepted with or without its article', () {
      final maison = word('une maison');
      expect(
        tools.matchWord(word: maison, heard: 'une maison'),
        SpeechMatch.exact,
      );
      expect(tools.matchWord(word: maison, heard: 'maison'), SpeechMatch.exact);
      expect(
        tools.matchWord(word: maison, heard: 'Une maison blanche'),
        SpeechMatch.exact,
      );
    });

    test('the wrong article is close; the definite article is fine', () {
      final chat = word('un chat');
      expect(tools.matchWord(word: chat, heard: 'une chat'), SpeechMatch.close);
      expect(tools.matchWord(word: chat, heard: 'le chat'), SpeechMatch.exact);
    });

    test('accents, elision and digits are forgiven', () {
      final ecole = content.allWords.firstWhere((w) => w.lemma == 'école');
      expect(tools.matchWord(word: ecole, heard: 'ecole'), SpeechMatch.exact);
      expect(tools.matchWord(word: ecole, heard: "l'école"), SpeechMatch.exact);
      final deux = word('deux');
      expect(tools.matchWord(word: deux, heard: '2'), SpeechMatch.exact);
    });

    test('a different word is a miss; one letter off is close', () {
      final maison = word('une maison');
      expect(tools.matchWord(word: maison, heard: 'un chat'), SpeechMatch.miss);
      expect(tools.matchWord(word: maison, heard: ''), SpeechMatch.miss);
      final gare = content.allWords.firstWhere((w) => w.lemma == 'gare');
      expect(tools.matchWord(word: gare, heard: 'garre'), SpeechMatch.close);
    });
  });

  group('sentences', () {
    test('similarity is by words and ignores accents and case', () {
      expect(tools.similarity('Je suis étudiant.', 'je suis etudiant'), 1);
      expect(tools.similarity('Où habites-tu ?', 'ou habites tu'), 1);
      expect(tools.similarity('Je suis étudiant', ''), 0);
      expect(
        tools.similarity('Nous habitons à Paris', 'nous habitons à Lyon'),
        closeTo(0.75, 0.01),
      );
    });

    test('tiles drop punctuation and lower an opening function word', () {
      expect(tools.segment("J'aime le thé."), ["j'aime", 'le', 'thé']);
      expect(tools.segment("L'été est chaud."), ["l'été", 'est', 'chaud']);
      expect(tools.segment('Tu viens ?'), ['tu', 'viens']);
      expect(tools.segment('Marie arrive demain.'), [
        'Marie',
        'arrive',
        'demain',
      ]);
      expect(tools.segment('« Bonjour ! », dit-elle.'), [
        'bonjour',
        'dit-elle',
      ]);
    });

    test('French tiles carry no romanization', () {
      expect(tools.romanizeTile('maison'), isNull);
    });
  });

  group('typing', () {
    test('a missing accent is accepted, a wrong letter is not', () {
      expect(foldAccents('Une école'), foldAccents('une ecole'));
      expect(foldAccents("l'œuf"), foldAccents("l'oeuf"));
      expect(foldAccents('Ça va'), foldAccents('ca va'));
      expect(foldAccents('une ecole'), isNot(foldAccents('une ecoles')));
    });
  });
}
