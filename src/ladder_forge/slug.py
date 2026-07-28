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


def unique_slug(title: str, existing: set[str]) -> str:
    """Return a slug for ``title`` that is not in ``existing``.

    If the base slug (from ``slugify(title)``) is not in ``existing``,
    return it directly. If it is, append ``-2``, ``-3``, ... to the
    first suffix not in ``existing``.

    Raises:
        ValueError: if ``title`` has no slug-able characters (delegated to slugify).
    """
    base = slugify(title)
    if base not in existing:
        return base

    suffix = 2
    while f"{base}-{suffix}" in existing:
        suffix += 1
    return f"{base}-{suffix}"


def branch_name(chunk_id: str, title: str) -> str:
    """Return a branch name like ``chunk/<lower-id>-<slug>``.

    Raises:
        ValueError: if ``title`` has no slug-able characters (delegated to slugify).
    """
    slug = slugify(title)
    return f"chunk/{chunk_id.lower()}-{slug}"
