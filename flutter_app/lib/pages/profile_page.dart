import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/auth_provider.dart';
import '../routes/app_routes.dart';
import '../widgets/app_shell.dart';

class ProfilePage extends StatelessWidget {
  const ProfilePage({super.key});

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthProvider>();
    final user = auth.user;
    return AppShell(
      title: '个人资料',
      child: ListView(padding: const EdgeInsets.all(16), children: [
        ListTile(title: Text(user?.email ?? '未登录'), subtitle: Text('套餐: ${user?.plan ?? '-'}')),
        FilledButton(onPressed: () async {
          await auth.logout();
          if (context.mounted) Navigator.pushReplacementNamed(context, AppRoutes.login);
        }, child: const Text('退出登录')),
      ]),
    );
  }
}
