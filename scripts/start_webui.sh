#!/usr/bin/env bash
# Open WebUI (Docker Compose) 기동
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
COMPOSE_FILE="$ROOT/docker/open-webui.compose.yaml"

if ! command -v docker >/dev/null 2>&1; then
  echo "❌ Docker가 설치되어 있지 않습니다."
  exit 1
fi

if ! docker info >/dev/null 2>&1; then
  echo "❌ Docker 데몬이 실행 중이 아닙니다. Docker Desktop을 먼저 실행하세요."
  exit 1
fi

echo "▶ Open WebUI 기동 (docker compose up -d)"
docker compose -f "$COMPOSE_FILE" up -d

echo ""
echo "✅ 완료. 브라우저 접속:"
echo "   http://localhost:3000"
echo ""
echo "상태 확인: docker ps | grep open-webui"
echo "종료: docker compose -f $COMPOSE_FILE down"
