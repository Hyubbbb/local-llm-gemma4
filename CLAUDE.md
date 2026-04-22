# local-llm-gemma4

Gemma 4 로컬 LLM 파일럿. Ollama 기반으로 CLI · Python · Web UI 세 경로를 지원.

## Spec-Driven Development

이 프로젝트는 FnF 루트 규약(`../../CLAUDE.md`)을 따른다. 모든 의미 있는 작업은 `specs/` 아래 Markdown spec으로 관리한다.

- **SSOT**: spec이 구현의 진실. 구현은 spec을 먼저 읽고 따른다.
- **TODO/AC 체크**: 구현 후 각 체크박스를 검증 후 `- [x]`로 마킹.
- **Index 유지**: `specs/_index.yaml` 최신 상태 유지.

활성 spec:
- `specs/local-llm-setup.md` — Ollama 및 Gemma 4 모델 설치
- `specs/python-client.md` — Python 클라이언트 및 예제
- `specs/web-ui.md` — Open WebUI (Docker) 연동

## 작업 원칙

1. **정성적 판단**: 모델 사이즈 선택은 사용자가 직접 써보며 결정. 정량 벤치마크 스크립트 자동 생성 금지.
2. **로컬 커밋 우선**: 각 단계는 Conventional Commits로 로컬 커밋. 푸시는 사용자가 직접.
3. **모델은 커밋 대상 아님**: Ollama가 관리. `.gitignore`에 `data/`, `models/` 배제.
4. **민감 설정은 `.env`**: `.env.example`만 커밋, `.env`는 제외.

## 실행 환경
- macOS (Apple Silicon, M4 Pro 48GB 기준)
- Ollama ≥ 0.21 (Gemma 4 지원)
- Python 3 (`uv` 관리)
- Docker (Open WebUI용)
