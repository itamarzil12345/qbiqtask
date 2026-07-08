"""Redis-backed cache with TTL and graceful degradation.

If Redis is unavailable the helpers silently no-op so the API keeps working.
"""
import json
import logging
from typing import Any

from .config import CACHE_KEY_PREFIX, CACHE_TTL_SECONDS
from .redis_client import client as _client

logger = logging.getLogger(__name__)


def _namespaced(key: str) -> str:
    return f"{CACHE_KEY_PREFIX}:{key}"


def get_cached(key: str) -> Any | None:
    """Return a cached JSON value, or None on miss / when Redis is down."""
    if _client is None:
        return None
    try:
        raw = _client.get(_namespaced(key))
        return json.loads(raw) if raw else None
    except Exception as exc:  # noqa: BLE001
        logger.warning("Cache read failed for %s: %s", key, exc)
        return None


def set_cached(key: str, value: Any, ttl: int = CACHE_TTL_SECONDS) -> None:
    """Store a JSON-serialisable value with a TTL. No-op when Redis is down."""
    if _client is None:
        return
    try:
        _client.setex(_namespaced(key), ttl, json.dumps(value))
    except Exception as exc:  # noqa: BLE001
        logger.warning("Cache write failed for %s: %s", key, exc)


def invalidate(pattern: str) -> None:
    """Delete cached keys matching a namespaced glob (e.g. 'product*')."""
    if _client is None:
        return
    try:
        keys = list(_client.scan_iter(match=_namespaced(pattern)))
        if keys:
            _client.delete(*keys)
    except Exception as exc:  # noqa: BLE001
        logger.warning("Cache invalidation failed for %s: %s", pattern, exc)
