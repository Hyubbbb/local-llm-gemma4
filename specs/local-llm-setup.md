---
module: local-llm-setup
status: in_progress
kind: infra
owner: hyub
tags: [ollama, gemma4, setup]
---

# local-llm-setup

## Purpose

Ollama 런타임을 Gemma 4 지원 버전으로 맞추고, `gemma4:e4b`와 `gemma4:26b` 두 모델을 설치한다. 설치 후 CLI에서 간단한 프롬프트로 기동을 확인한다.

## TODO

- [x] Ollama 버전 확인 (≥ 0.21 필요). 현재 0.5.7 → 사용자 업그레이드 필요 확인
- [x] `scripts/install_models.sh` 작성 (버전 게이트 + `ollama pull` 2종)
- [ ] `gemma4:e4b` 다운로드 (≈9.6GB) — Ollama 업그레이드 후 실행
- [ ] `gemma4:26b` 다운로드 (≈18GB) — Ollama 업그레이드 후 실행
- [ ] `ollama list` 확인 → 두 모델 존재
- [ ] 각 모델에 대해 `ollama run <tag> "안녕"` 응답 확인

## Inputs / Outputs

- **Input**: 인터넷 연결, 디스크 ≥ 30GB 여유, Ollama ≥ 0.21
- **Output**: 로컬에 두 모델 설치됨. CLI 대화 가능

## Rules

- **한 번에 한 모델만 로드**: `OLLAMA_MAX_LOADED_MODELS=1` 기본값 유지 (48GB RAM 보호)
- **권장 샘플링**: `temperature=1.0, top_p=0.95, top_k=64` (Ollama 공식 가이드)
- **모델 정리**: 필요 시 `ollama rm <tag>`로 삭제

## Implementation

`scripts/install_models.sh`:
1. `ollama --version`이 0.21 미만이면 안내 메시지 출력 후 종료
2. `ollama pull gemma4:e4b` — 실패 시 즉시 종료
3. `ollama pull gemma4:26b` — 실패 시 즉시 종료
4. `ollama list | grep gemma4` 출력하여 최종 확인

## Acceptance Criteria

- [x] `scripts/install_models.sh`가 존재하고 실행 권한 보유 (`chmod +x`)
- [ ] `ollama list`에 `gemma4:e4b`와 `gemma4:26b` 두 엔트리 존재
- [ ] `ollama run gemma4:e4b "한 문장으로 자기소개"` 응답 생성
- [ ] `ollama run gemma4:26b "한 문장으로 자기소개"` 응답 생성

## References

- Ollama Gemma 4 library: https://ollama.com/library/gemma4
- Ollama Python: https://github.com/ollama/ollama-python

## Changelog

- 2026-04-22: 초안 작성
