"""Models for chat completion requests."""

from pydantic import BaseModel, model_validator

from src.models.metadata import Metadata


class Message(BaseModel):
    """Model for a chat message."""

    role: str
    content: str

    @model_validator(mode="after")
    def check_at_least_one(self):
        """Ensure that a message is provided."""
        if not (self.content and self.content.strip()):
            raise ValueError("A content message must be provided.")
        return self


class ChatCompletionRequest(BaseModel):
    """Request model for chat completions."""

    messages: list[Message]
    model: str
    metadata: Metadata

    @model_validator(mode="after")
    def check_at_least_one(self):
        """Ensure that at least one message is provided."""
        if not self.messages:
            raise ValueError("At least one message must be provided.")
        return self

    def get_question(self) -> str:
        """Get the user's question from the request."""
        return self.messages[-1].content
