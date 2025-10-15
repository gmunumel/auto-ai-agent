"""Database storage tools using LangChain."""

import uuid

from langchain_core.documents import Document
from langchain_core.runnables import RunnableConfig
from langchain_core.tools import tool

from src.integrations.vector_store import recall_vector_store


def get_chat_id(config: RunnableConfig) -> str:
    """Extract chat ID from the config."""
    chat_id = config["configurable"].get("chat_id")  # type: ignore
    if chat_id is None:
        raise ValueError("Chat ID needs to be provided to save a memory.")

    return chat_id


@tool
def save_recall_memory(memory: str, config: RunnableConfig) -> str:
    """Save memory to vector store for later semantic retrieval."""
    chat_id = get_chat_id(config)
    document = Document(
        page_content=memory, id=str(uuid.uuid4()), metadata={"chat_id": chat_id}
    )
    recall_vector_store.add_documents([document])
    return memory


@tool
def search_recall_memories(query: str, config: RunnableConfig) -> list[str]:
    """Search for relevant memories."""
    chat_id = get_chat_id(config)

    # Use a filter dictionary as expected by the vector store
    filter_dict = {"chat_id": chat_id}

    documents = recall_vector_store.similarity_search(
        query, k=3, filter=filter_dict
    )
    return [document.page_content for document in documents]
