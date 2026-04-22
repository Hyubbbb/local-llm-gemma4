# local-llm-gemma4

Gemma 4 로컬 LLM 파일럿 — Ollama 기반.

## 구성
- 모델: `gemma4:e4b`(9.6GB), `gemma4:26b`(18GB)
- 경로: CLI (`ollama run`), Python (`src/`), Web UI (Open WebUI / Docker)
- 환경: macOS (Apple Silicon), Ollama ≥ 0.21, Python 3 + uv, Docker

## 빠른 시작
자세한 절차는 각 spec 참조.

```bash
# 1) 모델 설치
./scripts/install_models.sh

# 2) Python 예제
uv sync
uv run python src/examples/chat.py

# 3) Web UI
./scripts/start_webui.sh   # http://localhost:3000
```

## Spec
- `specs/local-llm-setup.md` — Ollama + 모델 설치
- `specs/python-client.md` — Python 클라이언트 및 예제
- `specs/web-ui.md` — Open WebUI 연동

## 주의
- Ollama 0.5.x에서는 Gemma 4가 동작하지 않음 → 0.21 이상으로 업그레이드 필요.
- 모델 선택은 직접 써보며 정성적으로 판단 (벤치마크 스크립트 없음).
