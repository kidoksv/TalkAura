import 'dart:convert';
import 'dart:typed_data';
import 'package:web_socket_channel/web_socket_channel.dart';
import '../utils/constants.dart';

class VoiceSocketService {
  WebSocketChannel? _channel;

  Stream<Map<String, dynamic>> connect({String sourceLang = 'multi', String targetLang = 'en'}) {
    final uri = Uri.parse('${AppConfig.wsBaseUrl}/ws/voice?source_lang=$sourceLang&target_lang=$targetLang');
    _channel = WebSocketChannel.connect(uri);
    return _channel!.stream.map((event) => jsonDecode(event as String) as Map<String, dynamic>);
  }

  void sendAudio(Uint8List chunk) => _channel?.sink.add(chunk);

  void sendText(String text, String sourceLang) {
    _channel?.sink.add(jsonEncode({'type': 'text', 'text': text, 'source_lang': sourceLang}));
  }

  void dispose() => _channel?.sink.close();
}
