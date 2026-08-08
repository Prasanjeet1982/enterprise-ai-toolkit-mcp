"""
LLM Provider Factory.
"""

import os
from .base import LLMProvider, LLMResponse, Message
from .gemini import GeminiProvider
from .openai import OpenAIProvider
from .mock import MockLLMProvider
from ..config import settings


def get_llm_provider(provider_type: str = None) -> LLMProvider:
    provider_name = (provider_type or settings.llm_provider or "mock").lower()

    if provider_name == "gemini" and settings.gemini_api_key:
        return GeminiProvider(api_key=settings.gemini_api_key)
    elif provider_name == "openai" and settings.openai_api_key:
        return OpenAIProvider(api_key=settings.openai_api_key)

    # Fallback / Default
    if settings.gemini_api_key:
        return GeminiProvider(api_key=settings.gemini_api_key)

    return MockLLMProvider()


__all__ = [
    "LLMProvider",
    "LLMResponse",
    "Message",
    "GeminiProvider",
    "OpenAIProvider",
    "MockLLMProvider",
    "get_llm_provider",
]
