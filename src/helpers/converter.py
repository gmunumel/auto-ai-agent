"""Helper functions for converting messages to LangChain format."""

from typing import List, Union

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage


def convert_request_to_langchain_messages(messages: list):
    """Convert chat completion request messages to LangChain message format."""
    lc_messages: List[Union[HumanMessage, AIMessage, SystemMessage]] = []
    for m in messages:
        if m.role == "user":
            lc_messages.append(HumanMessage(content=m.content))
        elif m.role == "assistant":
            lc_messages.append(AIMessage(content=m.content))
        elif m.role == "system":
            lc_messages.append(SystemMessage(content=m.content))
        else:
            raise ValueError(f"Unsupported role: {m.role}")
    return lc_messages
