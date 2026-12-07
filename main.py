#!/usr/bin/env python3
"""Launch the Shooting Game (full version with waves, energy, sound and hearts)."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from main.main import main  # noqa: E402

if __name__ == "__main__":
    main()
