---
module: web-ui
status: in_progress
kind: feature
owner: hyub
tags: [docker, openwebui, chat]
---

# web-ui

## Purpose

브라우저에서 Gemma 4 모델과 대화할 수 있는 Open WebUI를 Docker Compose로 기동한다. 로컬 Ollama 데몬에 연결하여 `gemma4:e4b`, `gemma4:26b`를 선택 가능하게 한다.

## TODO

- [x] `docker/open-webui.compose.yaml` 작성 (docker compose config 검증 통과)
- [x] `scripts/start_webui.sh` 작성 (compose up -d + 포트 안내)
- [x] Docker Desktop 실행 확인
- [x] `docker compose up` 성공 (컨테이너 Up, 포트 3000 노출)
- [x] 브라우저에서 `http://localhost:3000` 접속 → 초기 계정 생성 (사용자 직접)
- [x] 모델 드롭다운에서 `gemma4:e4b`, `gemma4:26b` 선택 → 대화 확인 (사용자 직접)

## Inputs / Outputs

- **Input**: Docker 데몬 실행 중, Ollama가 `localhost:11434`에서 대기 중
- **Output**: `http://localhost:3000`에서 웹 채팅 UI 사용 가능

## Rules

- **Ollama 연결**: 컨테이너에서 호스트 Ollama로 `http://host.docker.internal:11434`로 접근
- **데이터 볼륨**: `open-webui` 볼륨으로 대화 이력 영속화
- **재시작 정책**: `unless-stopped`

## Implementation

### `docker/open-webui.compose.yaml`
```yaml
services:
  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    container_name: open-webui
    ports:
      - "3000:8080"
    environment:
      - OLLAMA_BASE_URL=http://host.docker.internal:11434
      - WEBUI_AUTH=false  # 로컬 파일럿, 인증 생략
    volumes:
      - open-webui:/app/backend/data
    extra_hosts:
      - "host.docker.internal:host-gateway"
    restart: unless-stopped

volumes:
  open-webui:
```

### `scripts/start_webui.sh`
- Docker 데몬 확인 (`docker info`)
- `docker compose -f docker/open-webui.compose.yaml up -d`
- `http://localhost:3000` 안내 출력

## Acceptance Criteria

- [x] `./scripts/start_webui.sh` 실행 성공
- [x] `docker ps`에 `open-webui` 컨테이너 `Up` 상태
- [x] `curl http://localhost:3000/api/config` 200 응답
- [x] 모델 목록에 `gemma4:e4b`, `gemma4:26b` 등장 (사용자 직접 확인)
- [x] 두 모델 각각 한 번씩 대화 응답 확인 (사용자 정성 판단)

## References

- Open WebUI: https://github.com/open-webui/open-webui
- Docker Compose host.docker.internal: https://docs.docker.com/desktop/networking/

## Changelog

- 2026-04-22: 초안 작성
