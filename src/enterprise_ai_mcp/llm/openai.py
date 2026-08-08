"""
OpenAI LLM Provider adapter.
"""

import json
import os
from typing import Dict, Any, Optional
from .base import LLMProvider, LLMResponse
from ..observability import logger


class OpenAIProvider(LLMProvider):
    def __init__(self, api_key: Optional[str] = None, model_name: str = "gpt-4o-mini"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model_name = model_name

    def generate_text(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
    ) -> LLMResponse:
        if not self.api_key:
            from .mock import MockLLMProvider
            return MockLLMProvider(self.model_name).generate_text(
                prompt, system_instruction, temperature, max_tokens
            )

        try:
            import httpx
            messages = []
            if system_instruction:
                messages.append({"role": "system", "content": system_instruction})
            messages.append({"role": "user", "content": prompt})

            response = httpx.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": self.model_name,
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
                timeout=30.0,
            )
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            usage = data.get("usage", {})
            p_tokens = usage.get("prompt_tokens", len(prompt.split()))
            c_tokens = usage.get("completion_tokens", len(content.split()))

            return LLMResponse(
                content=content,
                model=self.model_name,
                prompt_tokens=p_tokens,
                completion_tokens=c_tokens,
                total_tokens=p_tokens + c_tokens,
                estimated_cost_usd=round((p_tokens * 0.00000015) + (c_tokens * 0.0000006), 6),
            )
        except Exception as e:
            logger.error(f"OpenAI API error: {e}. Falling back to mock provider.")
            from .mock import MockLLMProvider
            return MockLLMProvider(self.model_name).generate_text(
                prompt, system_instruction, temperature, max_tokens
            )

    def generate_json(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.2,
    ) -> Dict[str, Any]:
        resp = self.generate_text(
            f"{prompt}\nReturn ONLY valid JSON.",
            system_instruction=system_instruction,
            temperature=temperature,
        )
        cleaned = resp.content.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        try:
            return json.loads(cleaned.strip())
        except Exception:
            from .mock import MockLLMProvider
            return MockLLMProvider(self.model_name).generate_json(prompt, system_instruction, temperature)
