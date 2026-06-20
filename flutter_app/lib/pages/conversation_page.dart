import 'package:flutter/material.dart';
import '../services/voice_socket_service.dart';
import '../widgets/app_shell.dart';

class ConversationPage extends StatefulWidget {
  const ConversationPage({super.key});

  @override
  State<ConversationPage> createState() => _ConversationPageState();
}

class _ConversationPageState extends State<ConversationPage> {
  final socket = VoiceSocketService();
  final input = TextEditingController();
  final messages = <Map<String, String>>[];
  String speaker = 'A';

  @override
  void initState() {
    super.initState();
    socket.connect(targetLang: 'en').listen((event) {
      setState(() => messages.insert(0, {'speaker': speaker, 'text': event['source_text']?.toString() ?? '', 'translated': event['translated_text']?.toString() ?? ''}));
    });
  }

  @override
  Widget build(BuildContext context) {
    return AppShell(
      title: '双人对话',
      child: Column(children: [
        Padding(
          padding: const EdgeInsets.all(16),
          child: Row(children: [
            SegmentedButton<String>(segments: const [ButtonSegment(value: 'A', label: Text('A 中文')), ButtonSegment(value: 'B', label: Text('B 英文'))], selected: {speaker}, onSelectionChanged: (v) => setState(() => speaker = v.first)),
          ]),
        ),
        Expanded(
          child: ListView(
            reverse: true,
            padding: const EdgeInsets.all(16),
            children: messages.map((m) {
              final isA = m['speaker'] == 'A';
              return Align(
                alignment: isA ? Alignment.centerLeft : Alignment.centerRight,
                child: Card(child: Padding(padding: const EdgeInsets.all(12), child: Text('${m['speaker']} · ${DateTime.now().hour}:${DateTime.now().minute}\n${m['text']}\n${m['translated']}'))),
              );
            }).toList(),
          ),
        ),
        Padding(
          padding: const EdgeInsets.all(16),
          child: Row(children: [
            Expanded(child: TextField(controller: input, decoration: const InputDecoration(labelText: '输入当前讲话内容'))),
            IconButton(onPressed: () => socket.sendText(input.text, speaker == 'A' ? 'zh' : 'en'), icon: const Icon(Icons.send)),
          ]),
        ),
      ]),
    );
  }
}
