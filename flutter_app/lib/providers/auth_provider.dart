import 'package:flutter/material.dart';
import '../models/user.dart';
import '../services/auth_service.dart';

class AuthProvider extends ChangeNotifier {
  final _service = AuthService();
  AppUser? user;
  bool loading = false;

  Future<void> loadSession() async {
    try {
      user = await _service.me();
    } catch (_) {
      user = null;
    }
    notifyListeners();
  }

  Future<void> login(String email, String password) async {
    loading = true;
    notifyListeners();
    await _service.login(email, password);
    user = await _service.me();
    loading = false;
    notifyListeners();
  }

  Future<void> register(String email, String password) async {
    await _service.register(email, password);
    await login(email, password);
  }

  Future<void> logout() async {
    await _service.logout();
    user = null;
    notifyListeners();
  }
}
