"""Derive stable keys from human labels."""

from ladder_forge.slug import slugify


def stable_key(label: str) -> str:
    """Return a stable URL-safe key for ``label``."""
    return slugify(label)
