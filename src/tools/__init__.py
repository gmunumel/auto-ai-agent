"""Initialize tools for the Auto AI Agent."""

from src.tools.db.store import save_recall_memory, search_recall_memories
from src.tools.screen.capture_service import capture_screen
from src.tools.screen.manager_service import (
    click_location,
    delay,
    press_key,
    right_click_location,
    type_text,
)
from src.tools.screen.text_locator_service import find_text_coordinates

tools = [
    capture_screen,
    click_location,
    right_click_location,
    type_text,
    press_key,
    delay,
    find_text_coordinates,
    save_recall_memory,
    search_recall_memories,
]
