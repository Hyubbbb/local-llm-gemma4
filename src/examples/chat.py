"""대화형 채팅 예제 — 스트리밍 출력."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rich.console import Console
from rich.prompt import Prompt

from client import OllamaClient


def main() -> None:
    console = Console()
    client = OllamaClient()
    console.print(f"[bold cyan]Model:[/] {client.model}  [dim]({client.host})[/]")
    console.print("[dim]종료: Ctrl+C 또는 빈 입력[/]\n")

    while True:
        try:
            prompt = Prompt.ask("[bold green]You[/]")
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]bye[/]")
            return
        if not prompt.strip():
            return

        console.print("[bold magenta]Gemma[/] ", end="")
        for piece in client.stream_chat(prompt):
            console.print(piece, end="")
        console.print()


if __name__ == "__main__":
    main()
