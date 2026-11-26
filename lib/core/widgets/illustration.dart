import 'package:flutter/material.dart';

/// Illustration name -> the registered cutout PNG (see
/// `assets/ASSET-REGISTER.md`; made with Z-Image-Turbo on homidev).
const _files = <String, String>{
  'welcome': '20261126-1456-chinese-icon-01_cutout.png',
  'lang_zh': '20261126-1503-chinese-icon-02_cutout.png',
  'lang_ko': '20261126-1503-chinese-icon-03_cutout.png',
  'lang_fr': '20261126-1503-chinese-icon-04_cutout.png',
  'lang_de': '20261126-1511-chinese-icon-05_cutout.png',
  'trophy': '20261126-1503-chinese-icon-05_cutout.png',
  'sprout': '20261126-1511-chinese-icon-01_cutout.png',
};

/// A bundled illustration (a transparent PNG made for the app) that falls
/// back to [fallback] when the name is unknown or the file is missing, so a
/// screen never breaks if an image is not shipped.
class Illustration extends StatelessWidget {
  const Illustration(
    this.name, {
    super.key,
    required this.size,
    required this.fallback,
  });

  final String name;
  final double size;
  final Widget fallback;

  @override
  Widget build(BuildContext context) {
    return ExcludeSemantics(
      child: SizedBox(
        width: size,
        height: size,
        child: Image.asset(
          'assets/images/${_files[name] ?? '$name.png'}',
          cacheWidth: (size * MediaQuery.devicePixelRatioOf(context)).round(),
          fit: BoxFit.contain,
          filterQuality: FilterQuality.medium,
          errorBuilder: (_, _, _) => Center(child: fallback),
        ),
      ),
    );
  }
}

/// The picture for a language in lists: its emblem, or the flag emoji when
/// the language has none yet.
class LanguageEmblem extends StatelessWidget {
  const LanguageEmblem({
    super.key,
    required this.id,
    required this.flag,
    this.size = 44,
  });

  final String id;
  final String flag;
  final double size;

  @override
  Widget build(BuildContext context) => Illustration(
    'lang_$id',
    size: size,
    fallback: Text(flag, style: TextStyle(fontSize: size * 0.72)),
  );
}
