"""Pure functions: no web, no database. Easy to unit test."""

MAX_TITLE = 100


def check_title(title: str) -> str:
    """Return the title without outer spaces, or raise ValueError."""
    title = title.strip()
    if not title:
        raise ValueError("title must not be empty")
    if len(title) >= MAX_TITLE:
        raise ValueError(f"title must be at most {MAX_TITLE} characters")
    return title
