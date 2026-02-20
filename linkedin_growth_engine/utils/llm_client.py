"""LLM client abstraction for LinkedIn Growth Engine.

Uses the OpenAI-compatible chat completions API so users can plug in
OpenAI, Azure OpenAI, local models via LM Studio/Ollama, or any other
provider that exposes the same endpoint shape.
"""

from __future__ import annotations

import json
import logging
from typing import Any

import httpx

from linkedin_growth_engine.config import LinkedInConfig

logger = logging.getLogger(__name__)


class LLMClient:
    """Thin wrapper around an OpenAI-compatible chat completions endpoint."""

    def __init__(self, config: LinkedInConfig) -> None:
        self.config = config
        self._http = httpx.Client(timeout=120.0)

    # --------------------------------------------------------------------- #
    # Public helpers
    # --------------------------------------------------------------------- #

    def chat(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        """Send a chat completion request and return the assistant text."""

        payload: dict[str, Any] = {
            "model": self.config.llm_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": temperature or self.config.llm_temperature,
            "max_tokens": max_tokens or self.config.llm_max_tokens,
        }

        headers = {
            "Content-Type": "application/json",
        }
        if self.config.llm_api_key:
            headers["Authorization"] = f"Bearer {self.config.llm_api_key}"

        url = f"{self.config.llm_base_url.rstrip('/')}/chat/completions"

        resp = self._http.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]

    def chat_json(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> dict | list:
        """Chat and parse the response as JSON.

        The system prompt should instruct the model to respond with valid JSON.
        """
        raw = self.chat(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        # Strip markdown fences that models sometimes add
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            first_newline = cleaned.index("\n")
            last_fence = cleaned.rfind("```")
            cleaned = cleaned[first_newline + 1 : last_fence].strip()
        return json.loads(cleaned)

    def close(self) -> None:
        self._http.close()
