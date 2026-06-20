class AppUser {
  AppUser({required this.id, required this.email, this.avatar, required this.plan, this.nickname});

  final String id;
  final String email;
  final String? avatar;
  final String plan;
  final String? nickname;

  factory AppUser.fromJson(Map<String, dynamic> json) => AppUser(
        id: json['id'] as String,
        email: json['email'] as String,
        avatar: json['avatar'] as String?,
        plan: json['plan'] as String,
        nickname: json['profile']?['nickname'] as String?,
      );
}
