"""Thin shim so `uv run python main.py` launches the app.

Prefer `python -m focus_timer`; this exists for the scaffolded entrypoint.
"""

from focus_timer.__main__ import main

if __name__ == "__main__":
    raise SystemExit(main())
