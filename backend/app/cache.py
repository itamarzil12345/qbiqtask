"""Redis-backed cache with TTL and graceful degradation.

If Redis is unavailable the helpers silently no-op so the API keeps working.
"""
import json
import logging
from typing import Any

import redis

from .config import CACHE_KEY_PREFIX, CACHE_TTL_SECONDS, REDIS_URL

logger = logging.getLogger(__name__)

try:
    _client: redis.Redis | None = redis.Redis.from_url(
        REDIS_URL, decode_responses=True, socket_connect_timeout=1
    )
    _client.ping()
    logger.info("Connected to Redis at %s", REDIS_URL)
except Exception as exc:  # noqa: BLE001 - degrade gracefully on any Redis error
    logger.warning("Redis unavailable (%s); caching disabled", exc)
    _client = None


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
