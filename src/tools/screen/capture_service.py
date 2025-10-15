"""Service to capture the screen and perform OCR using gnome-screenshot and pytesseract."""

import os
import subprocess
import time

from langchain_core.tools import tool

from src.config import settings
from src.log import logger


@tool
def capture_screen() -> str:
    """Take a screenshot of the desktop and return a URL to the file."""
    try:
        timestamp = int(time.time())
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(settings.SCREENSHOT_DIRECTORY, filename)
        # pyautogui.screenshot(filepath)
        # subprocess.run(["gnome-screenshot", "-w", "-f", filepath], check=True)
        subprocess.run(["scrot", filepath], check=True)
        logger.debug("Screenshot saved to %s", filepath)
        return filepath
    except (OSError, subprocess.CalledProcessError) as e:
        logger.error("Error capturing screenshot: %s", e)
        return f"Error capturing screenshot: {e}"
