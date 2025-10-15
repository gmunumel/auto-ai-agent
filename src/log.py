"""Logging configuration for the AI agent application."""

import logging

from src.config import settings


def get_logger(name: str = __name__) -> logging.Logger:
    """Set up and return a logger instance."""
    my_logger = logging.getLogger(name)
    my_logger.setLevel(logging.DEBUG if settings.DEBUG else logging.INFO)
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    handler.setFormatter(formatter)
    my_logger.addHandler(handler)
    return my_logger


logger = get_logger(__name__)
