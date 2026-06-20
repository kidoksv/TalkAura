import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/auth_provider.dart';
import '../routes/app_routes.dart';

class LoginPage extends StatefulWidget {
  const LoginPage({super.key});

  @override
  State<LoginPage> createState() => _LoginPageState();
}

class _LoginPageState extends State<LoginPage> {
  final email = TextEditingController(text: 'demo@example.com');
  final password = TextEditingController(text: 'password123');
  bool registerMode = false;

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthProvider>();
    return Scaffold(
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 420),
          child: Card(
            margin: const EdgeInsets.all(24),
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Text('AI Translator', style: Theme.of(context).textTheme.headlineMedium),
                  const SizedBox(height: 24),
                  TextField(controller: email, decoration: const InputDecoration(labelText: '邮箱')),
                  const SizedBox(height: 12),
                  TextField(controller: password, obscureText: true, decoration: const InputDecoration(labelText: '密码')),
                  const SizedBox(height: 16),
                  FilledButton(
                    onPressed: auth.loading ? null : () async {
                      if (registerMode) {
                        await auth.register(email.text, password.text);
                      } else {
                        await auth.login(email.text, password.text);
                      }
                      if (context.mounted) Navigator.pushReplacementNamed(context, AppRoutes.home);
                    },
                    child: Text(registerMode ? '注册并登录' : '登录'),
                  ),
                  TextButton(onPressed: () => setState(() => registerMode = !registerMode), child: Text(registerMode ? '已有账号，去登录' : '没有账号，注册')),
                  TextButton(onPressed: () {}, child: const Text('Google / Apple 登录入口')),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
