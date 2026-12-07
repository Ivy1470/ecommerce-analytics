from typing import Any
from threading import RLock

from cachetools import TTLCache

product_cache: TTLCache = TTLCache(maxsize=128, ttl=60)
product_cache_lock = RLock()
