"""Honest restart popup, evolved entry: the midnight-deadline edition."""

POPUP_TEXT = (
    "Restart required to install updates. "
    "Yes, at 11:58pm, two minutes before the midnight deadline. "
    "Yes, the file is called FINAL_v9_REAL.xlsx and it is not saved. "
    "Yes, your last save was at 9:04pm, before the good ideas. "
    "[Restart and pray] [Cry in 4K]"
)


def render_popup() -> str:
    """Return the single honest popup line, exactly as submitted.

    The joke escalates in three confessions: the worst two minutes
    of the night, the unsaved FINAL_v9_REAL file, and a last save
    that predates every good idea — then two buttons, neither safe.
    """
    return POPUP_TEXT


if __name__ == "__main__":
    print(render_popup())
