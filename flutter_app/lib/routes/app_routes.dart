import 'package:flutter/material.dart';
import '../pages/conversation_page.dart';
import '../pages/favorites_page.dart';
import '../pages/history_page.dart';
import '../pages/home_page.dart';
import '../pages/login_page.dart';
import '../pages/ocr_page.dart';
import '../pages/profile_page.dart';
import '../pages/realtime_voice_page.dart';

class AppRoutes {
  static const login = '/login';
  static const home = '/';
  static const voice = '/voice';
  static const conversation = '/conversation';
  static const ocr = '/ocr';
  static const history = '/history';
  static const favorites = '/favorites';
  static const profile = '/profile';

  static final routes = <String, WidgetBuilder>{
    login: (_) => const LoginPage(),
    home: (_) => const HomePage(),
    voice: (_) => const RealtimeVoicePage(),
    conversation: (_) => const ConversationPage(),
    ocr: (_) => const OcrPage(),
    history: (_) => const HistoryPage(),
    favorites: (_) => const FavoritesPage(),
    profile: (_) => const ProfilePage(),
  };
}
