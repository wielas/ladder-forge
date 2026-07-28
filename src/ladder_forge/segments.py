"""Split canonical slugs into segments."""

from ladder_forge.slug import slugify


def slug_segments(value: str) -> tuple[str, ...]:
    """Return the segments of the canonical slug for ``value``.

    Raises:
        ValueError: if ``value`` contains no slug-able characters.
    """
    return tuple(slugify(value).split("-"))
