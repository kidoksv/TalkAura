import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';
import '../providers/translation_provider.dart';
import '../widgets/app_shell.dart';
import '../widgets/language_picker.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  final text = TextEditingController();
  String sourceLang = 'auto';
  String targetLang = 'en';

  @override
  Widget build(BuildContext context) {
    final provider = context.watch<TranslationProvider>();
    final result = provider.current;
    return AppShell(
      title: '文本翻译',
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Row(children: [
            Expanded(child: LanguagePicker(value: sourceLang, onChanged: (v) => setState(() => sourceLang = v))),
            const SizedBox(width: 12),
            Expanded(child: LanguagePicker(value: targetLang, allowAuto: false, onChanged: (v) => setState(() => targetLang = v))),
          ]),
          const SizedBox(height: 12),
          TextField(controller: text, minLines: 5, maxLines: 10, decoration: const InputDecoration(labelText: '输入文字')),
          const SizedBox(height: 12),
          FilledButton(onPressed: provider.loading ? null : () => provider.translate(text.text, sourceLang, targetLang), child: const Text('翻译')),
          if (result != null) Card(
            margin: const EdgeInsets.only(top: 16),
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                SelectableText(result.translatedText, style: Theme.of(context).textTheme.titleLarge),
                const SizedBox(height: 12),
                Text('耗时 ${result.latencyMs}ms · 字符 ${result.charCount} · Tokens ${result.tokens}'),
                Row(children: [
                  TextButton.icon(onPressed: () => Clipboard.setData(ClipboardData(text: result.translatedText)), icon: const Icon(Icons.copy), label: const Text('复制')),
                  TextButton.icon(onPressed: provider.favoriteCurrent, icon: const Icon(Icons.star_border), label: const Text('收藏')),
                ]),
              ]),
            ),
          ),
        ],
      ),
    );
  }
}
