"""미니 RAG 예제 — 같은 디렉토리의 sample.txt를 컨텍스트로 주입."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rich.console import Console

from client import OllamaClient

HERE = Path(__file__).resolve().parent
SAMPLE_PATH = HERE / "sample.txt"

QUESTION = "이 문서의 핵심 내용을 3줄로 요약해줘."


def main() -> None:
    console = Console()
    if not SAMPLE_PATH.exists():
        console.print(f"[red]sample.txt 없음:[/] {SAMPLE_PATH}")
        sys.exit(1)

    context = SAMPLE_PATH.read_text(encoding="utf-8")
    system = (
        "너는 사용자가 제공한 문서만 근거로 답하는 한국어 어시스턴트다. "
        "문서에 없는 내용은 '문서에 없음'이라고 답한다."
    )
    prompt = f"""다음 문서를 참고해 질문에 답하라.

--- 문서 시작 ---
{context}
--- 문서 끝 ---

질문: {QUESTION}
"""

    client = OllamaClient()
    console.print(f"[bold cyan]Model:[/] {client.model}\n")
    console.print(f"[bold green]Q:[/] {QUESTION}\n[bold magenta]A:[/] ", end="")
    for piece in client.stream_chat(prompt, system=system):
        console.print(piece, end="")
    console.print()


if __name__ == "__main__":
    main()
