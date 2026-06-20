import 'package:flutter/material.dart';
import '../routes/app_routes.dart';

class AppShell extends StatelessWidget {
  const AppShell({super.key, required this.title, required this.child});

  final String title;
  final Widget child;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(title)),
      drawer: Drawer(
        child: ListView(
          children: [
            const DrawerHeader(child: Text('AI Translator', style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold))),
            _item(context, '文本翻译', AppRoutes.home),
            _item(context, '实时语音', AppRoutes.voice),
            _item(context, '双人对话', AppRoutes.conversation),
            _item(context, 'OCR翻译', AppRoutes.ocr),
            _item(context, '历史记录', AppRoutes.history),
            _item(context, '收藏夹', AppRoutes.favorites),
            _item(context, '个人资料', AppRoutes.profile),
          ],
        ),
      ),
      body: SafeArea(child: child),
    );
  }

  ListTile _item(BuildContext context, String title, String route) {
    return ListTile(title: Text(title), onTap: () => Navigator.pushReplacementNamed(context, route));
  }
}
