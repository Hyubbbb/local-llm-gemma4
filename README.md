# local-llm-gemma4

Gemma 4 로컬 LLM 파일럿 — Ollama 기반. F&F 내부 데이터/워크플로우에 오프라인 LLM을 적용 가능한지 직접 써보며 정성 판단하는 것이 목표.

## 구성

| 항목 | 값 |
|------|-----|
| 모델 | `gemma4:e4b` (9.6GB), `gemma4:26b` (18GB) |
| 런타임 | Ollama ≥ 0.21 (현재 0.5.7은 미지원) |
| 진입점 | CLI (`ollama run`), Python (`src/examples/`), Web UI (Open WebUI via Docker) |
| 환경 | macOS Apple Silicon, Python 3.12+ (uv), Docker |

## 선행 작업 (1회)

1. **Ollama 업그레이드**: Gemma 4는 Ollama 0.21 이상 필요. `https://ollama.com/download`에서 최신 Ollama.app 받아 덮어쓰기.
   ```bash
   ollama --version   # 0.21 이상이어야 함
   ```
2. **Docker Desktop 실행** (Web UI 사용 시만).
3. **의존성 설치**:
   ```bash
   uv sync
   ```

## 사용법

### 1) 모델 다운로드
```bash
./scripts/install_models.sh
```
- 버전 게이트가 먼저 동작 (0.21 미만이면 중단)
- `gemma4:e4b` + `gemma4:26b` 둘 다 `ollama pull` (합계 ≈28GB)

### 2) CLI 대화
```bash
ollama run gemma4:e4b "안녕, 자기소개 한 줄로."
ollama run gemma4:26b "안녕, 자기소개 한 줄로."
```

### 3) Python
```bash
# 기본 채팅 (스트리밍)
uv run python src/examples/chat.py

# 비전 (이미지 설명)
uv run python src/examples/vision.py path/to/image.png

# 미니 RAG (src/examples/sample.txt를 컨텍스트로)
uv run python src/examples/rag_mini.py

# 모델 스위칭
DEFAULT_MODEL=gemma4:26b uv run python src/examples/chat.py
```

### 4) Web UI (Open WebUI)
```bash
./scripts/start_webui.sh
# → http://localhost:3000 (초기 계정 생성)
# 모델 드롭다운에서 gemma4:e4b / gemma4:26b 선택
```
종료:
```bash
docker compose -f docker/open-webui.compose.yaml down
```

## 디렉토리 구조

```
local_llm/
├── CLAUDE.md, README.md
├── specs/                 # Markdown spec (SSOT)
├── scripts/               # install_models.sh, start_webui.sh
├── src/
│   ├── client.py          # OllamaClient 래퍼
│   └── examples/          # chat, vision, rag_mini
├── docker/                # open-webui.compose.yaml
├── pyproject.toml
└── .env.example
```

## Spec (SSOT)

- [`specs/local-llm-setup.md`](specs/local-llm-setup.md) — Ollama + 모델 설치
- [`specs/python-client.md`](specs/python-client.md) — Python 클라이언트 및 예제
- [`specs/web-ui.md`](specs/web-ui.md) — Open WebUI 연동

구현 변경 시 spec의 TODO / Acceptance Criteria 체크박스를 함께 갱신한다.

## 설계 원칙

- **정성 판단**: 모델 사이즈 선택은 실제 사용 경험으로 결정. 자동 벤치마크 스크립트는 만들지 않는다.
- **한 번에 한 모델**: `OLLAMA_MAX_LOADED_MODELS=1` 기본값 유지 (메모리 보호).
- **권장 샘플링**: `temperature=1.0, top_p=0.95, top_k=64` (Ollama 공식 가이드).

## 현재 상태 (2026-04-22)

- ✅ 저장소 구조 / SDD 인프라 / spec 3종
- ✅ Ollama 0.21.0 + `gemma4:e4b` (9.6GB) + `gemma4:26b` (17GB) 설치 및 CLI 응답 확인
- ✅ Python 클라이언트: `chat` / `vision` / `rag_mini` 세 예제 모두 e4b·26b에서 응답 확인
- ✅ Open WebUI 컨테이너 실행 중 (`http://localhost:3000`, v0.9.1)
- ⏳ **사용자 작업**: `localhost:3000`에서 Open WebUI 온보딩 → 실제 사용하며 e4b vs 26b 정성 판단 → 준비되면 `git push -u origin main`
