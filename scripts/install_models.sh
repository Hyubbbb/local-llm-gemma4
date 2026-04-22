#!/usr/bin/env bash
# Gemma 4 모델 설치 (gemma4:e4b, gemma4:26b)
# 요구 사항: Ollama >= 0.21

set -euo pipefail

REQUIRED_MAJOR=0
REQUIRED_MINOR=21

if ! command -v ollama >/dev/null 2>&1; then
  echo "❌ Ollama가 설치되어 있지 않습니다. https://ollama.com/download 에서 설치하세요."
  exit 1
fi

version_line=$(ollama --version 2>&1 | tail -1)
version=$(echo "$version_line" | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1 || true)

if [[ -z "$version" ]]; then
  echo "⚠️  Ollama 버전 파싱 실패: $version_line"
  echo "   계속 진행합니다..."
else
  major=$(echo "$version" | cut -d. -f1)
  minor=$(echo "$version" | cut -d. -f2)
  if (( major < REQUIRED_MAJOR )) || { (( major == REQUIRED_MAJOR )) && (( minor < REQUIRED_MINOR )); }; then
    echo "❌ Ollama $version 는 Gemma 4를 지원하지 않습니다. (필요: >= ${REQUIRED_MAJOR}.${REQUIRED_MINOR})"
    echo "   Ollama.app을 최신으로 업그레이드한 뒤 다시 실행하세요: https://ollama.com/download"
    exit 1
  fi
  echo "✓ Ollama $version 확인"
fi

echo "▶ gemma4:e4b 다운로드 (≈9.6GB)"
ollama pull gemma4:e4b

echo "▶ gemma4:26b 다운로드 (≈18GB)"
ollama pull gemma4:26b

echo ""
echo "=== 설치된 Gemma 모델 ==="
ollama list | grep -E 'NAME|gemma4' || true

echo ""
echo "✅ 완료. 간단한 기동 테스트:"
echo "   ollama run gemma4:e4b \"안녕\""
