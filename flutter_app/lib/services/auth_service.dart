import '../models/user.dart';
import 'api_client.dart';

class AuthService {
  final _client = ApiClient.instance;

  Future<void> register(String email, String password) async {
    await _client.dio.post('/auth/register', data: {'email': email, 'password': password});
  }

  Future<void> login(String email, String password) async {
    final res = await _client.dio.post('/auth/login', data: {'email': email, 'password': password});
    await _client.storage.write(key: 'access_token', value: res.data['access_token'] as String);
    await _client.storage.write(key: 'refresh_token', value: res.data['refresh_token'] as String);
  }

  Future<AppUser> me() async {
    final res = await _client.dio.get('/users/me');
    return AppUser.fromJson(res.data as Map<String, dynamic>);
  }

  Future<void> logout() async {
    await _client.storage.deleteAll();
  }
}
