"""Models for metadata used in the LangGraph state."""

from pydantic import BaseModel


class Metadata(BaseModel):
    """Metadata for the LangGraph state."""

    user_id: str
    session_id: str
    chat_id: str
    message_id: str
