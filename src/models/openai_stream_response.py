"""Models for OpenAI streaming responses."""

from typing import List, Optional

from pydantic import BaseModel


class Delta(BaseModel):
    """Represents a change in the content."""

    content: Optional[str]


class Choice(BaseModel):
    """Represents a choice in the response."""

    delta: Delta
    index: int
    finish_reason: Optional[str]


class OpenAIStreamResponse(BaseModel):
    """Represents a streaming response from the OpenAI API."""

    id: str
    object: str
    created: int
    model: str
    choices: List[Choice]
