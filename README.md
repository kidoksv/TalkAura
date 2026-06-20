# AI Translator

跨平台实时 AI 翻译系统，支持 Android、iOS、macOS、Windows、Web Browser 一套 Flutter 代码运行，后端使用 Python FastAPI、PostgreSQL、Redis、WebSocket、Docker。

## 阶段 1：数据库

完整 SQL 在 `sql/001_init.sql`，包含：

- `users`
- `user_profiles`
- `email_verification_codes`
- `refresh_tokens`
- `translation_history`
- `favorite_categories`
- `favorites`
- `plans`
- `subscriptions`
- `usage_logs`
- `conversation_messages`
- `ocr_jobs`

## 阶段 2：后端

后端目录：`backend/`

- REST API: FastAPI
- WebSocket: `/ws/voice`, `/ws/conversation`
- AI 翻译: `backend/services/translation_service.py`
- STT: Deepgram realtime wrapper
- TTS: ElevenLabs wrapper with Redis cache
- OCR: OpenCV + Tesseract
- Auth: JWT + refresh token
- Rate limit: SlowAPI

本地运行：

```bash
cp .env.example .env
docker compose up --build
```

打开：

- API health: `http://localhost:8000/health`
- Swagger: `http://localhost:8000/docs`
- OpenAPI: `http://localhost:8000/api/v1/openapi.json`

如果没有配置第三方密钥，翻译、TTS 会使用 demo fallback，方便跑通主流程。

## 阶段 3：Flutter 前端

Flutter 目录：`flutter_app/`

目录结构：

```text
lib/
  pages/
    login_page.dart
    home_page.dart
    realtime_voice_page.dart
    conversation_page.dart
    ocr_page.dart
    history_page.dart
    favorites_page.dart
    profile_page.dart
  widgets/
    app_shell.dart
    language_picker.dart
  models/
    user.dart
    translation.dart
  services/
    api_client.dart
    auth_service.dart
    translation_service.dart
    voice_socket_service.dart
  providers/
    auth_provider.dart
    translation_provider.dart
  routes/
    app_routes.dart
  utils/
    constants.dart
  theme/
    app_theme.dart
```

FastAPI 目录结构：

```text
backend/
  api/
    routes/
  services/
  models/
  schemas/
  middlewares/
  websocket/
  tasks/
  config/
  alembic/
```

运行：

```bash
cd flutter_app
flutter pub get
flutter run -d chrome --dart-define=API_BASE_URL=http://localhost:8000/api/v1 --dart-define=WS_BASE_URL=ws://localhost:8000
```

主要页面：

- 登录/注册
- 文本翻译
- 实时语音翻译
- 双人对话模式
- OCR 翻译
- 历史记录
- 收藏夹
- 个人资料

## 阶段 4：Docker 部署

- `docker-compose.yml`
- `backend/Dockerfile`
- `nginx/nginx.conf`
- `.env.example`
- `scripts/run_dev.sh`
- `scripts/migrate.sh`
- `backend/logging.json`

## 阶段 5：AWS 上线

生产部署文档在 `docs/AWS_DEPLOYMENT.md`，覆盖 CloudFront、ALB、EC2、RDS PostgreSQL、Redis、S3、SES、WAF、监控、备份、自动扩容。

## API 文档

接口文档在 `docs/API.md`。启动服务后，Swagger 自动生成在 `/docs`。
