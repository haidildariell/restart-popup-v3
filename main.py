"""Honest restart popup, evolved entry: the midnight-deadline edition."""

POPUP_TEXT = (
    "Restart required to install updates. "
    "Yes, at 11:58pm, two minutes before the midnight deadline. "
    "Yes, the file is called FINAL_v9_REAL.xlsx and it is not saved. "
    "Yes, your last save was at 9:04pm, before the good ideas. "
    "[Restart and pray] [Cry in 4K]"
)


def render_popup() -> str:
    """Return the single honest popup line, exactly as submitted."""
    return POPUP_TEXT


if __name__ == "__main__":
    print(render_popup())
