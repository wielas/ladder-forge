"""Utilities for preparing text for display."""

_ELLIPSIS = "…"


def truncate(text: str, limit: int) -> str:
    """Shorten ``text`` to ``limit`` characters without splitting a word.

    The returned text includes a trailing ellipsis when truncation is needed.
    If no complete word fits before the ellipsis, the available text is cut
    mid-word instead.

    Raises:
        ValueError: if ``limit`` is below one.
    """
    if limit < 1:
        raise ValueError(f"limit must be at least 1, got {limit}")

    if len(text) <= limit:
        return text

    content_limit = limit - len(_ELLIPSIS)
    for index in range(content_limit, -1, -1):
        if text[index].isspace():
            prefix = text[:index].rstrip()
            if prefix:
                return prefix + _ELLIPSIS

    return text[:content_limit] + _ELLIPSIS
