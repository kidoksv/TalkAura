class AppConfig {
  static const apiBaseUrl = String.fromEnvironment('API_BASE_URL', defaultValue: 'http://localhost:8000/api/v1');
  static const wsBaseUrl = String.fromEnvironment('WS_BASE_URL', defaultValue: 'ws://localhost:8000');
}

const languages = <String, String>{
  'auto': '自动检测',
  'zh': '中文',
  'en': '英文',
  'ja': '日文',
  'ko': '韩文',
  'ru': '俄文',
  'fr': '法文',
  'de': '德文',
  'es': '西班牙文',
  'ar': '阿拉伯文',
};
