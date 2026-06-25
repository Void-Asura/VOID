from typing import Any

from pydantic import BaseModel


class LLMRequest(BaseModel):
    prompt: str
    system_prompt: str
    history: list[str]
    model_name: str
    metadata: dict[str, Any] = {}


class LLMResponse(BaseModel):
    content: str
    model_name: str