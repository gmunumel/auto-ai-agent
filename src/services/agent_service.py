"""Service to run the AI agent with image analysis capabilities."""

from src.helpers.image_helper import load_png_as_base64
from src.helpers.prompt_helper import get_prompt_for_image
from src.integrations.azure_openai_client import llm
from src.log import logger
from src.models.state import State
from src.prompt import prompt
from src.tools import tools

model_with_tools = llm.bind_tools(tools)


def analyze_image(prompt: str, image_path: str) -> list[dict]:
    """Analyze an image and return messages for the AI agent."""
    image_base64 = load_png_as_base64(image_path)
    if image_base64 is None:
        logger.error("Could not load image from path: %s", image_path)
        raise FileNotFoundError(f"Could not load image from path: {image_path}")
    messages = get_prompt_for_image(prompt, image_base64)
    return messages


async def agent(state: State) -> State:
    """Process the current state and generate a response using the LLM.

    Args:
        state (schemas.State): The current state of the conversation.

    Returns:
        schemas.State: The updated state with the agent's response.
    """
    bound = prompt | model_with_tools
    recall_str = (
        "<recall_memory>\n" + "\n".join(state["recall_memories"]) + "\n</recall_memory>"
    )
    prediction = await bound.ainvoke(
        {
            "messages": state["messages"],
            "recall_memories": recall_str,
        }
    )
    return {
        "messages": [prediction],
        "metadata": state["metadata"],
        "recall_memories": state["recall_memories"],
    }
