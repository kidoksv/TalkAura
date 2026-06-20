#!/usr/bin/env bash
set -euo pipefail

curl -s http://localhost:8000/api/v1/openapi.json > docs/openapi.json
echo "OpenAPI exported to docs/openapi.json"
