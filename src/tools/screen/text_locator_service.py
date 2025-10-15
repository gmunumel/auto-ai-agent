"""Utilities to locate text on the screen using OCR."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytesseract
from langchain_core.tools import tool
from PIL import Image
from pytesseract import Output

from src.log import logger


@dataclass
class MatchResult:
    """Represents a matched text region on screen."""

    text: str
    left: int
    top: int
    width: int
    height: int

    @property
    def center(self) -> tuple[int, int]:
        """Return the center point of the match."""
        return (self.left + self.width // 2, self.top + self.height // 2)

    def to_dict(self) -> dict[str, Any]:
        """Convert the match result into a serializable dictionary."""
        center_x, center_y = self.center
        return {
            "text": self.text,
            "bounding_box": {
                "left": self.left,
                "top": self.top,
                "width": self.width,
                "height": self.height,
            },
            "center": {"x": center_x, "y": center_y},
        }


def _load_params(params: str) -> tuple[str, Path, str]:
    """Parse JSON-formatted tool arguments."""
    try:
        payload = json.loads(params)
        text = payload["text"]
        image_path = Path(payload["image_path"])
        match_type = payload.get("match_type", "exact").lower()
        if match_type not in {"exact", "contains"}:
            raise ValueError(f"Unsupported match_type '{match_type}'")
        if not text:
            raise ValueError("The 'text' field must be a non-empty string.")
        return text, image_path, match_type
    except json.JSONDecodeError as exc:
        msg = f"Invalid JSON payload: {exc}"
        logger.error(msg)
        raise ValueError(msg) from exc
    except KeyError as exc:
        msg = f"Missing required field: {exc}"
        logger.error(msg)
        raise ValueError(msg) from exc


def _collect_matches(
    target: str, data: dict[str, list[Any]], match_type: str
) -> list[MatchResult]:
    """Search OCR output for the requested text."""
    target_tokens = target.lower().split()
    results: list[MatchResult] = []

    words = [
        {
            "text": data["text"][i].strip(),
            "left": data["left"][i],
            "top": data["top"][i],
            "width": data["width"][i],
            "height": data["height"][i],
            "line_id": (
                data["page_num"][i],
                data["block_num"][i],
                data["par_num"][i],
                data["line_num"][i],
            ),
        }
        for i in range(len(data["text"]))
        if data["text"][i].strip()
    ]

    if not words:
        return results

    # Group words by their line identifiers to support multi-token matches.
    lines: dict[tuple[int, int, int, int], list[dict[str, Any]]] = {}
    for word in words:
        lines.setdefault(word["line_id"], []).append(word)

    for line_words in lines.values():
        # Ensure words are processed left-to-right.
        line_words.sort(key=lambda item: item["left"])
        lower_words = [w["text"].lower() for w in line_words]

        if match_type == "contains":
            for word, attrs in zip(lower_words, line_words):
                if target.lower() in word:
                    results.append(
                        MatchResult(
                            text=attrs["text"],
                            left=attrs["left"],
                            top=attrs["top"],
                            width=attrs["width"],
                            height=attrs["height"],
                        )
                    )
            continue

        # Exact multi-token match.
        target_len = len(target_tokens)
        for start_idx in range(len(line_words)):
            if start_idx + target_len > len(line_words):
                break
            window = lower_words[start_idx : start_idx + target_len]
            if window == target_tokens:
                first = line_words[start_idx]
                left = first["left"]
                top = min(word["top"] for word in line_words[start_idx : start_idx + target_len])
                right = max(
                    word["left"] + word["width"]
                    for word in line_words[start_idx : start_idx + target_len]
                )
                bottom = max(
                    word["top"] + word["height"]
                    for word in line_words[start_idx : start_idx + target_len]
                )
                results.append(
                    MatchResult(
                        text=" ".join(
                            w["text"] for w in line_words[start_idx : start_idx + target_len]
                        ),
                        left=left,
                        top=top,
                        width=right - left,
                        height=bottom - top,
                    )
                )

    return results


@tool
def find_text_coordinates(params: str) -> str:
    """Find on-screen text in a screenshot using OCR and return coordinates.

    The tool expects a JSON string with the following keys:
        text (str): The text to locate. Case-insensitive.
        image_path (str): Path to the screenshot file.
        match_type (str, optional): 'exact' (default) or 'contains'.

    Returns:
        str: JSON payload describing the matched entries. Example:
            {
              "matches": [
                {
                  "text": "Applications",
                  "bounding_box": {"left": 10, "top": 20, "width": 120, "height": 24},
                  "center": {"x": 70, "y": 32}
                }
              ]
            }
    """
    try:
        text, image_path, match_type = _load_params(params)
    except ValueError as exc:
        return str(exc)

    if not image_path.exists():
        msg = f"Screenshot not found at {image_path}"
        logger.error(msg)
        return msg

    try:
        image = Image.open(image_path)
    except OSError as exc:
        msg = f"Could not open image: {exc}"
        logger.error(msg)
        return msg

    logger.debug("Running OCR on %s to locate '%s'", image_path, text)
    try:
        ocr_data = pytesseract.image_to_data(image, output_type=Output.DICT)
    except pytesseract.TesseractError as exc:
        msg = f"OCR failed: {exc}"
        logger.error(msg)
        return msg

    matches = _collect_matches(text, ocr_data, match_type)
    if not matches:
        logger.info("No matches for '%s' found in %s", text, image_path)
        return json.dumps({"matches": []})

    payload = {"matches": [match.to_dict() for match in matches]}
    first_center_x, first_center_y = matches[0].center
    logger.info(
        "Found %d match(es) for '%s' in %s. First match center at (%d,%d)",
        len(matches),
        text,
        image_path,
        first_center_x,
        first_center_y,
    )
    logger.debug("OCR matches found: %s", payload)
    return json.dumps(payload)
