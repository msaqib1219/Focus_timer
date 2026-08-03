"""System-tray icon with a menu to stop the session."""

import pystray
from PIL import Image, ImageDraw


def _make_icon_image() -> Image.Image:
    """Draw a simple clock-like tray icon."""
    size = 64
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse((6, 6, size - 6, size - 6), fill=(45, 120, 220, 255))
    # clock hands
    draw.line((size // 2, size // 2, size // 2, 16), fill="white", width=4)
    draw.line((size // 2, size // 2, size - 18, size // 2), fill="white", width=4)
    return img


def create(session, on_stop) -> pystray.Icon:
    """Create (but do not run) a tray icon whose menu can stop the session."""
    title = session.task and f"Focus: {session.task}" or "Focus Timer"

    def _stop(icon, item):
        on_stop()
        icon.stop()

    menu = pystray.Menu(pystray.MenuItem("Stop / Quit", _stop))
    return pystray.Icon("focus_timer", _make_icon_image(), title, menu)
