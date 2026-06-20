#!/usr/bin/env bash
set -euo pipefail

docker compose exec postgres psql -U postgres -d ai_translator -f /docker-entrypoint-initdb.d/001_init.sql
