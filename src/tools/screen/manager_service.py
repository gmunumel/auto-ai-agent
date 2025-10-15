"""Screen management service using xdotool for GUI automation."""

import subprocess
import time

from langchain_core.tools import tool

from src.log import logger


@tool
def click_location(coords: str) -> str:
    """Click at the given (x,y) coordinates using xdotool."""
    try:
        x, y = map(int, coords.split(","))
        subprocess.run(["xdotool", "mousemove", str(x), str(y)], check=True)
        subprocess.run(["xdotool", "click", "1"], check=True)  # left click
        logger.debug("Clicked at (%d,%d)", x, y)
        return f"Clicked at ({x},{y})"
    except ValueError as e:
        logger.error("Invalid coordinates: %s", e)
        return f"Invalid coordinates: {e}"
    except subprocess.CalledProcessError as e:
        logger.error("Error executing xdotool: %s", e)
        return f"Error executing xdotool: {e}"


@tool
def right_click_location(coords: str) -> str:
    """Right-click at the given (x,y) coordinates using xdotool."""
    try:
        x, y = map(int, coords.split(","))
        subprocess.run(["xdotool", "mousemove", str(x), str(y)], check=True)
        subprocess.run(["xdotool", "click", "3"], check=True)  # right click
        logger.debug("Right-clicked at (%d,%d)", x, y)
        return f"Right-clicked at ({x},{y})"
    except ValueError as e:
        logger.error("Invalid coordinates: %s", e)
        return f"Invalid coordinates: {e}"
    except subprocess.CalledProcessError as e:
        logger.error("Error executing xdotool: %s", e)
        return f"Error executing xdotool: {e}"


@tool
def delay(seconds: float) -> str:
    """Delay execution for a given number of seconds."""
    try:
        time.sleep(seconds)
        logger.debug("Delayed for %f seconds", seconds)
        return f"Delayed for {seconds} seconds"
    except (ValueError, TypeError) as e:
        logger.error("Error during delay: %s", e)
        return f"Error during delay: {e}"


@tool
def press_key(key: str) -> str:
    """Press a key using xdotool."""
    try:
        subprocess.run(["xdotool", "key", key], check=True)
        logger.debug("Pressed %s key", key)
        return f"Pressed {key} key"
    except subprocess.CalledProcessError as e:
        logger.error("Error pressing %s key: %s", key, e)
        return f"Error pressing {key} key: {e}"


@tool
def type_text(text: str) -> str:
    """Type the given text using xdotool."""
    try:
        subprocess.run(["xdotool", "type", text], check=True)
        logger.debug("Typed text: %s", text)
        return f"Typed: {text}"
    except subprocess.CalledProcessError as e:
        logger.error("Error typing: %s", e)
        return f"Error typing: {e}"
