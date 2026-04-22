---
module: python-client
status: in_progress
kind: feature
owner: hyub
tags: [python, api, rag]
---

# python-client

## Purpose

Python에서 Gemma 4를 일관된 인터페이스로 호출할 수 있는 얇은 래퍼와 실사용 예제(채팅/비전/미니-RAG) 세 가지를 제공한다.

## TODO

- [x] `uv init`로 프로젝트 초기화, `pyproject.toml` 구성
- [x] 의존성 추가: `ollama`, `python-dotenv`, `rich`
- [x] `.env.example` 작성 (`OLLAMA_HOST`, `DEFAULT_MODEL`)
- [x] `src/client.py` 구현: `OllamaClient` 클래스 (`chat`, `stream_chat`, `vision`)
- [x] `src/examples/chat.py` — 기본 대화 예제
- [x] `src/examples/vision.py` — 이미지 입력 예제
- [x] `src/examples/rag_mini.py` — 파일 기반 미니 RAG 예제
- [x] `llama3.2:3b`로 스모크 테스트 (클라이언트 라이브 응답 확인)

## Inputs / Outputs

- **Input**: 환경 변수 `OLLAMA_HOST`(기본 `http://localhost:11434`), `DEFAULT_MODEL`(`gemma4:e4b` 또는 `gemma4:26b`)
- **Output**: 표준 출력으로 응답 스트리밍 / 텍스트 반환

## Rules

- **에러 처리 최소화**: 내부 코드 신뢰, 경계(네트워크 호출)만 에러 전파
- **스트리밍 기본**: `stream_chat`은 토큰 단위 출력 (`rich`로 시각화)
- **모델 스위치**: 예제는 `DEFAULT_MODEL` 환경변수로 전환 가능해야 함

## Implementation

### `src/client.py`
```python
class OllamaClient:
    def __init__(self, host: str | None = None, model: str | None = None)
    def chat(self, prompt: str, system: str | None = None) -> str
    def stream_chat(self, prompt: str, system: str | None = None) -> Iterator[str]
    def vision(self, prompt: str, image_path: str) -> str
```

- 공식 `ollama` 패키지 사용
- 내부적으로 `ollama.Client(host=...)` 사용

### `src/examples/chat.py`
- 사용자 입력 → `stream_chat` → `rich`로 출력

### `src/examples/vision.py`
- CLI 인자로 이미지 경로 받아 캡션 생성

### `src/examples/rag_mini.py`
- 같은 디렉토리 `sample.txt`를 컨텍스트로 주입하여 질문 답변
- 임베딩 검색 없이 전체 텍스트를 프롬프트에 넣는 최소 형태

## Acceptance Criteria

- [x] `uv sync` 성공
- [ ] `uv run python src/examples/chat.py`로 대화 가능 (Gemma 4 설치 후)
- [ ] `uv run python src/examples/vision.py <이미지경로>`로 캡션 생성
- [ ] `uv run python src/examples/rag_mini.py`로 `sample.txt` 기반 답변 생성
- [ ] `DEFAULT_MODEL=gemma4:26b uv run python src/examples/chat.py`로 모델 스위칭 확인

## References

- ollama-python: https://github.com/ollama/ollama-python
- OpenAI 호환 엔드포인트: http://localhost:11434/v1

## Changelog

- 2026-04-22: 초안 작성
