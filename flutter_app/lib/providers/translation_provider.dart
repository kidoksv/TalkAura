import 'package:flutter/material.dart';
import '../models/translation.dart';
import '../services/translation_service.dart';

class TranslationProvider extends ChangeNotifier {
  final _service = TranslationService();
  Translation? current;
  bool loading = false;

  Future<void> translate(String text, String sourceLang, String targetLang) async {
    loading = true;
    notifyListeners();
    current = await _service.translate(text, sourceLang, targetLang);
    loading = false;
    notifyListeners();
  }

  Future<List<Translation>> history() => _service.history();

  Future<void> favoriteCurrent() async {
    final item = current;
    if (item != null) await _service.favorite(item);
  }
}
