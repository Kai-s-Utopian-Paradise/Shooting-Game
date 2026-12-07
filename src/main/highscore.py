"""Simple high score persistence stored as JSON in the user's home folder."""

import json
import os

DEFAULT_PATH = os.path.join(os.path.expanduser("~"), ".shooting_game_highscore.json")


def load_high_score(path=DEFAULT_PATH):
    """Return the saved high score, or 0 if none is saved or the file is unreadable."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return max(0, int(json.load(handle).get("high_score", 0)))
    except (OSError, ValueError, TypeError, AttributeError):
        return 0


def save_high_score(score, path=DEFAULT_PATH):
    """Save the score if it beats the stored one. Returns the high score after saving."""
    best = load_high_score(path)
    if score <= best:
        return best
    try:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump({"high_score": int(score)}, handle)
    except OSError:
        pass
    return int(score)
