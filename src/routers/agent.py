"""Router for AI agent endpoints."""

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from src.helpers.converter import convert_request_to_langchain_messages
from src.log import logger
from src.models.chat_completion_request import ChatCompletionRequest
from src.models.state import State
from src.services.langgraph_service import openai_stream

router = APIRouter()


@router.post("/run")
async def run_agent_route(request: ChatCompletionRequest):
    """Run the AI agent with the provided chat completion request."""
    question = request.get_question()
    logger.debug("Received agent request with prompt: %s", question)
    lc_messages = convert_request_to_langchain_messages(request.messages)
    state = State(messages=lc_messages, metadata=request.metadata, recall_memories=[])
    try:
        return StreamingResponse(
            openai_stream(state),
            media_type="text/event-stream",
        )
    except Exception as e:
        logger.error("Error occurred while running agent: %s", e)
        raise HTTPException(status_code=500, detail=str(e)) from e
