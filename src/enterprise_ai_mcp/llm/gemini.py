"""
Gemini LLM Provider using Google GenAI SDK or REST API.
"""

import json
import os
from typing import Dict, Any, Optional
from .base import LLMProvider, LLMResponse
from ..observability import logger


class GeminiProvider(LLMProvider):
    def __init__(self, api_key: Optional[str] = None, model_name: str = "gemini-2.5-flash"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.model_name = model_name
        self._client = None
        if self.api_key:
            try:
                from google import genai
                self._client = genai.Client(api_key=self.api_key)
            except Exception as e:
                logger.warning(f"Could not initialize Google GenAI SDK: {e}")

    def generate_text(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
    ) -> LLMResponse:
        if not self._client:
            from .mock import MockLLMProvider
            return MockLLMProvider(self.model_name).generate_text(
                prompt, system_instruction, temperature, max_tokens
            )

        try:
            config = {}
            if system_instruction:
                config["system_instruction"] = system_instruction
            if temperature is not None:
                config["temperature"] = temperature

            response = self._client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config if config else None,
            )

            text = response.text or ""
            p_tokens = len(prompt.split())
            c_tokens = len(text.split())
            return LLMResponse(
                content=text,
                model=self.model_name,
                prompt_tokens=p_tokens,
                completion_tokens=c_tokens,
                total_tokens=p_tokens + c_tokens,
                estimated_cost_usd=round((p_tokens * 0.000000075) + (c_tokens * 0.0000003), 6),
            )
        except Exception as e:
            logger.error(f"Gemini API error: {e}. Falling back to mock provider.")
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
            f"{prompt}\nReturn ONLY valid JSON without markdown wrapping or preamble.",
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
        except json.JSONDecodeError:
            from .mock import MockLLMProvider
            return MockLLMProvider(self.model_name).generate_json(prompt, system_instruction, temperature)
