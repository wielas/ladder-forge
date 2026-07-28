"""Validation helpers for ladder-forge values."""

from ladder_forge.slug import slugify


def is_canonical_slug(value: str) -> bool:
    """Return whether ``value`` is already in canonical slug form."""
    try:
        return slugify(value) == value
    except ValueError:
        return False
