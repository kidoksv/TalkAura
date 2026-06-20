import 'package:dio/dio.dart';
import '../models/translation.dart';
import 'api_client.dart';

class TranslationService {
  final _client = ApiClient.instance;

  Future<Translation> translate(String text, String sourceLang, String targetLang) async {
    final res = await _client.dio.post('/translations', data: {'text': text, 'source_lang': sourceLang, 'target_lang': targetLang});
    return Translation.fromJson(res.data as Map<String, dynamic>);
  }

  Future<List<Translation>> history() async {
    final res = await _client.dio.get('/translations/history');
    return (res.data as List).map((e) => Translation.fromJson(e as Map<String, dynamic>)).toList();
  }

  Future<void> favorite(Translation item) async {
    await _client.dio.post('/translations/favorites', data: {'source_text': item.sourceText, 'translated_text': item.translatedText, 'tags': <String>[]});
  }

  Future<Map<String, dynamic>> ocr(MultipartFile image, String sourceLang, String targetLang) async {
    final form = FormData.fromMap({'file': image});
    final res = await _client.dio.post('/media/ocr?source_lang=$sourceLang&target_lang=$targetLang', data: form);
    return res.data as Map<String, dynamic>;
  }
}
