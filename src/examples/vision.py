"""비전 예제 — 이미지 캡션/설명 생성."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rich.console import Console

from client import OllamaClient


def main() -> None:
    console = Console()
    if len(sys.argv) < 2:
        console.print("[red]사용법:[/] uv run python src/examples/vision.py <이미지경로> [질문]")
        sys.exit(1)

    image_path = sys.argv[1]
    prompt = sys.argv[2] if len(sys.argv) > 2 else "이 이미지를 한국어로 자세히 설명해줘."

    client = OllamaClient()
    console.print(f"[bold cyan]Model:[/] {client.model}  [dim]image={image_path}[/]\n")

    answer = client.vision(prompt, image_path)
    console.print(f"[bold magenta]Gemma[/]\n{answer}")


if __name__ == "__main__":
    main()
