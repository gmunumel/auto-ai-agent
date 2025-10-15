"""State model definition for LangGraph."""

from typing import Annotated, TypedDict

from langgraph.graph import add_messages

from src.models.metadata import Metadata


class State(TypedDict):
    """State model for LangGraph."""

    messages: Annotated[list, add_messages]
    metadata: Metadata
    recall_memories: list[str]
