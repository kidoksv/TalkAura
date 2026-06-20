import 'package:flutter/material.dart';
import '../services/voice_socket_service.dart';
import '../widgets/app_shell.dart';
import '../widgets/language_picker.dart';

class RealtimeVoicePage extends StatefulWidget {
  const RealtimeVoicePage({super.key});

  @override
  State<RealtimeVoicePage> createState() => _RealtimeVoicePageState();
}

class _RealtimeVoicePageState extends State<RealtimeVoicePage> {
  final socket = VoiceSocketService();
  final manualText = TextEditingController();
  final events = <String>[];
  String sourceLang = 'auto';
  String targetLang = 'en';
  bool connected = false;

  void start() {
    socket.connect(sourceLang: sourceLang == 'auto' ? 'multi' : sourceLang, targetLang: targetLang).listen((event) {
      setState(() => events.insert(0, '${event['type']}: ${event['translated_text'] ?? event['text'] ?? ''}'));
    });
    setState(() => connected = true);
  }

  @override
  Widget build(BuildContext context) {
    return AppShell(
      title: '实时语音翻译',
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Row(children: [
            Expanded(child: LanguagePicker(value: sourceLang, onChanged: (v) => setState(() => sourceLang = v))),
            const SizedBox(width: 12),
            Expanded(child: LanguagePicker(value: targetLang, allowAuto: false, onChanged: (v) => setState(() => targetLang = v))),
          ]),
          const SizedBox(height: 12),
          FilledButton.icon(onPressed: connected ? null : start, icon: const Icon(Icons.mic), label: const Text('开始连接')),
          const SizedBox(height: 12),
          TextField(controller: manualText, decoration: const InputDecoration(labelText: '本地无麦克风权限时可用文字模拟语音输入')),
          TextButton(onPressed: connected ? () => socket.sendText(manualText.text, sourceLang) : null, child: const Text('发送模拟语音文本')),
          for (final item in events) Card(child: ListTile(title: Text(item))),
        ],
      ),
    );
  }

  @override
  void dispose() {
    socket.dispose();
    manualText.dispose();
    super.dispose();
  }
}
