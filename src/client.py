"""Gemma 4 로컬 LLM용 Ollama 클라이언트 래퍼."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Iterator

from dotenv import load_dotenv
from ollama import Client

load_dotenv()

DEFAULT_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gemma4:e4b")

SAMPLING = {
    "temperature": 1.0,
    "top_p": 0.95,
    "top_k": 64,
}


class OllamaClient:
    def __init__(self, host: str | None = None, model: str | None = None) -> None:
        self.host = host or DEFAULT_HOST
        self.model = model or DEFAULT_MODEL
        self._client = Client(host=self.host)

    def chat(self, prompt: str, system: str | None = None) -> str:
        messages = self._build_messages(prompt, system)
        response = self._client.chat(
            model=self.model, messages=messages, options=SAMPLING
        )
        return response.message.content or ""

    def stream_chat(
        self, prompt: str, system: str | None = None
    ) -> Iterator[str]:
        messages = self._build_messages(prompt, system)
        for chunk in self._client.chat(
            model=self.model, messages=messages, options=SAMPLING, stream=True
        ):
            piece = chunk.message.content
            if piece:
                yield piece

    def vision(self, prompt: str, image_path: str | Path) -> str:
        image_path = Path(image_path)
        if not image_path.exists():
            raise FileNotFoundError(f"이미지 없음: {image_path}")
        messages = [
            {
                "role": "user",
                "content": prompt,
                "images": [str(image_path)],
            }
        ]
        response = self._client.chat(
            model=self.model, messages=messages, options=SAMPLING
        )
        return response.message.content or ""

    @staticmethod
    def _build_messages(prompt: str, system: str | None) -> list[dict]:
        messages: list[dict] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        return messages
