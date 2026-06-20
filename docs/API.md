# AI Translator API

Swagger UI: `http://localhost:8000/docs`

OpenAPI JSON: `http://localhost:8000/api/v1/openapi.json`

## REST API

| Method | Path | Description |
| --- | --- | --- |
| POST | `/api/v1/auth/register` | 邮箱注册 |
| POST | `/api/v1/auth/login` | 邮箱密码登录，返回 JWT 和 Refresh Token |
| POST | `/api/v1/auth/google` | Google 登录入口 |
| POST | `/api/v1/auth/apple` | Apple 登录入口 |
| GET | `/api/v1/users/me` | 当前用户资料 |
| PATCH | `/api/v1/users/me` | 修改昵称、语言偏好、声音角色 |
| POST | `/api/v1/translations` | 文本翻译，记录耗时、字符数、token |
| GET | `/api/v1/translations/history` | 历史记录，支持语言过滤 |
| DELETE | `/api/v1/translations/history/{id}` | 删除历史记录 |
| GET | `/api/v1/translations/history/export.csv` | 导出 CSV |
| GET | `/api/v1/translations/history/export.xlsx` | 导出 Excel |
| GET | `/api/v1/translations/history/export.pdf` | 导出 PDF |
| POST | `/api/v1/translations/favorites` | 添加收藏 |
| GET | `/api/v1/translations/favorites` | 收藏搜索 |
| POST | `/api/v1/media/tts` | TTS 生成音频，Redis 缓存 |
| POST | `/api/v1/media/ocr` | 上传图片 OCR 并翻译 |
| GET | `/api/v1/admin/stats` | 管理后台统计 |
| GET | `/api/v1/admin/users` | 管理后台用户列表 |

## WebSocket API

### `/ws/voice`

Query:

- `source_lang`: `multi`, `zh`, `en`, `ja`, `ko`
- `target_lang`: target language code

Client sends binary audio chunks. Backend streams them to Deepgram. When Deepgram returns a final transcript, backend sends:

```json
{"type":"transcript","text":"hello"}
```

Then OpenAI/Gemini/Claude translation returns:

```json
{"type":"translation","source_text":"hello","translated_text":"你好","source_lang":"auto","target_lang":"zh","latency_ms":320,"char_count":5,"tokens":20}
```

Without `DEEPGRAM_API_KEY`, the endpoint accepts text simulation:

```json
{"type":"text","text":"hello","source_lang":"en"}
```

### `/ws/conversation`

Client sends:

```json
{"speaker":"A","text":"你好","source_lang":"zh","target_lang":"en"}
```

Server replies with translated conversation bubble data.
