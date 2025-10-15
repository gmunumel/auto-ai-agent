"""Helper functions for image processing."""

import base64

from src.log import logger


def load_png_as_base64(file_path: str) -> str | None:
    """Load a PNG image from the specified file path and return it as a base64-encoded string."""
    try:
        with open(file_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read())
            return encoded_string.decode("utf-8")
    except FileNotFoundError as e:
        logger.error("File not found: %s", e)
        return None
