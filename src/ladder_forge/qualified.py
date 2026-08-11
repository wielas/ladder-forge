"""Compose qualified keys from namespaces and labels."""

from ladder_forge.key import stable_key


def qualified_key(namespace: str, label: str) -> str:
    """Return a stable namespace and label joined by a slash."""
    return f"{stable_key(namespace)}/{stable_key(label)}"
