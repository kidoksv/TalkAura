# AWS Production Deployment

## Architecture

CloudFront serves Flutter Web and routes API traffic to ALB. ALB forwards to EC2 Auto Scaling Group running Docker Compose or ECS-compatible containers. PostgreSQL runs on RDS Multi-AZ. Redis runs on ElastiCache. Uploaded avatars, OCR images, and generated audio can be stored in S3. SES sends verification and password reset emails. AWS WAF protects CloudFront and ALB.

## Steps

1. Build Flutter Web: `flutter build web --dart-define=API_BASE_URL=https://api.example.com/api/v1 --dart-define=WS_BASE_URL=wss://api.example.com`.
2. Upload `flutter_app/build/web` to S3 static website bucket.
3. Create CloudFront distribution with S3 origin and ALB origin.
4. Create RDS PostgreSQL 16 Multi-AZ and ElastiCache Redis in private subnets.
5. Launch EC2 instances in private subnets with IAM role for S3 and CloudWatch.
6. Install Docker, copy this repository, create `.env` with production endpoints and secrets, run `docker compose up -d --build`.
7. Configure ALB HTTPS listener with ACM certificate and target group port `80`.
8. Configure Route 53: `app.example.com` to CloudFront and `api.example.com` to ALB.

## Monitoring

- CloudWatch Container logs for backend and Nginx.
- ALB metrics: target 5xx, latency, request count.
- RDS metrics: CPU, free storage, connections, replica lag.
- ElastiCache metrics: memory, evictions, CPU.
- Application metrics: translation count, token usage, STT latency, TTS cache hit ratio.
- Alerts: 5xx > 1%, p95 API latency > 1s, WebSocket disconnect spike, RDS free storage < 20%.

## Backup

- RDS automated backups retained 14-35 days.
- Daily logical dump to encrypted S3 for disaster recovery.
- S3 versioning and lifecycle rules for media.
- Redis is cache-first; enable snapshots only if session cache becomes critical.

## Auto Scaling

- EC2 ASG scales on ALB request count per target and CPU.
- Minimum 2 instances across AZs.
- WebSocket workloads should use target group stickiness or stateless reconnect logic.
- For higher scale, move backend container to ECS Fargate and scale by CPU plus active connection count.

## Security

- JWT access token + persisted refresh token.
- AWS WAF managed rules, IP reputation, rate-based rule.
- RDS and Redis in private subnets only.
- Secrets stored in SSM Parameter Store or Secrets Manager.
- Nginx security headers, CORS allowlist in production.
- SQLAlchemy parameterized queries prevent SQL injection.
- Enable ALB access logs and CloudTrail for audit.
