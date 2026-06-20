class Translation {
  Translation({
    required this.sourceText,
    required this.translatedText,
    required this.sourceLang,
    required this.targetLang,
    required this.latencyMs,
    required this.charCount,
    required this.tokens,
    this.id,
    this.createdAt,
  });

  final String? id;
  final String sourceText;
  final String translatedText;
  final String sourceLang;
  final String targetLang;
  final int latencyMs;
  final int charCount;
  final int tokens;
  final DateTime? createdAt;

  factory Translation.fromJson(Map<String, dynamic> json) => Translation(
        id: json['id'] as String?,
        sourceText: json['source_text'] as String,
        translatedText: json['translated_text'] as String,
        sourceLang: json['source_lang'] as String,
        targetLang: json['target_lang'] as String,
        latencyMs: json['latency_ms'] as int? ?? 0,
        charCount: json['char_count'] as int? ?? 0,
        tokens: json['tokens'] as int? ?? 0,
        createdAt: json['created_at'] == null ? null : DateTime.parse(json['created_at'] as String),
      );
}
