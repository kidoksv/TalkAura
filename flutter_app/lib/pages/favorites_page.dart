import 'package:flutter/material.dart';
import '../widgets/app_shell.dart';

class FavoritesPage extends StatelessWidget {
  const FavoritesPage({super.key});

  @override
  Widget build(BuildContext context) {
    return const AppShell(
      title: '收藏夹',
      child: Center(child: Text('收藏分类、标签和搜索接口已在后端提供，可按业务 UI 继续扩展。')),
    );
  }
}
