import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/translation_provider.dart';
import '../widgets/app_shell.dart';

class HistoryPage extends StatelessWidget {
  const HistoryPage({super.key});

  @override
  Widget build(BuildContext context) {
    final provider = context.read<TranslationProvider>();
    return AppShell(
      title: '历史记录',
      child: FutureBuilder(
        future: provider.history(),
        builder: (context, snapshot) {
          if (!snapshot.hasData) return const Center(child: CircularProgressIndicator());
          final rows = snapshot.data!;
          return ListView.builder(
            padding: const EdgeInsets.all(16),
            itemCount: rows.length,
            itemBuilder: (_, i) => Card(child: ListTile(title: Text(rows[i].translatedText), subtitle: Text(rows[i].sourceText))),
          );
        },
      ),
    );
  }
}
