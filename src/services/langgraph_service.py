"""LangGraph service to manage state and stream responses in OpenAI format."""

import json
import threading
import time

import tiktoken
from langchain_core.messages import get_buffer_string
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode

from src.config import settings
from src.models.openai_stream_response import Choice, Delta, OpenAIStreamResponse
from src.models.state import State
from src.services.agent_service import agent
from src.tools import search_recall_memories, tools

tokenizer = tiktoken.encoding_for_model("gpt-4o")


async def openai_stream(input_data, event_type="on_chat_model_stream"):
    """Stream tokens in OpenAI format while persisting state in LangGraph."""
    config = RunnableConfig(
        configurable={
            "user_id": input_data["metadata"].user_id,
            "chat_id": input_data["metadata"].chat_id,
            "thread_id": threading.get_native_id(),
        }
    )
    async for event in graph.astream_events(input_data, config, version="v1"):
        if event["event"] == event_type:
            chunk = event["data"].get("chunk")
            if chunk and chunk.content:
                content = chunk.content
                if isinstance(content, dict) and content.get("type") == "screenshot":
                    content_str = f"Screenshot available at {content['url']}"
                else:
                    content_str = str(content)

                with open("output.txt", "a", encoding="utf-8") as f:
                    f.write(content_str)

                time_now = int(time.time())
                response = OpenAIStreamResponse(
                    id=f"chatcmpl-{time_now}",
                    object="chat.completion.chunk",
                    created=time_now,
                    model=settings.BACKEND_MODEL_NAME,
                    choices=[
                        Choice(
                            delta=Delta(content=content_str),
                            index=0,
                            finish_reason=None,
                        )
                    ],
                )
                yield f"data: {json.dumps(response.model_dump())}\n\n"
    with open("output.txt", "a", encoding="utf-8") as f:
        f.write("\n\n=============================\n\n")
    yield "data: [DONE]\n\n"


async def load_memories(state: State, config: RunnableConfig) -> State:
    """Load memories for the current conversation.

    Args:
        state (schemas.State): The current state of the conversation.
        config (RunnableConfig): The runtime configuration for the agent.

    Returns:
        State: The updated state with loaded memories.
    """
    convo_str = get_buffer_string(state["messages"])
    convo_str = tokenizer.decode(tokenizer.encode(convo_str)[:2048])
    recall_memories = await search_recall_memories.ainvoke(convo_str, config)
    return {
        "recall_memories": recall_memories,
        "messages": state["messages"],
        "metadata": state["metadata"],
    }


def route_tools(state: State):
    """Determine whether to use tools or end the conversation based on the last message.

    Args:
        state (schemas.State): The current state of the conversation.

    Returns:
        Literal["tools", "__end__"]: The next step in the graph.
    """
    msg = state["messages"][-1]
    if msg.tool_calls:
        return "tools"

    return END


# Create the graph and add nodes
builder = StateGraph(State)
builder.add_node(load_memories)
builder.add_node(agent)
builder.add_node("tools", ToolNode(tools))

# Add edges to the graph
builder.add_edge(START, "load_memories")
builder.add_edge("load_memories", "agent")
builder.add_conditional_edges("agent", route_tools, ["tools", END])
builder.add_edge("tools", "agent")

# Compile the graph
memory = MemorySaver()
graph = builder.compile(checkpointer=memory)
