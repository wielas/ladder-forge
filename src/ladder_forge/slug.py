"""Derive URL-safe slugs from human titles."""

import re

_SEPARATORS = re.compile(r"[^a-z0-9]+")


def slugify(title: str) -> str:
    """Return a lowercase, hyphen-separated slug for ``title``.

    Raises:
        ValueError: if ``title`` contains no slug-able characters.
    """
    slug = _SEPARATORS.sub("-", title.lower()).strip("-")
    if not slug:
        raise ValueError(f"title has no slug-able characters: {title!r}")
    return slug
