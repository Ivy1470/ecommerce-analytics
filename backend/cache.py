
"""Provide shared caching for sales and product analytics."""

from threading import RLock
from typing import Any

from cachetools import TTLCache


cache: TTLCache[str, Any] = TTLCache(maxsize=100, ttl=60)
sales_cache_lock = RLock()

product_cache: TTLCache[tuple[Any, ...], Any] = TTLCache(
    maxsize=128,
    ttl=60,
)
product_cache_lock = RLock()


def get_cached(key: str) -> Any | None:
    """Return a cached sales response if it exists."""
    with sales_cache_lock:
        return cache.get(key)


def set_cached(key: str, value: Any) -> None:
    """Store a sales API response in the cache."""
    with sales_cache_lock:
        cache[key] = value


def clear_cache() -> None:
    """Remove all cached sales responses."""
    with sales_cache_lock:
        cache.clear()
