
"""Provide shared caching for analytics API responses."""

from typing import Any

from cachetools import TTLCache


cache: TTLCache[str, Any] = TTLCache(
    maxsize=100,
    ttl=60,
)


def get_cached(key: str) -> Any | None:
    """Return a cached response if it exists."""
    return cache.get(key)


def set_cached(key: str, value: Any) -> None:
    """Store an API response in the cache."""
    cache[key] = value


def clear_cache() -> None:
    """Remove all cached responses."""
    cache.clear()
