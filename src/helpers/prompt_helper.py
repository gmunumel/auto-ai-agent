"""Helper functions for generating prompts."""

from typing import Any


def get_prompt_for_image(question: str, image_base64: str) -> list[dict[str, Any]]:
    """Generate a prompt for the AI agent that includes an image."""
    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": question},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{image_base64}"},
                },
            ],
        }
    ]
    return messages
