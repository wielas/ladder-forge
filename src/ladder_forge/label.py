"""Normalize short human labels for machine-facing use."""


def normalize_label(label: str) -> str:
    """Return a lowercase, hyphen-separated label."""
    return "-".join(label.strip().lower().split())
